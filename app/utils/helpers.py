import os
import re
from datetime import datetime, timezone, timedelta
from werkzeug.utils import secure_filename
from flask import current_app


def get_ist_time():
    """Get current time in Indian Standard Time (IST)"""
    ist = timezone(timedelta(hours=5, minutes=30))
    return datetime.now(ist)


def slugify(text):
    """Create URL-friendly slug from text"""
    # Simple slugify without external dependency
    text = text.lower().strip()
    text = re.sub(r'[^\w\s-]', '', text)
    text = re.sub(r'[\s_-]+', '-', text)
    text = re.sub(r'^-+|-+$', '', text)
    return text


def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in current_app.config['ALLOWED_EXTENSIONS']


def save_image(file, folder='products'):
    """Save uploaded image and return filename"""
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        # Add timestamp to avoid duplicates
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        name, ext = os.path.splitext(filename)
        filename = f"{name}_{timestamp}{ext}"
        
        # Create upload folder if not exists
        upload_path = os.path.join(current_app.config['UPLOAD_FOLDER'], folder)
        os.makedirs(upload_path, exist_ok=True)
        
        file_path = os.path.join(upload_path, filename)
        file.save(file_path)
        return f"{folder}/{filename}"
    return None


def delete_image(filename):
    """Delete image file"""
    if filename:
        file_path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
        if os.path.exists(file_path):
            os.remove(file_path)


def create_default_admin():
    """Create default admin user if not exists"""
    from app.models.user import User
    
    admin_email = current_app.config['ADMIN_EMAIL']
    admin_password = current_app.config['ADMIN_PASSWORD']
    
    if not User.objects(email=admin_email).first():
        admin = User(
            email=admin_email,
            first_name='Admin',
            last_name='User',
            is_admin=True
        )
        admin.set_password(admin_password)
        admin.save()
        print(f"Default admin user created: {admin_email}")


def format_price(amount):
    """Format price with currency symbol"""
    return f"₹{float(amount):,.2f}"


def generate_order_number():
    """Generate unique order number using IST time"""
    import random
    ist_time = get_ist_time()
    timestamp = ist_time.strftime('%Y%m%d%H%M%S')
    random_suffix = random.randint(100, 999)
    return f"GG{timestamp}{random_suffix}"


def safe_get_user(order):
    """Safely get user from order, returns None if user was deleted"""
    from mongoengine.errors import DoesNotExist
    try:
        return order.user
    except DoesNotExist:
        return None


def prepare_orders_for_display(orders):
    """Prepare orders list with safe user access for template display"""
    prepared_orders = []
    for order in orders:
        # Create a simple object to hold order data with safe user access
        order_data = {
            'id': order.id,
            'order_number': order.order_number,
            'total': order.total,
            'status': order.status,
            'created_at': order.created_at,
            'item_count': order.item_count if hasattr(order, 'item_count') else len(order.items),
            'user': safe_get_user(order),
            'items': order.items,
            'shipping_address': order.shipping_address,
            'subtotal': order.subtotal,
            'shipping_cost': order.shipping_cost,
            'discount': order.discount,
            'coupon_code': order.coupon_code,
            'payment_method': order.payment_method if hasattr(order, 'payment_method') else None,
            'payment_status': order.payment_status if hasattr(order, 'payment_status') else None,
        }
        prepared_orders.append(type('OrderDisplay', (), order_data)())
    return prepared_orders

