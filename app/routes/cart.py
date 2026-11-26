from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_required, current_user
from app.models.product import Product
from app.models.cart import CartItem, get_cart_total, get_cart_count
from app.models.coupon import Coupon

cart_bp = Blueprint('cart', __name__)


@cart_bp.route('/')
@login_required
def view_cart():
    """View shopping cart"""
    from flask import session
    cart_items = CartItem.objects(user=current_user.id)
    cart_total = get_cart_total(current_user.id)
    
    # Calculate discount if coupon is applied
    discount = 0
    coupon_code = session.get('coupon_code')
    coupon = None
    if coupon_code:
        coupon = Coupon.objects(code=coupon_code).first()
        if coupon and coupon.is_valid and cart_total >= float(coupon.min_order_amount):
            discount = coupon.calculate_discount(cart_total)
        else:
            # Invalid coupon, remove from session
            session.pop('coupon_code', None)
            coupon_code = None
    
    # Calculate shipping
    shipping = 0 if cart_total >= 999 else 99
    
    # Calculate final total
    final_total = cart_total - discount + shipping
    
    return render_template('cart/cart.html',
                         cart_items=cart_items,
                         cart_total=cart_total,
                         discount=discount,
                         coupon_code=coupon_code,
                         shipping=shipping,
                         final_total=final_total)


@cart_bp.route('/add/<product_id>', methods=['POST'])
@login_required
def add_to_cart(product_id):
    """Add product to cart"""
    product = Product.objects(id=product_id, is_active=True).first()
    if not product:
        flash('Product not found.', 'danger')
        return redirect(url_for('shop.products'))
    
    quantity = request.form.get('quantity', 1, type=int)
    size = request.form.get('size')
    
    if quantity < 1:
        quantity = 1
    
    if quantity > product.stock:
        flash(f'Only {product.stock} items available in stock.', 'warning')
        quantity = product.stock
    
    # Check if item already in cart
    cart_item = CartItem.objects(user=current_user.id, product=product).first()
    
    if cart_item:
        # Update quantity
        new_quantity = cart_item.quantity + quantity
        if new_quantity > product.stock:
            new_quantity = product.stock
            flash(f'Cart updated. Only {product.stock} items available.', 'warning')
        cart_item.quantity = new_quantity
        cart_item.save()
    else:
        # Create new cart item
        cart_item = CartItem(
            user=current_user.id,
            product=product,
            quantity=quantity,
            size=size
        )
        cart_item.save()
        flash(f'{product.name} added to cart!', 'success')
    
    # Return JSON for AJAX requests
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return jsonify({
            'success': True,
            'cart_count': get_cart_count(current_user.id),
            'message': f'{product.name} added to cart!'
        })
    
    return redirect(request.referrer or url_for('shop.products'))


@cart_bp.route('/update/<item_id>', methods=['POST'])
@login_required
def update_cart(item_id):
    """Update cart item quantity"""
    cart_item = CartItem.objects(id=item_id, user=current_user.id).first()
    if not cart_item:
        flash('Cart item not found.', 'danger')
        return redirect(url_for('cart.view_cart'))
    
    quantity = request.form.get('quantity', 1, type=int)
    
    if quantity < 1:
        cart_item.delete()
        flash('Item removed from cart.', 'info')
    elif quantity > cart_item.product.stock:
        flash(f'Only {cart_item.product.stock} items available.', 'warning')
        cart_item.quantity = cart_item.product.stock
        cart_item.save()
    else:
        cart_item.quantity = quantity
        cart_item.save()
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return jsonify({
            'success': True,
            'cart_total': get_cart_total(current_user.id),
            'cart_count': get_cart_count(current_user.id),
            'item_subtotal': cart_item.subtotal if quantity >= 1 else 0
        })
    
    return redirect(url_for('cart.view_cart'))


@cart_bp.route('/remove/<item_id>', methods=['POST'])
@login_required
def remove_from_cart(item_id):
    """Remove item from cart"""
    cart_item = CartItem.objects(id=item_id, user=current_user.id).first()
    if cart_item:
        product_name = cart_item.product.name
        cart_item.delete()
        flash(f'{product_name} removed from cart.', 'info')
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return jsonify({
            'success': True,
            'cart_total': get_cart_total(current_user.id),
            'cart_count': get_cart_count(current_user.id)
        })
    
    return redirect(url_for('cart.view_cart'))


@cart_bp.route('/clear', methods=['POST'])
@login_required
def clear_cart():
    """Clear all items from cart"""
    CartItem.objects(user=current_user.id).delete()
    flash('Cart cleared.', 'info')
    return redirect(url_for('cart.view_cart'))


