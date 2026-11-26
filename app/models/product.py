from datetime import datetime
from mongoengine import fields, EmbeddedDocument
from app import db


class ProductSize(EmbeddedDocument):
    """Embedded document for product size variants"""
    size = fields.StringField(required=True)  # small, medium, large
    price = fields.DecimalField(precision=2, required=True)
    stock = fields.IntField(default=0)


class Product(db.Document):
    name = db.StringField(max_length=200, required=True)
    slug = db.StringField(max_length=200, required=True, unique=True)
    description = db.StringField(required=True)
    short_description = db.StringField(max_length=300)
    
    # Pricing
    price = db.DecimalField(precision=2, required=True)
    sale_price = db.DecimalField(precision=2)
    
    # Stock
    stock = db.IntField(default=0)
    sku = db.StringField(max_length=50)
    
    # Size variants (optional)
    sizes = fields.EmbeddedDocumentListField(ProductSize)
    
    # Category - use mongoengine ReferenceField directly
    category = fields.ReferenceField('Category', required=True)
    
    # Images
    image = db.StringField(max_length=255)  # Main image
    gallery = fields.ListField(fields.StringField(max_length=255))  # Additional images
    
    # Plant Care Info
    care_level = db.StringField(choices=['easy', 'moderate', 'expert'], default='easy')
    sunlight = db.StringField(choices=['low', 'medium', 'bright', 'direct'], default='medium')
    water_needs = db.StringField(choices=['low', 'moderate', 'high'], default='moderate')
    pet_friendly = db.BooleanField(default=False)
    indoor = db.BooleanField(default=True)
    
    # Additional info
    height = db.StringField(max_length=50)  # e.g., "30-40 cm"
    pot_size = db.StringField(max_length=50)  # e.g., "6 inch"
    
    # Status
    is_active = db.BooleanField(default=True)
    is_featured = db.BooleanField(default=False)
    is_bestseller = db.BooleanField(default=False)
    is_new = db.BooleanField(default=False)
    
    # SEO
    meta_title = db.StringField(max_length=100)
    meta_description = db.StringField(max_length=300)
    
    # Stats
    views = db.IntField(default=0)
    sales_count = db.IntField(default=0)
    
    # Timestamps
    created_at = db.DateTimeField(default=datetime.utcnow)
    updated_at = db.DateTimeField(default=datetime.utcnow)

    meta = {
        'collection': 'products',
        'indexes': [
            'slug',
            'category',
            'is_active',
            'is_featured',
        ],
        'ordering': ['-created_at']
    }

    @property
    def current_price(self):
        """Returns sale price if available, otherwise regular price"""
        if self.sale_price and self.sale_price < self.price:
            return self.sale_price
        return self.price

    @property
    def discount_percentage(self):
        """Calculate discount percentage"""
        if self.sale_price and self.sale_price < self.price:
            discount = ((self.price - self.sale_price) / self.price) * 100
            return int(discount)
        return 0

    @property
    def is_in_stock(self):
        return self.stock > 0

    @property
    def average_rating(self):
        from app.models.review import Review
        reviews = Review.objects(product=self)
        if reviews:
            total = sum(r.rating for r in reviews)
            return round(total / len(reviews), 1)
        return 0

    @property
    def review_count(self):
        from app.models.review import Review
        return Review.objects(product=self).count()

    def __repr__(self):
        return f'<Product {self.name}>'
