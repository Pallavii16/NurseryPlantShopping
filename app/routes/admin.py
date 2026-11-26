from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required
from app.models.user import User
from app.models.product import Product
from app.models.category import Category
from app.models.order import Order
from app.models.coupon import Coupon
from app.utils.decorators import admin_required
from app.utils.helpers import slugify, save_image, delete_image, prepare_orders_for_display, safe_get_user
from app.forms.product_forms import ProductForm, CategoryForm, CouponForm
from datetime import datetime, timedelta
from decimal import Decimal

admin_bp = Blueprint('admin', __name__)


@admin_bp.route('/')
@admin_required
def dashboard():
    """Admin dashboard"""
    from datetime import timezone, timedelta
    
    # Stats
    total_products = Product.objects.count()
    total_orders = Order.objects.count()
    total_customers = User.objects(is_admin=False).count()
    
    # Revenue (last 30 days) - Include all orders (COD orders are counted when placed)
    ist = timezone(timedelta(hours=5, minutes=30))
    thirty_days_ago = datetime.now(ist) - timedelta(days=30)
    # Convert to UTC for MongoDB query (MongoDB stores in UTC)
    thirty_days_ago_utc = thirty_days_ago.astimezone(timezone.utc).replace(tzinfo=None)
    
    recent_orders = Order.objects(created_at__gte=thirty_days_ago_utc)
    total_revenue = sum(float(order.total) for order in recent_orders)
    
    # Recent orders - prepare for safe display
    latest_orders_raw = Order.objects.order_by('-created_at').limit(10)
    latest_orders = prepare_orders_for_display(latest_orders_raw)
    
    # Low stock products
    low_stock_products = Product.objects(stock__lte=5, is_active=True).limit(5)
    
    return render_template('admin/dashboard.html',
                         total_products=total_products,
                         total_orders=total_orders,
                         total_customers=total_customers,
                         total_revenue=total_revenue,
                         latest_orders=latest_orders,
                         low_stock_products=low_stock_products)


# ============ PRODUCT MANAGEMENT ============

@admin_bp.route('/products')
@admin_required
def products():
    """List all products"""
    page = request.args.get('page', 1, type=int)
    per_page = 20
    
    query = Product.objects.order_by('-created_at')
    
    # Search
    search = request.args.get('q')
    if search:
        query = query.filter(name__icontains=search)
    
    # Category filter
    category_id = request.args.get('category')
    if category_id:
        query = query.filter(category=category_id)
    
    total = query.count()
    products = query.skip((page - 1) * per_page).limit(per_page)
    total_pages = (total + per_page - 1) // per_page
    
    categories = Category.objects.all()
    
    return render_template('admin/products.html',
                         products=products,
                         categories=categories,
                         page=page,
                         total_pages=total_pages,
                         total=total)


@admin_bp.route('/products/add', methods=['GET', 'POST'])
@admin_required
def add_product():
    """Add new product"""
    form = ProductForm()
    form.category.choices = [(str(c.id), c.name) for c in Category.objects.all()]
    
    if form.validate_on_submit():
        # Handle image upload
        image_filename = None
        if form.image.data:
            image_filename = save_image(form.image.data, 'products')
        
        # Get the category object
        category = Category.objects(id=form.category.data).first()
        
        product = Product(
            name=form.name.data,
            slug=slugify(form.name.data),
            description=form.description.data,
            short_description=form.short_description.data,
            price=Decimal(str(form.price.data)),
            sale_price=Decimal(str(form.sale_price.data)) if form.sale_price.data else None,
            stock=form.stock.data,
            sku=form.sku.data,
            category=category,
            image=image_filename,
            care_level=form.care_level.data,
            sunlight=form.sunlight.data,
            water_needs=form.water_needs.data,
            pet_friendly=form.pet_friendly.data,
            indoor=form.indoor.data,
            height=form.height.data,
            pot_size=form.pot_size.data,
            is_active=form.is_active.data,
            is_featured=form.is_featured.data,
            is_bestseller=form.is_bestseller.data,
            is_new=form.is_new.data
        )
        product.save()
        
        flash(f'Product "{product.name}" created successfully!', 'success')
        return redirect(url_for('admin.products'))
    
    return render_template('admin/product_form.html', form=form, title='Add Product')


