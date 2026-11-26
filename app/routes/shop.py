from flask import Blueprint, render_template, request, abort
from app.models.product import Product
from app.models.category import Category
from app.models.review import Review
from flask import current_app

shop_bp = Blueprint('shop', __name__)


@shop_bp.route('/')
def products():
    """Product listing page with filters"""
    page = request.args.get('page', 1, type=int)
    per_page = current_app.config['PRODUCTS_PER_PAGE']
    
    # Base query
    query = Product.objects(is_active=True)
    
    # Category filter
    category_slug = request.args.get('category')
    if category_slug:
        category = Category.objects(slug=category_slug).first()
        if category:
            query = query.filter(category=category)
    
    # Care level filter
    care_level = request.args.get('care_level')
    if care_level and care_level in ['easy', 'moderate', 'expert']:
        query = query.filter(care_level=care_level)
    
    # Sunlight filter
    sunlight = request.args.get('sunlight')
    if sunlight and sunlight in ['low', 'medium', 'bright', 'direct']:
        query = query.filter(sunlight=sunlight)
    
    # Indoor/Outdoor filter
    plant_type = request.args.get('type')
    if plant_type == 'indoor':
        query = query.filter(indoor=True)
    elif plant_type == 'outdoor':
        query = query.filter(indoor=False)
    
    # Pet friendly filter
    pet_friendly = request.args.get('pet_friendly')
    if pet_friendly == 'yes':
        query = query.filter(pet_friendly=True)
    
    # Price range filter
    min_price = request.args.get('min_price', type=float)
    max_price = request.args.get('max_price', type=float)
    if min_price:
        query = query.filter(price__gte=min_price)
    if max_price:
        query = query.filter(price__lte=max_price)
    
    # Sorting
    sort = request.args.get('sort', 'newest')
    if sort == 'price_low':
        query = query.order_by('price')
    elif sort == 'price_high':
        query = query.order_by('-price')
    elif sort == 'name':
        query = query.order_by('name')
    elif sort == 'popular':
        query = query.order_by('-sales_count')
    else:  # newest
        query = query.order_by('-created_at')
    
    # Search
    search = request.args.get('q')
    if search:
        query = query.filter(name__icontains=search)
    
    # Pagination
    total = query.count()
    products = list(query.skip((page - 1) * per_page).limit(per_page))
    
    # Get categories for sidebar
    categories = Category.objects(is_active=True).order_by('order')
    
    # Calculate pagination info
    total_pages = (total + per_page - 1) // per_page if total > 0 else 1
    
    # Create filter args for pagination URLs (excluding page)
    filter_args = {k: v for k, v in request.args.items() if k != 'page'}
    
    return render_template('shop/products.html',
                         products=products,
                         categories=categories,
                         page=page,
                         total_pages=total_pages,
                         total=total,
                         filter_args=filter_args)


@shop_bp.route('/product/<slug>')
def product_detail(slug):
    """Product detail page"""
    product = Product.objects(slug=slug, is_active=True).first()
    if not product:
        abort(404)
    
    # Increment view count
    product.update(inc__views=1)
    
    # Get reviews
    reviews = Review.objects(product=product, is_approved=True).order_by('-created_at')
    
    # Get related products (same category)
    related_products = Product.objects(
        category=product.category,
        is_active=True,
        id__ne=product.id
    ).limit(4)
    
    return render_template('shop/product_detail.html',
                         product=product,
                         reviews=reviews,
                         related_products=related_products)


@shop_bp.route('/category/<slug>')
def category(slug):
    """Products by category"""
    category = Category.objects(slug=slug, is_active=True).first()
    if not category:
        abort(404)
    
    page = request.args.get('page', 1, type=int)
    per_page = current_app.config['PRODUCTS_PER_PAGE']
    
    query = Product.objects(category=category, is_active=True)
    
    # Sorting
    sort = request.args.get('sort', 'newest')
    if sort == 'price_low':
        query = query.order_by('price')
    elif sort == 'price_high':
        query = query.order_by('-price')
    else:
        query = query.order_by('-created_at')
    
    total = query.count()
    products = list(query.skip((page - 1) * per_page).limit(per_page))
    total_pages = (total + per_page - 1) // per_page if total > 0 else 1
    
    # Create filter args for pagination URLs (excluding page)
    filter_args = {k: v for k, v in request.args.items() if k != 'page'}
    
    return render_template('shop/category.html',
                         category=category,
                         products=products,
                         page=page,
                         total_pages=total_pages,
                         total=total,
                         filter_args=filter_args)


@shop_bp.route('/search')
def search():
    """Search products"""
    query = request.args.get('q', '')
    page = request.args.get('page', 1, type=int)
    per_page = current_app.config['PRODUCTS_PER_PAGE']
    
    if query:
        products_query = Product.objects(
            is_active=True
        ).filter(name__icontains=query)
    else:
        products_query = Product.objects.none()
    
    total = products_query.count()
    products = list(products_query.skip((page - 1) * per_page).limit(per_page))
    total_pages = (total + per_page - 1) // per_page if total > 0 else 1
    
    # Create filter args for pagination URLs (excluding page)
    filter_args = {k: v for k, v in request.args.items() if k != 'page'}
    
    return render_template('shop/search.html',
                         products=products,
                         query=query,
                         page=page,
                         total_pages=total_pages,
                         total=total,
                         filter_args=filter_args)














