from datetime import datetime
from mongoengine import fields
from app import db


class Review(db.Document):
    user = fields.ReferenceField('User', required=True)
    product = fields.ReferenceField('Product', required=True)
    rating = db.IntField(required=True, min_value=1, max_value=5)
    title = db.StringField(max_length=100)
    comment = db.StringField(max_length=1000)
    is_verified_purchase = db.BooleanField(default=False)
    is_approved = db.BooleanField(default=True)
    helpful_count = db.IntField(default=0)
    created_at = db.DateTimeField(default=datetime.utcnow)
    updated_at = db.DateTimeField(default=datetime.utcnow)

    meta = {
        'collection': 'reviews',
        'indexes': ['user', 'product', 'rating'],
        'ordering': ['-created_at']
    }

    def __repr__(self):
        return f'<Review {self.product.name} - {self.rating} stars>'
