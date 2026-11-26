from datetime import datetime
from flask_login import UserMixin
from mongoengine import fields
from app import db, login_manager, bcrypt


class User(UserMixin, db.Document):
    email = db.EmailField(required=True, unique=True)
    password = db.StringField(required=True)
    first_name = db.StringField(max_length=50, required=True)
    last_name = db.StringField(max_length=50, required=True)
    phone = db.StringField(max_length=20)
    address = db.StringField(max_length=500)
    city = db.StringField(max_length=100)
    state = db.StringField(max_length=100)
    pincode = db.StringField(max_length=10)
    is_admin = db.BooleanField(default=False)
    is_active = db.BooleanField(default=True)
    wishlist = fields.ListField(fields.ObjectIdField())
    reset_token = db.StringField()
    reset_token_expiry = db.DateTimeField()
    created_at = db.DateTimeField(default=datetime.utcnow)
    updated_at = db.DateTimeField(default=datetime.utcnow)

    meta = {
        'collection': 'users',
        'indexes': ['email'],
        'ordering': ['-created_at']
    }

    def set_password(self, password):
        self.password = bcrypt.generate_password_hash(password).decode('utf-8')

    def check_password(self, password):
        return bcrypt.check_password_hash(self.password, password)

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    def get_id(self):
        return str(self.id)

    def __repr__(self):
        return f'<User {self.email}>'


@login_manager.user_loader
def load_user(user_id):
    return User.objects(id=user_id).first()
