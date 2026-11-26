from datetime import datetime
from app import db


class Category(db.Document):
    name = db.StringField(max_length=100, required=True, unique=True)
    slug = db.StringField(max_length=100, required=True, unique=True)
    description = db.StringField(max_length=500)
    image = db.StringField(max_length=255)
    icon = db.StringField(max_length=50)  # Font Awesome icon class
    is_active = db.BooleanField(default=True)
    order = db.IntField(default=0)  # For sorting categories
    created_at = db.DateTimeField(default=datetime.utcnow)

    meta = {
        'collection': 'categories',
        'indexes': ['slug', 'name'],
        'ordering': ['order', 'name']
    }

    def __repr__(self):
        return f'<Category {self.name}>'

    @property
    def product_count(self):
        from app.models.product import Product
        return Product.objects(category=self, is_active=True).count()















