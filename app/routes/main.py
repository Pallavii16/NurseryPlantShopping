from flask import Blueprint, render_template
from app.models.product import Product
from app.models.category import Category

main_bp = Blueprint('main', __name__)


@main_bp.route('/')
def home():
    """Home page with featured products and categories"""
    featured_products = Product.objects(is_active=True, is_featured=True).limit(8)
    bestsellers = Product.objects(is_active=True, is_bestseller=True).limit(4)
    new_arrivals = Product.objects(is_active=True, is_new=True).order_by('-created_at').limit(4)
    categories = Category.objects(is_active=True).order_by('order')
    
    return render_template('main/home.html',
                         featured_products=featured_products,
                         bestsellers=bestsellers,
                         new_arrivals=new_arrivals,
                         categories=categories)


@main_bp.route('/about')
def about():
    """About page"""
    return render_template('main/about.html')


@main_bp.route('/contact')
def contact():
    """Contact page"""
    return render_template('main/contact.html')


@main_bp.route('/faq')
def faq():
    """FAQ page"""
    return render_template('main/faq.html')


@main_bp.route('/plant-care')
def plant_care():
    """Plant care tips page"""
    return render_template('main/plant_care.html')


@main_bp.route('/shipping')
def shipping():
    """Shipping information page"""
    return render_template('main/shipping.html')


@main_bp.route('/returns')
def returns():
    """Returns and refunds page"""
    return render_template('main/returns.html')


@main_bp.route('/privacy')
def privacy():
    """Privacy policy page"""
    return render_template('main/privacy.html')


@main_bp.route('/terms')
def terms():
    """Terms of service page"""
    return render_template('main/terms.html')


@main_bp.route('/cookies')
def cookies():
    """Cookie policy page"""
    return render_template('main/cookies.html')

