from flask import Flask
from flask_mongoengine import MongoEngine
from flask_login import LoginManager
from flask_bcrypt import Bcrypt
from flask_wtf.csrf import CSRFProtect
from app.config import Config

# Initialize extensions
db = MongoEngine()
login_manager = LoginManager()
bcrypt = Bcrypt()
csrf = CSRFProtect()


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialize extensions with app
    db.init_app(app)
    login_manager.init_app(app)
    bcrypt.init_app(app)
    csrf.init_app(app)

    # Configure login manager
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Please log in to access this page.'
    login_manager.login_message_category = 'info'

    # Register blueprints
    from app.routes.main import main_bp
    from app.routes.auth import auth_bp
    from app.routes.shop import shop_bp
    from app.routes.cart import cart_bp
    from app.routes.user import user_bp
    from app.routes.admin import admin_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(shop_bp, url_prefix='/shop')
    app.register_blueprint(cart_bp, url_prefix='/cart')
    app.register_blueprint(user_bp, url_prefix='/user')
    app.register_blueprint(admin_bp, url_prefix='/admin')

    # Create default admin user if not exists
    with app.app_context():
        from app.models.user import User
        from app.utils.helpers import create_default_admin
        create_default_admin()

    # Context processor for cart count
    @app.context_processor
    def inject_cart_count():
        from flask_login import current_user
        if current_user.is_authenticated:
            from app.models.cart import get_cart_count
            return {'cart_count': get_cart_count(current_user.id)}
        return {'cart_count': 0}
    
    # Template filter to convert UTC to IST
    @app.template_filter('ist_time')
    def ist_time_filter(dt):
        """Convert UTC datetime to IST for display"""
        if dt is None:
            return None
        from datetime import timezone, timedelta
        # If datetime is naive (no timezone), assume it's UTC
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        # Convert to IST (UTC+5:30)
        ist = timezone(timedelta(hours=5, minutes=30))
        return dt.astimezone(ist)

    return app

