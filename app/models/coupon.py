from datetime import datetime
from app import db


class Coupon(db.Document):
    DISCOUNT_TYPE = (
        ('percentage', 'Percentage'),
        ('fixed', 'Fixed Amount')
    )

    code = db.StringField(max_length=50, required=True, unique=True)
    description = db.StringField(max_length=200)
    discount_type = db.StringField(choices=DISCOUNT_TYPE, default='percentage')
    discount_value = db.DecimalField(precision=2, required=True)
    min_order_amount = db.DecimalField(precision=2, default=0)
    max_discount = db.DecimalField(precision=2)  # For percentage discounts
    usage_limit = db.IntField()  # Total usage limit
    used_count = db.IntField(default=0)
    per_user_limit = db.IntField(default=1)
    is_active = db.BooleanField(default=True)
    valid_from = db.DateTimeField(default=datetime.utcnow)
    valid_until = db.DateTimeField()
    created_at = db.DateTimeField(default=datetime.utcnow)

    meta = {
        'collection': 'coupons',
        'indexes': ['code', 'is_active'],
        'ordering': ['-created_at']
    }

    @property
    def is_valid(self):
        now = datetime.utcnow()
        if not self.is_active:
            return False
        if self.valid_until and now > self.valid_until:
            return False
        if self.usage_limit and self.used_count >= self.usage_limit:
            return False
        return True

    def calculate_discount(self, order_total):
        """Calculate discount for given order total"""
        if order_total < float(self.min_order_amount):
            return 0
        
        if self.discount_type == 'percentage':
            discount = order_total * (float(self.discount_value) / 100)
            if self.max_discount:
                discount = min(discount, float(self.max_discount))
            return round(discount, 2)
        else:
            return float(self.discount_value)

    def __repr__(self):
        return f'<Coupon {self.code}>'















