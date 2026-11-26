from datetime import datetime, timezone, timedelta
from mongoengine import fields, EmbeddedDocument
from app import db


def get_ist_time():
    """Get current time in Indian Standard Time (IST)"""
    ist = timezone(timedelta(hours=5, minutes=30))
    return datetime.now(ist)


class OrderItem(EmbeddedDocument):
    """Embedded document for order items"""
    product_id = fields.ObjectIdField(required=True)
    product_name = fields.StringField(required=True)
    product_image = fields.StringField()
    price = fields.DecimalField(precision=2, required=True)
    quantity = fields.IntField(required=True)
    size = fields.StringField()

    @property
    def subtotal(self):
        return float(self.price) * self.quantity


class ShippingAddress(EmbeddedDocument):
    """Embedded document for shipping address"""
    full_name = fields.StringField(required=True)
    phone = fields.StringField(required=True)
    address = fields.StringField(required=True)
    city = fields.StringField(required=True)
    state = fields.StringField(required=True)
    pincode = fields.StringField(required=True)
    landmark = fields.StringField()


class Order(db.Document):
    ORDER_STATUS = (
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('processing', 'Processing'),
        ('shipped', 'Shipped'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
        ('refunded', 'Refunded')
    )

    PAYMENT_STATUS = (
        ('pending', 'Pending'),
        ('paid', 'Paid'),
        ('failed', 'Failed'),
        ('refunded', 'Refunded')
    )

    PAYMENT_METHOD = (
        ('cod', 'Cash on Delivery'),
        ('upi', 'UPI'),
        ('card', 'Credit/Debit Card'),
        ('netbanking', 'Net Banking')
    )

    # Order identification
    order_number = db.StringField(required=True, unique=True)
    user = fields.ReferenceField('User', required=True)
    
    # Order items
    items = fields.EmbeddedDocumentListField(OrderItem, required=True)
    
    # Pricing
    subtotal = db.DecimalField(precision=2, required=True)
    shipping_cost = db.DecimalField(precision=2, default=0)
    discount = db.DecimalField(precision=2, default=0)
    coupon_code = db.StringField()
    total = db.DecimalField(precision=2, required=True)
    
    # Shipping
    shipping_address = fields.EmbeddedDocumentField(ShippingAddress, required=True)
    
    # Status
    status = db.StringField(choices=ORDER_STATUS, default='pending')
    payment_status = db.StringField(choices=PAYMENT_STATUS, default='pending')
    payment_method = db.StringField(choices=PAYMENT_METHOD, default='cod')
    
    # Tracking
    tracking_number = db.StringField()
    notes = db.StringField()
    
    # Timestamps
    created_at = db.DateTimeField(default=datetime.utcnow)
    updated_at = db.DateTimeField(default=datetime.utcnow)
    shipped_at = db.DateTimeField()
    delivered_at = db.DateTimeField()

    meta = {
        'collection': 'orders',
        'indexes': ['order_number', 'user', 'status', 'created_at'],
        'ordering': ['-created_at']
    }

    @property
    def item_count(self):
        return sum(item.quantity for item in self.items)

    def generate_order_number(self):
        """Generate unique order number"""
        from datetime import datetime
        import random
        timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
        random_suffix = random.randint(100, 999)
        return f"GG{timestamp}{random_suffix}"

    def __repr__(self):
        return f'<Order {self.order_number}>'
