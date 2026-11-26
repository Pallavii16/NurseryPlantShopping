from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app.models.user import User
from app.models.order import Order
from app.models.product import Product
from app.forms.user_forms import ProfileForm, AddressForm, ChangePasswordForm

user_bp = Blueprint('user', __name__)


@user_bp.route('/profile')
@login_required
def profile():
    """User profile page"""
    orders = Order.objects(user=current_user.id).order_by('-created_at').limit(5)
    return render_template('user/profile.html', orders=orders)


@user_bp.route('/profile/edit', methods=['GET', 'POST'])
@login_required
def edit_profile():
    """Edit user profile"""
    form = ProfileForm(obj=current_user)
    
    if form.validate_on_submit():
        current_user.first_name = form.first_name.data
        current_user.last_name = form.last_name.data
        current_user.phone = form.phone.data
        current_user.address = form.address.data
        current_user.city = form.city.data
        current_user.state = form.state.data
        current_user.pincode = form.pincode.data
        current_user.save()
        
        flash('Profile updated successfully!', 'success')
        return redirect(url_for('user.profile'))
    
    return render_template('user/edit_profile.html', form=form)


@user_bp.route('/profile/change-password', methods=['GET', 'POST'])
@login_required
def change_password():
    """Change user password"""
    form = ChangePasswordForm()
    
    if form.validate_on_submit():
        if not current_user.check_password(form.current_password.data):
            flash('Current password is incorrect.', 'danger')
            return render_template('user/change_password.html', form=form)
        
        current_user.set_password(form.new_password.data)
        current_user.save()
        
        flash('Password changed successfully!', 'success')
        return redirect(url_for('user.profile'))
    
    return render_template('user/change_password.html', form=form)


@user_bp.route('/orders')
@login_required
def orders():
    """User orders list"""
    page = request.args.get('page', 1, type=int)
    per_page = 10
    
    orders_query = Order.objects(user=current_user.id).order_by('-created_at')
    total = orders_query.count()
    orders = orders_query.skip((page - 1) * per_page).limit(per_page)
    total_pages = (total + per_page - 1) // per_page
    
    return render_template('user/orders.html',
                         orders=orders,
                         page=page,
                         total_pages=total_pages)


@user_bp.route('/orders/<order_id>')
@login_required
def order_detail(order_id):
    """Order detail page"""
    order = Order.objects(id=order_id, user=current_user.id).first()
    if not order:
        flash('Order not found.', 'danger')
        return redirect(url_for('user.orders'))
    
    return render_template('user/order_detail.html', order=order)


@user_bp.route('/wishlist')
@login_required
def wishlist():
    """User wishlist"""
    from bson import ObjectId
    # Fetch products from wishlist ObjectIds
    wishlist_products = []
    if current_user.wishlist:
        wishlist_products = Product.objects(id__in=current_user.wishlist, is_active=True)
    return render_template('user/wishlist.html', products=wishlist_products)


@user_bp.route('/wishlist/add/<product_id>', methods=['POST'])
@login_required
def add_to_wishlist(product_id):
    """Add product to wishlist"""
    from bson import ObjectId
    product = Product.objects(id=product_id, is_active=True).first()
    if not product:
        flash('Product not found.', 'danger')
        return redirect(url_for('shop.products'))
    
    product_oid = ObjectId(product_id)
    if product_oid not in current_user.wishlist:
        current_user.wishlist.append(product_oid)
        current_user.save()
        flash(f'{product.name} added to wishlist!', 'success')
    else:
        flash('Product already in wishlist.', 'info')
    
    return redirect(request.referrer or url_for('shop.products'))


@user_bp.route('/wishlist/remove/<product_id>', methods=['POST'])
@login_required
def remove_from_wishlist(product_id):
    """Remove product from wishlist"""
    from bson import ObjectId
    product = Product.objects(id=product_id).first()
    product_oid = ObjectId(product_id)
    if product_oid in current_user.wishlist:
        current_user.wishlist.remove(product_oid)
        current_user.save()
        flash('Product removed from wishlist.', 'info')
    
    return redirect(request.referrer or url_for('user.wishlist'))

