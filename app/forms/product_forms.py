from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed
from wtforms import StringField, TextAreaField, DecimalField, IntegerField, SelectField, BooleanField, SubmitField, DateTimeField
from wtforms.validators import DataRequired, Length, NumberRange, Optional


class ProductForm(FlaskForm):
    name = StringField('Product Name', validators=[
        DataRequired(),
        Length(max=200)
    ])
    short_description = StringField('Short Description', validators=[
        Optional(),
        Length(max=300)
    ])
    description = TextAreaField('Full Description', validators=[
        DataRequired()
    ])
    price = DecimalField('Price (₹)', validators=[
        DataRequired(),
        NumberRange(min=0)
    ])
    sale_price = DecimalField('Sale Price (₹)', validators=[
        Optional(),
        NumberRange(min=0)
    ])
    stock = IntegerField('Stock Quantity', validators=[
        DataRequired(),
        NumberRange(min=0)
    ], default=0)
    sku = StringField('SKU', validators=[
        Optional(),
        Length(max=50)
    ])
    category = SelectField('Category', validators=[DataRequired()])
    
    # Plant details
    care_level = SelectField('Care Level', choices=[
        ('easy', 'Easy'),
        ('moderate', 'Moderate'),
        ('expert', 'Expert')
    ], default='easy')
    sunlight = SelectField('Sunlight Needs', choices=[
        ('low', 'Low Light'),
        ('medium', 'Medium Light'),
        ('bright', 'Bright Indirect'),
        ('direct', 'Direct Sunlight')
    ], default='medium')
    water_needs = SelectField('Watering Needs', choices=[
        ('low', 'Low'),
        ('moderate', 'Moderate'),
        ('high', 'High')
    ], default='moderate')
    pet_friendly = BooleanField('Pet Friendly')
    indoor = BooleanField('Indoor Plant', default=True)
    height = StringField('Height', validators=[
        Optional(),
        Length(max=50)
    ])
    pot_size = StringField('Pot Size', validators=[
        Optional(),
        Length(max=50)
    ])
    
    # Image
    image = FileField('Product Image', validators=[
        FileAllowed(['jpg', 'jpeg', 'png', 'gif', 'webp'], 'Images only!')
    ])
    
    # Status flags
    is_active = BooleanField('Active', default=True)
    is_featured = BooleanField('Featured')
    is_bestseller = BooleanField('Bestseller')
    is_new = BooleanField('New Arrival')
    
    submit = SubmitField('Save Product')


class CategoryForm(FlaskForm):
    name = StringField('Category Name', validators=[
        DataRequired(),
        Length(max=100)
    ])
    description = TextAreaField('Description', validators=[
        Optional(),
        Length(max=500)
    ])
    image = FileField('Category Image', validators=[
        FileAllowed(['jpg', 'jpeg', 'png', 'gif', 'webp'], 'Images only!')
    ])
    icon = StringField('Icon Class (Font Awesome)', validators=[
        Optional(),
        Length(max=50)
    ])
    order = IntegerField('Display Order', validators=[
        Optional(),
        NumberRange(min=0)
    ], default=0)
    is_active = BooleanField('Active', default=True)
    submit = SubmitField('Save Category')


class CouponForm(FlaskForm):
    code = StringField('Coupon Code', validators=[
        DataRequired(),
        Length(max=50)
    ])
    description = StringField('Description', validators=[
        Optional(),
        Length(max=200)
    ])
    discount_type = SelectField('Discount Type', choices=[
        ('percentage', 'Percentage'),
        ('fixed', 'Fixed Amount')
    ], default='percentage')
    discount_value = DecimalField('Discount Value', validators=[
        DataRequired(),
        NumberRange(min=0)
    ])
    min_order_amount = DecimalField('Minimum Order Amount (₹)', validators=[
        Optional(),
        NumberRange(min=0)
    ])
    max_discount = DecimalField('Maximum Discount (₹)', validators=[
        Optional(),
        NumberRange(min=0)
    ])
    usage_limit = IntegerField('Usage Limit', validators=[
        Optional(),
        NumberRange(min=1)
    ])
    valid_until = DateTimeField('Valid Until', validators=[Optional()], format='%Y-%m-%dT%H:%M')
    is_active = BooleanField('Active', default=True)
    submit = SubmitField('Save Coupon')