@admin_bp.route('/products/edit/<product_id>', methods=['GET', 'POST'])
@admin_required
def edit_product(product_id):
    """Edit product"""
    product = Product.objects(id=product_id).first()
    if not product:
        flash('Product not found.', 'danger')
        return redirect(url_for('admin.products'))
    
    form = ProductForm(obj=product)
    form.category.choices = [(str(c.id), c.name) for c in Category.objects.all()]
    
    if form.validate_on_submit():
        # Handle image upload
        if form.image.data:
            # Delete old image
            if product.image:
                delete_image(product.image)
            product.image = save_image(form.image.data, 'products')
        
        # Get the category object
        category = Category.objects(id=form.category.data).first()
        
        product.name = form.name.data
        product.slug = slugify(form.name.data)
        product.description = form.description.data
        product.short_description = form.short_description.data
        product.price = Decimal(str(form.price.data))
        product.sale_price = Decimal(str(form.sale_price.data)) if form.sale_price.data else None
        product.stock = form.stock.data
        product.sku = form.sku.data
        product.category = category
        product.care_level = form.care_level.data
        product.sunlight = form.sunlight.data
        product.water_needs = form.water_needs.data
        product.pet_friendly = form.pet_friendly.data
        product.indoor = form.indoor.data
        product.height = form.height.data
        product.pot_size = form.pot_size.data
        product.is_active = form.is_active.data
        product.is_featured = form.is_featured.data
        product.is_bestseller = form.is_bestseller.data
        product.is_new = form.is_new.data
        product.updated_at = datetime.utcnow()
        product.save()
        
        flash(f'Product "{product.name}" updated successfully!', 'success')
        return redirect(url_for('admin.products'))
    
    # Pre-select category
    if request.method == 'GET':
        form.category.data = str(product.category.id)
    
    return render_template('admin/product_form.html', form=form, product=product, title='Edit Product')


@admin_bp.route('/products/delete/<product_id>', methods=['POST'])
@admin_required
def delete_product(product_id):
    """Delete product"""
    product = Product.objects(id=product_id).first()
    if product:
        # Delete image
        if product.image:
            delete_image(product.image)
        product.delete()
        flash('Product deleted successfully!', 'success')
    
    return redirect(url_for('admin.products'))


# ============ CATEGORY MANAGEMENT ============

@admin_bp.route('/categories')
@admin_required
def categories():
    """List all categories"""
    categories = Category.objects.order_by('order')
    return render_template('admin/categories.html', categories=categories)


@admin_bp.route('/categories/add', methods=['GET', 'POST'])
@admin_required
def add_category():
    """Add new category"""
    form = CategoryForm()
    
    if form.validate_on_submit():
        # Handle image upload
        image_filename = None
        if form.image.data:
            image_filename = save_image(form.image.data, 'categories')
        
        category = Category(
            name=form.name.data,
            slug=slugify(form.name.data),
            description=form.description.data,
            image=image_filename,
            icon=form.icon.data,
            is_active=form.is_active.data,
            order=form.order.data
        )
        category.save()
        
        flash(f'Category "{category.name}" created successfully!', 'success')
        return redirect(url_for('admin.categories'))
    
    return render_template('admin/category_form.html', form=form, title='Add Category')


@admin_bp.route('/categories/edit/<category_id>', methods=['GET', 'POST'])
@admin_required
def edit_category(category_id):
    """Edit category"""
    category = Category.objects(id=category_id).first()
    if not category:
        flash('Category not found.', 'danger')
        return redirect(url_for('admin.categories'))
    
    form = CategoryForm(obj=category)
    
    if form.validate_on_submit():
        if form.image.data:
            if category.image:
                delete_image(category.image)
            category.image = save_image(form.image.data, 'categories')
        
        category.name = form.name.data
        category.slug = slugify(form.name.data)
        category.description = form.description.data
        category.icon = form.icon.data
        category.is_active = form.is_active.data
        category.order = form.order.data
        category.save()
        
        flash(f'Category "{category.name}" updated successfully!', 'success')
        return redirect(url_for('admin.categories'))
    
    return render_template('admin/category_form.html', form=form, category=category, title='Edit Category')


@admin_bp.route('/categories/delete/<category_id>', methods=['POST'])
@admin_required
def delete_category(category_id):
    """Delete category"""
    category = Category.objects(id=category_id).first()
    if category:
        # Check if category has products
        if Product.objects(category=category).count() > 0:
            flash('Cannot delete category with products. Please reassign products first.', 'danger')
            return redirect(url_for('admin.categories'))
        
        if category.image:
            delete_image(category.image)
        category.delete()
        flash('Category deleted successfully!', 'success')
    
    return redirect(url_for('admin.categories'))