@cart_bp.route('/apply-coupon', methods=['POST'])
@login_required
def apply_coupon():
    """Apply coupon code"""
    from flask import session
    code = request.form.get('coupon_code', '').strip().upper()
    
    if not code:
        flash('Please enter a coupon code.', 'warning')
        return redirect(url_for('cart.view_cart'))
    
    coupon = Coupon.objects(code=code).first()
    
    if not coupon or not coupon.is_valid:
        flash('Invalid or expired coupon code.', 'danger')
        return redirect(url_for('cart.view_cart'))
    
    cart_total = get_cart_total(current_user.id)
    
    if cart_total < float(coupon.min_order_amount):
        flash(f'Minimum order amount of ₹{coupon.min_order_amount} required.', 'warning')
        return redirect(url_for('cart.view_cart'))
    
    discount = coupon.calculate_discount(cart_total)
    flash(f'Coupon applied! You save ₹{discount:.2f}', 'success')
    
    # Store coupon in session for checkout
    session['coupon_code'] = code
    
    return redirect(url_for('cart.view_cart'))


@cart_bp.route('/remove-coupon', methods=['POST'])
@login_required
def remove_coupon():
    """Remove applied coupon"""
    from flask import session
    session.pop('coupon_code', None)
    flash('Coupon removed.', 'info')
    return redirect(url_for('cart.view_cart'))


@cart_bp.route('/checkout', methods=['GET', 'POST'])
@login_required
def checkout():
    """Checkout page"""
    from flask import session
    from app.models.order import Order, OrderItem, ShippingAddress
    from app.utils.helpers import generate_order_number
    from decimal import Decimal
    
    cart_items = CartItem.objects(user=current_user.id)
    
    if not cart_items:
        flash('Your cart is empty.', 'warning')
        return redirect(url_for('cart.view_cart'))
    
    cart_total = get_cart_total(current_user.id)
    
    # Calculate discount
    discount = 0
    coupon_code = session.get('coupon_code')
    if coupon_code:
        coupon = Coupon.objects(code=coupon_code).first()
        if coupon and coupon.is_valid and cart_total >= float(coupon.min_order_amount):
            discount = coupon.calculate_discount(cart_total)
    
    # Calculate shipping
    shipping = 0 if cart_total >= 999 else 99
    final_total = cart_total - discount + shipping
    
    if request.method == 'POST':
        # Get shipping address from form
        shipping_address = ShippingAddress(
            full_name=request.form.get('full_name'),
            phone=request.form.get('phone'),
            address=request.form.get('address'),
            city=request.form.get('city'),
            state=request.form.get('state'),
            pincode=request.form.get('pincode'),
            landmark=request.form.get('landmark')
        )
        
        # Create order items
        order_items = []
        for item in cart_items:
            order_item = OrderItem(
                product_id=item.product.id,
                product_name=item.product.name,
                product_image=item.product.image,
                price=Decimal(str(item.product.current_price)),
                quantity=item.quantity,
                size=item.size
            )
            order_items.append(order_item)
            
            # Update product stock
            item.product.stock -= item.quantity
            item.product.sales_count += item.quantity
            item.product.save()
        
        # Create order
        order = Order(
            order_number=generate_order_number(),
            user=current_user.id,
            items=order_items,
            subtotal=Decimal(str(cart_total)),
            shipping_cost=Decimal(str(shipping)),
            discount=Decimal(str(discount)),
            coupon_code=coupon_code,
            total=Decimal(str(final_total)),
            shipping_address=shipping_address,
            payment_method=request.form.get('payment_method', 'cod')
        )
        order.save()
        
        # Update coupon usage if applied
        if coupon_code:
            coupon = Coupon.objects(code=coupon_code).first()
            if coupon:
                coupon.used_count += 1
                coupon.save()
            session.pop('coupon_code', None)
        
        # Clear cart
        CartItem.objects(user=current_user.id).delete()
        
        flash('Order placed successfully!', 'success')
        return redirect(url_for('cart.order_success', order_id=order.id))
    
    return render_template('cart/checkout.html',
                         cart_items=cart_items,
                         cart_total=cart_total,
                         discount=discount,
                         coupon_code=coupon_code,
                         shipping=shipping,
                         final_total=final_total)


@cart_bp.route('/order-success/<order_id>')
@login_required
def order_success(order_id):
    """Order success page"""
    from app.models.order import Order
    order = Order.objects(id=order_id, user=current_user.id).first()
    if not order:
        flash('Order not found.', 'danger')
        return redirect(url_for('main.home'))
    return render_template('cart/order_success.html', order=order)

