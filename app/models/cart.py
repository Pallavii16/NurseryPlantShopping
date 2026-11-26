from datetime import datetime
from mongoengine import fields
from app import db


class CartItem(db.Document):
    user = fields.ReferenceField('User', required=True)
    product = fields.ReferenceField('Product', required=True)
    quantity = db.IntField(default=1, min_value=1)
    size = db.StringField()  # If product has size variants
    created_at = db.DateTimeField(default=datetime.utcnow)
    updated_at = db.DateTimeField(default=datetime.utcnow)

    meta = {
        'collection': 'cart_items',
        'indexes': ['user', 'product'],
        'ordering': ['-created_at']
    }

    @property
    def subtotal(self):
        """Calculate subtotal for this cart item"""
        if self.size and self.product.sizes:
            # Find price for specific size
            for size_variant in self.product.sizes:
                if size_variant.size == self.size:
                    return float(size_variant.price) * self.quantity
        return float(self.product.current_price) * self.quantity

    def __repr__(self):
        return f'<CartItem {self.product.name} x {self.quantity}>'


def get_cart_total(user):
    """Get total cart value for a user"""
    cart_items = CartItem.objects(user=user)
    return sum(item.subtotal for item in cart_items)


def get_cart_count(user):
    """Get total number of items in cart"""
    cart_items = CartItem.objects(user=user)
    return sum(item.quantity for item in cart_items)