# ============ ORDER MANAGEMENT ============

@admin_bp.route('/orders')
@admin_required
def orders():
    """List all orders"""
    page = request.args.get('page', 1, type=int)
    per_page = 20
    
    query = Order.objects.order_by('-created_at')
    
    # Status filter
    status = request.args.get('status')
    if status:
        query = query.filter(status=status)
    
    total = query.count()
    orders_raw = query.skip((page - 1) * per_page).limit(per_page)
    orders = prepare_orders_for_display(orders_raw)
    total_pages = (total + per_page - 1) // per_page
    
    return render_template('admin/orders.html',
                         orders=orders,
                         page=page,
                         total_pages=total_pages,
                         total=total)


@admin_bp.route('/orders/<order_id>')
@admin_required
def order_detail(order_id):
    """Order detail"""
    order_raw = Order.objects(id=order_id).first()
    if not order_raw:
        flash('Order not found.', 'danger')
        return redirect(url_for('admin.orders'))
    
    order = prepare_orders_for_display([order_raw])[0]
    return render_template('admin/order_detail.html', order=order)


@admin_bp.route('/orders/<order_id>/status', methods=['POST'])
@admin_required
def update_order_status(order_id):
    """Update order status"""
    order = Order.objects(id=order_id).first()
    if not order:
        flash('Order not found.', 'danger')
        return redirect(url_for('admin.orders'))
    
    new_status = request.form.get('status')
    if new_status in dict(Order.ORDER_STATUS):
        order.status = new_status
        order.updated_at = datetime.utcnow()
        
        if new_status == 'shipped':
            order.shipped_at = datetime.utcnow()
            order.tracking_number = request.form.get('tracking_number')
        elif new_status == 'delivered':
            order.delivered_at = datetime.utcnow()
        
        order.save()
        flash(f'Order status updated to {new_status}.', 'success')
    
    return redirect(url_for('admin.order_detail', order_id=order_id))


# ============ CUSTOMER MANAGEMENT ============

@admin_bp.route('/customers')
@admin_required
def customers():
    """List all customers"""
    page = request.args.get('page', 1, type=int)
    per_page = 20
    
    query = User.objects(is_admin=False).order_by('-created_at')
    
    # Search
    search = request.args.get('q')
    if search:
        query = query.filter(
            __raw__={'$or': [
                {'email': {'$regex': search, '$options': 'i'}},
                {'first_name': {'$regex': search, '$options': 'i'}},
                {'last_name': {'$regex': search, '$options': 'i'}}
            ]}
        )
    
    total = query.count()
    customers = query.skip((page - 1) * per_page).limit(per_page)
    total_pages = (total + per_page - 1) // per_page
    
    return render_template('admin/customers.html',
                         customers=customers,
                         page=page,
                         total_pages=total_pages,
                         total=total)


# ============ COUPON MANAGEMENT ============

@admin_bp.route('/coupons')
@admin_required
def coupons():
    """List all coupons"""
    coupons = Coupon.objects.order_by('-created_at')
    return render_template('admin/coupons.html', coupons=coupons)


@admin_bp.route('/coupons/add', methods=['GET', 'POST'])
@admin_required
def add_coupon():
    """Add new coupon"""
    form = CouponForm()
    
    if form.validate_on_submit():
        coupon = Coupon(
            code=form.code.data.upper(),
            description=form.description.data,
            discount_type=form.discount_type.data,
            discount_value=Decimal(str(form.discount_value.data)),
            min_order_amount=Decimal(str(form.min_order_amount.data)) if form.min_order_amount.data else 0,
            max_discount=Decimal(str(form.max_discount.data)) if form.max_discount.data else None,
            usage_limit=form.usage_limit.data,
            is_active=form.is_active.data,
            valid_until=form.valid_until.data
        )
        coupon.save()
        
        flash(f'Coupon "{coupon.code}" created successfully!', 'success')
        return redirect(url_for('admin.coupons'))
    
    return render_template('admin/coupon_form.html', form=form, title='Add Coupon')


@admin_bp.route('/coupons/delete/<coupon_id>', methods=['POST'])
@admin_required
def delete_coupon(coupon_id):
    """Delete coupon"""
    coupon = Coupon.objects(id=coupon_id).first()
    if coupon:
        coupon.delete()
        flash('Coupon deleted successfully!', 'success')
    
    return redirect(url_for('admin.coupons'))

