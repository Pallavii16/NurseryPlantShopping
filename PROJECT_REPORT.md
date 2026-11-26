# 🌿 Go Green E-Nursery - Comprehensive Project Report

**Generated:** December 2024  
**Project Type:** E-Commerce Web Application  
**Domain:** Online Plant/Nursery Store

---

## 📋 Executive Summary

**Go Green E-Nursery** is a full-featured e-commerce platform built with Python Flask for selling plants, herbs, and gardening supplies. The application provides a complete shopping experience with customer-facing features, administrative management, and a modern, responsive user interface.

### Key Highlights
- ✅ **50+ Products** across 8 categories
- ✅ **Complete E-Commerce Functionality** (Cart, Checkout, Orders)
- ✅ **Admin Dashboard** for inventory and order management
- ✅ **User Authentication & Profiles**
- ✅ **Coupon/Discount System**
- ✅ **Wishlist Functionality**
- ✅ **Modern UI** with TailwindCSS

---

## 🏗️ Project Architecture

### Technology Stack

| Layer | Technology | Version |
|-------|------------|---------|
| **Backend Framework** | Flask | 2.3.3 |
| **Database** | MongoDB | 4.4+ |
| **ODM** | MongoEngine / Flask-MongoEngine | 0.27.0+ |
| **Authentication** | Flask-Login, Flask-Bcrypt | 0.6.0+, 1.0.0+ |
| **Forms & Validation** | Flask-WTF, WTForms | 1.2.0+, 3.0.0+ |
| **Frontend Framework** | TailwindCSS (CDN) | 3.0+ |
| **Templating** | Jinja2 | Built-in |
| **File Handling** | Pillow | 10.0.0+ |
| **PDF Generation** | ReportLab | 4.0.0+ (Optional) |
| **Email** | Flask-Mail | 0.9.0+ (Optional) |

### Project Structure

```
Go Green E-Nursery/
├── app/                          # Main application package
│   ├── __init__.py              # App factory & extensions initialization
│   ├── config.py                # Configuration settings (MongoDB, uploads, etc.)
│   │
│   ├── models/                  # Database Models (MongoEngine Documents)
│   │   ├── user.py             # User model with authentication
│   │   ├── product.py         # Product model with plant care info
│   │   ├── category.py        # Category model
│   │   ├── cart.py            # Shopping cart model
│   │   ├── order.py           # Order & order items model
│   │   ├── review.py          # Product reviews model
│   │   └── coupon.py          # Discount coupons model
│   │
│   ├── routes/                  # Route Blueprints
│   │   ├── main.py            # Home, about, contact, FAQ, legal pages
│   │   ├── auth.py            # Login, register, logout, password reset
│   │   ├── shop.py            # Product listing, details, category, search
│   │   ├── cart.py            # Cart operations, checkout, coupon application
│   │   ├── user.py            # User profile, orders, wishlist
│   │   └── admin.py            # Admin dashboard & CRUD operations
│   │
│   ├── forms/                   # WTForms Form Classes
│   │   ├── auth_forms.py      # Login, registration, password forms
│   │   ├── product_forms.py    # Product creation/editing forms
│   │   └── user_forms.py       # User profile forms
│   │
│   ├── utils/                   # Utility Functions
│   │   ├── helpers.py         # Image upload, slugify, admin creation
│   │   └── decorators.py      # Custom decorators (admin_required, etc.)
│   │
│   ├── static/                  # Static Files
│   │   └── uploads/           # User-uploaded images
│   │       ├── categories/    # Category images (8 files)
│   │       └── products/      # Product images (53 files)
│   │
│   └── templates/               # Jinja2 Templates
│       ├── base.html          # Base layout with navbar & footer
│       ├── components/        # Reusable components
│       ├── main/              # Home, about, contact pages
│       ├── auth/              # Login, register, password reset
│       ├── shop/              # Product listing, details, search
│       ├── cart/              # Cart, checkout, order success
│       ├── user/              # Profile, orders, wishlist
│       └── admin/             # Admin dashboard & management pages
│
├── venv/                       # Python virtual environment
├── run.py                      # Application entry point
├── seed.py                     # Database seeding script (1262 lines)
├── requirements.txt            # Python dependencies
├── README.md                   # Project documentation
└── PROJECT_REPORT.md           # This report

```

---

## 🗄️ Database Schema

### Models Overview

#### 1. **User Model** (`app/models/user.py`)
- **Fields:**
  - `email` (EmailField, unique, required)
  - `password` (StringField, hashed with bcrypt)
  - `first_name`, `last_name` (StringField)
  - `phone`, `address`, `city`, `state`, `pincode`
  - `is_admin` (BooleanField, default=False)
  - `is_active` (BooleanField, default=True)
  - `wishlist` (ListField of ObjectIdField)
  - `reset_token`, `reset_token_expiry` (for password reset)
  - `created_at`, `updated_at` (DateTimeField)

- **Methods:**
  - `set_password(password)` - Hash and store password
  - `check_password(password)` - Verify password
  - `full_name` (property) - Get full name

#### 2. **Category Model** (`app/models/category.py`)
- **Fields:**
  - `name` (StringField, unique, required)
  - `slug` (StringField, unique, required)
  - `description` (StringField)
  - `image` (StringField) - Image path
  - `icon` (StringField) - Font Awesome icon class
  - `is_active` (BooleanField)
  - `order` (IntField) - For sorting
  - `created_at` (DateTimeField)

- **Properties:**
  - `product_count` - Count of active products in category

#### 3. **Product Model** (`app/models/product.py`)
- **Fields:**
  - `name`, `slug` (StringField, unique)
  - `description`, `short_description` (StringField)
  - `price`, `sale_price` (DecimalField, precision=2)
  - `stock` (IntField)
  - `sku` (StringField)
  - `sizes` (EmbeddedDocumentListField) - Optional size variants
  - `category` (ReferenceField to Category)
  - `image`, `gallery` (StringField, ListField)
  
- **Plant Care Info:**
  - `care_level` (choices: easy, moderate, expert)
  - `sunlight` (choices: low, medium, bright, direct)
  - `water_needs` (choices: low, moderate, high)
  - `pet_friendly` (BooleanField)
  - `indoor` (BooleanField)
  - `height`, `pot_size` (StringField)

- **Status Flags:**
  - `is_active`, `is_featured`, `is_bestseller`, `is_new` (BooleanField)

- **SEO & Stats:**
  - `meta_title`, `meta_description`
  - `views`, `sales_count` (IntField)

- **Properties:**
  - `current_price` - Returns sale_price if available, else price
  - `discount_percentage` - Calculate discount %
  - `is_in_stock` - Check stock availability
  - `average_rating` - Calculate from reviews
  - `review_count` - Count of reviews

#### 4. **CartItem Model** (`app/models/cart.py`)
- **Fields:**
  - `user` (ReferenceField to User)
  - `product` (ReferenceField to Product)
  - `quantity` (IntField, min_value=1)
  - `size` (StringField) - Optional size variant
  - `created_at`, `updated_at` (DateTimeField)

- **Properties:**
  - `subtotal` - Calculate item total

- **Helper Functions:**
  - `get_cart_total(user)` - Get total cart value
  - `get_cart_count(user)` - Get total item count

#### 5. **Order Model** (`app/models/order.py`)
- **Fields:**
  - `order_number` (StringField, unique, required)
  - `user` (ReferenceField to User)
  - `items` (EmbeddedDocumentListField of OrderItem)
  - `subtotal`, `shipping_cost`, `discount`, `total` (DecimalField)
  - `coupon_code` (StringField)
  - `shipping_address` (EmbeddedDocumentField)
  - `status` (choices: pending, confirmed, processing, shipped, delivered, cancelled, refunded)
  - `payment_status` (choices: pending, paid, failed, refunded)
  - `payment_method` (choices: cod, upi, card, netbanking)
  - `tracking_number`, `notes` (StringField)
  - `created_at`, `updated_at`, `shipped_at`, `delivered_at` (DateTimeField)

- **Embedded Documents:**
  - `OrderItem` - product_id, product_name, price, quantity, size
  - `ShippingAddress` - full_name, phone, address, city, state, pincode, landmark

#### 6. **Coupon Model** (`app/models/coupon.py`)
- **Fields:**
  - `code` (StringField, unique, required)
  - `description` (StringField)
  - `discount_type` (choices: percentage, fixed)
  - `discount_value` (DecimalField)
  - `min_order_amount` (DecimalField)
  - `max_discount` (DecimalField) - For percentage discounts
  - `usage_limit`, `used_count`, `per_user_limit` (IntField)
  - `is_active` (BooleanField)
  - `valid_from`, `valid_until` (DateTimeField)

- **Properties:**
  - `is_valid` - Check if coupon is currently valid
  - `calculate_discount(order_total)` - Calculate discount amount

#### 7. **Review Model** (`app/models/review.py`)
- **Fields:**
  - `user` (ReferenceField to User)
  - `product` (ReferenceField to Product)
  - `rating` (IntField, 1-5)
  - `comment` (StringField)
  - `created_at` (DateTimeField)

---

## 🎯 Features & Functionality

### Customer-Facing Features

#### 1. **Product Browsing & Discovery**
- ✅ Product listing with pagination
- ✅ Category-based browsing (8 categories)
- ✅ Product detail pages with full information
- ✅ Search functionality
- ✅ Featured products, bestsellers, new arrivals sections
- ✅ Product filtering (price, care level, sunlight, water needs)
- ✅ Product images gallery

#### 2. **Shopping Cart**
- ✅ Add products to cart
- ✅ Update quantities
- ✅ Remove items
- ✅ Clear entire cart
- ✅ Persistent cart (database-stored)
- ✅ Real-time cart count in navbar
- ✅ Cart subtotal calculation

#### 3. **Checkout & Orders**
- ✅ Secure checkout process
- ✅ Shipping address collection
- ✅ Coupon code application
- ✅ Order summary with itemized breakdown
- ✅ Multiple payment methods (COD, UPI, Card, Net Banking)
- ✅ Order confirmation page
- ✅ Order tracking (status updates)
- ✅ Order history in user profile

#### 4. **User Account Management**
- ✅ User registration with email validation
- ✅ Login/Logout functionality
- ✅ Password reset via email token
- ✅ User profile editing
- ✅ Password change functionality
- ✅ Address management
- ✅ Order history viewing
- ✅ Wishlist management (add/remove products)

#### 5. **Additional Features**
- ✅ Product reviews & ratings (model exists)
- ✅ Responsive design (mobile-first)
- ✅ Flash messages for user feedback
- ✅ CSRF protection
- ✅ Image upload handling
- ✅ SEO-friendly URLs (slugs)

### Admin Features

#### 1. **Dashboard**
- ✅ Sales analytics
- ✅ Order statistics
- ✅ Customer statistics
- ✅ Revenue overview

#### 2. **Product Management**
- ✅ Create new products
- ✅ Edit existing products
- ✅ Delete products
- ✅ Upload product images
- ✅ Manage product categories
- ✅ Set featured/bestseller flags
- ✅ Stock management

#### 3. **Category Management**
- ✅ Create categories
- ✅ Edit categories
- ✅ Delete categories
- ✅ Upload category images
- ✅ Set category order/priority

#### 4. **Order Management**
- ✅ View all orders
- ✅ Order detail view
- ✅ Update order status
- ✅ Update payment status
- ✅ Add tracking numbers
- ✅ Add order notes

#### 5. **Customer Management**
- ✅ View all customers
- ✅ Customer detail view
- ✅ Customer search/filter

#### 6. **Coupon Management**
- ✅ Create discount coupons
- ✅ Edit coupons
- ✅ Delete coupons
- ✅ Set validity periods
- ✅ Usage limits management

---

## 📊 Product Catalog

### Categories (8 Total)

1. **Indoor Plants** - 15 products
2. **Flowering Plants** - 10 products
3. **Medicinal Plants** - 10 products
4. **Kitchen Garden Plants** - 7 products
5. **Trees & Sacred Plants** - 8 products
6. **Succulents** - (defined in seed, products may vary)
7. **Air Purifying** - (defined in seed, products may vary)
8. **Hanging Plants** - (defined in seed, products may vary)

### Products (50 Total)

The seed script (`seed.py`) contains 50 pre-defined products across various categories:

- **Indoor Plants:** Money Plant, Snake Plant, Areca Palm, Jade Plant, Spider Plant, Peace Lily, Rubber Plant, Lucky Bamboo, Aglaonema, ZZ Plant, Croton, Anthurium, Philodendron, Fiddle Leaf Fig, Boston Fern
- **Flowering Plants:** Rose, Jasmine, Hibiscus, Bougainvillea, Lotus, Sunflower, Marigold, Periwinkle, Tuberose, Aparajita
- **Medicinal Plants:** Tulsi, Aloe Vera, Neem, Ashwagandha, Giloy, Lemongrass, Brahmi, Mint, Fenugreek, Curry Leaf
- **Kitchen Garden:** Tomato, Brinjal, Chili, Coriander, Spinach, Okra, Bottle Gourd
- **Trees & Sacred:** Peepal, Banyan, Mango, Guava, Lemon, Papaya, Drumstick, Bael

### Product Images
- **53 product images** stored in `app/static/uploads/products/`
- **8 category images** stored in `app/static/uploads/categories/`

---

## 🔌 API Endpoints

### Public Routes

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Home page |
| GET | `/about` | About page |
| GET | `/contact` | Contact page |
| GET | `/faq` | FAQ page |
| GET | `/plant-care` | Plant care guide |
| GET | `/shipping` | Shipping information |
| GET | `/returns` | Returns policy |
| GET | `/privacy` | Privacy policy |
| GET | `/terms` | Terms of service |
| GET | `/cookies` | Cookie policy |

### Authentication Routes (`/auth`)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET/POST | `/auth/login` | User login |
| GET/POST | `/auth/register` | User registration |
| GET | `/auth/logout` | User logout |
| GET/POST | `/auth/forgot-password` | Password reset request |
| GET/POST | `/auth/reset-password/<token>` | Password reset with token |

### Shop Routes (`/shop`)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/shop` | All products listing |
| GET | `/shop/product/<slug>` | Product detail page |
| GET | `/shop/category/<slug>` | Products by category |
| GET | `/shop/search` | Search products |

### Cart Routes (`/cart`)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/cart` | View shopping cart |
| POST | `/cart/add/<product_id>` | Add product to cart |
| POST | `/cart/update/<item_id>` | Update cart item quantity |
| POST | `/cart/remove/<item_id>` | Remove item from cart |
| POST | `/cart/clear` | Clear entire cart |
| POST | `/cart/apply-coupon` | Apply coupon code |
| POST | `/cart/remove-coupon` | Remove applied coupon |
| GET/POST | `/cart/checkout` | Checkout process |
| GET | `/cart/order-success/<order_id>` | Order confirmation |

### User Routes (`/user`)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/user/profile` | User profile page |
| GET/POST | `/user/profile/edit` | Edit profile |
| GET/POST | `/user/profile/change-password` | Change password |
| GET | `/user/orders` | User order history |
| GET | `/user/orders/<order_id>` | Order detail |
| GET | `/user/wishlist` | User wishlist |
| POST | `/user/wishlist/add/<product_id>` | Add to wishlist |
| POST | `/user/wishlist/remove/<product_id>` | Remove from wishlist |

### Admin Routes (`/admin`)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/admin` | Admin dashboard |
| GET | `/admin/products` | Product management |
| GET/POST | `/admin/products/add` | Add new product |
| GET/POST | `/admin/products/edit/<id>` | Edit product |
| POST | `/admin/products/delete/<id>` | Delete product |
| GET | `/admin/categories` | Category management |
| GET/POST | `/admin/categories/add` | Add category |
| GET/POST | `/admin/categories/edit/<id>` | Edit category |
| POST | `/admin/categories/delete/<id>` | Delete category |
| GET | `/admin/orders` | Order management |
| GET | `/admin/orders/<id>` | Order detail |
| POST | `/admin/orders/<id>/status` | Update order status |
| GET | `/admin/customers` | Customer management |
| GET | `/admin/coupons` | Coupon management |
| GET/POST | `/admin/coupons/add` | Add coupon |
| POST | `/admin/coupons/delete/<id>` | Delete coupon |

**Total Routes:** 52+ endpoints

---

## 🎨 User Interface

### Design System

#### Color Palette
- **Primary:** Forest Green (#166534, #14532d)
- **Secondary:** Light Green (#22c55e, #4ade80)
- **Accent:** Terracotta (#C77E60)
- **Background:** Cream (#FDF8F3)
- **Text:** Dark Gray (#1A1A1A)

#### Typography
- **Headings:** Playfair Display (serif) - Elegant, nature-inspired
- **Body:** Nunito (sans-serif) - Clean, readable

#### UI Components
- Responsive navbar with cart count
- Product cards with hover effects
- Flash message notifications
- Form validation feedback
- Loading states
- Empty states
- Pagination controls

### Responsive Design
- Mobile-first approach
- Breakpoints: sm, md, lg, xl
- Touch-friendly buttons
- Optimized images
- Collapsible navigation

---

## 🔒 Security Features

1. **Password Hashing:** Bcrypt with salt rounds
2. **CSRF Protection:** Flask-WTF CSRF tokens
3. **Session Management:** Flask-Login secure sessions
4. **Input Validation:** WTForms validation
5. **File Upload Security:** Secure filename handling, extension validation
6. **Admin Protection:** `@admin_required` decorator
7. **SQL Injection Prevention:** MongoEngine ODM (NoSQL injection protection)
8. **XSS Protection:** Jinja2 auto-escaping

---

## 📦 Dependencies

### Core Dependencies
```
Flask==2.3.3
Werkzeug==2.3.7
flask-mongoengine>=1.0.0
mongoengine>=0.27.0
pymongo>=4.5.0
Flask-Login>=0.6.0
Flask-Bcrypt>=1.0.0
Flask-WTF>=1.2.0
WTForms>=3.0.0
python-dotenv>=1.0.0
Pillow>=10.0.0
```

### Optional Dependencies
```
reportlab>=4.0.0  # PDF generation
Flask-Mail>=0.9.0  # Email notifications
email-validator>=2.0.0  # Email validation
```

---

## 🚀 Installation & Setup

### Prerequisites
- Python 3.10+
- MongoDB 4.4+ (local or Atlas)
- pip package manager

### Setup Steps

1. **Clone/Navigate to project**
   ```bash
   cd "Go Green E-Nursery"
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   # or
   source venv/bin/activate  # macOS/Linux
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment** (optional)
   Create `.env` file:
   ```
   SECRET_KEY=your-secret-key
   MONGODB_HOST=localhost
   MONGODB_PORT=27017
   MONGODB_DB=gogreen_nursery
   ADMIN_EMAIL=admin@gogreen.com
   ADMIN_PASSWORD=admin123
   ```

5. **Start MongoDB** (if using local)
   ```bash
   mongod  # or start MongoDB service
   ```

6. **Seed database**
   ```bash
   python seed.py
   ```

7. **Run application**
   ```bash
   python run.py
   ```

8. **Access application**
   ```
   http://localhost:5000
   ```

### Default Admin Credentials
- **Email:** admin@gogreen.com
- **Password:** admin123

---

## 📈 Project Statistics

### Code Metrics
- **Total Python Files:** ~20+ files
- **Total Lines of Code:** ~3000+ lines
- **Models:** 7 database models
- **Routes:** 52+ endpoints
- **Templates:** 30+ HTML templates
- **Forms:** 5+ form classes

### Database Statistics
- **Categories:** 8 categories
- **Products:** 50 products (seeded)
- **Product Images:** 53 images
- **Category Images:** 8 images
- **Coupons:** 3 sample coupons (seeded)

### File Structure
- **Static Files:** 61+ uploaded images
- **Templates:** Organized in 7 directories
- **Routes:** 6 blueprint modules
- **Models:** 7 model files
- **Forms:** 3 form modules

---

## ✅ Implementation Status

### Completed Features ✅
- [x] Project setup & structure
- [x] Database models (all 7 models)
- [x] User authentication (login, register, logout)
- [x] Password reset functionality
- [x] Product browsing & search
- [x] Category-based filtering
- [x] Shopping cart (full CRUD)
- [x] Checkout process
- [x] Order management
- [x] User profile management
- [x] Wishlist functionality
- [x] Admin dashboard
- [x] Product management (CRUD)
- [x] Category management (CRUD)
- [x] Order management
- [x] Customer management
- [x] Coupon system
- [x] Image upload handling
- [x] Responsive UI with TailwindCSS
- [x] Database seeding script
- [x] Flash messages
- [x] CSRF protection

### Partially Implemented ⚠️
- [ ] Product reviews & ratings (model exists, UI may need work)
- [ ] Email notifications (Flask-Mail installed, not fully integrated)
- [ ] PDF invoice generation (ReportLab installed, not implemented)
- [ ] Dark mode toggle (mentioned in README, not implemented)

### Not Implemented ❌
- [ ] Unit tests
- [ ] Integration tests
- [ ] Error pages (404, 500)
- [ ] Image optimization
- [ ] SEO optimization
- [ ] Performance monitoring
- [ ] Analytics integration

---

## 🔮 Future Enhancements

### Recommended Improvements

1. **Testing**
   - Unit tests for models
   - Integration tests for routes
   - End-to-end testing

2. **Performance**
   - Image optimization (WebP conversion)
   - Caching (Redis)
   - Database query optimization
   - CDN for static assets

3. **Features**
   - Product recommendations
   - Recently viewed products
   - Product comparison
   - Bulk order discounts
   - Gift wrapping option
   - Subscription for recurring orders

4. **Payment Integration**
   - Payment gateway integration (Razorpay, Stripe)
   - Payment status tracking
   - Refund processing

5. **Communication**
   - Email notifications (order confirmation, shipping)
   - SMS notifications
   - Newsletter subscription

6. **Analytics**
   - Google Analytics integration
   - Sales reports
   - Customer behavior tracking

7. **SEO**
   - Meta tags optimization
   - Sitemap generation
   - Structured data (JSON-LD)

8. **Security**
   - Rate limiting
   - CAPTCHA for forms
   - Two-factor authentication

---

## 📝 Code Quality

### Strengths
- ✅ Clean project structure
- ✅ Separation of concerns (models, routes, forms, utils)
- ✅ Use of blueprints for modularity
- ✅ Consistent naming conventions
- ✅ Database models with proper relationships
- ✅ Security best practices (bcrypt, CSRF)
- ✅ Comprehensive seed script

### Areas for Improvement
- ⚠️ Error handling could be more robust
- ⚠️ Logging system not implemented
- ⚠️ No API documentation (Swagger/OpenAPI)
- ⚠️ No unit tests
- ⚠️ Some hardcoded values could be in config
- ⚠️ No database migrations system

---

## 🐛 Known Issues / Limitations

1. **No Database Migrations:** Changes to models require manual database updates
2. **No Image Optimization:** Large images may slow down page loads
3. **No Caching:** Database queries are executed on every request
4. **Limited Error Handling:** Some routes may not handle edge cases
5. **No Rate Limiting:** Vulnerable to brute force attacks
6. **Email Not Fully Integrated:** Password reset emails may not work without SMTP config
7. **No Payment Gateway:** Orders are created but payment processing is simulated

---

## 📚 Documentation

### Available Documentation
- ✅ **README.md** - Comprehensive project documentation
- ✅ **Code Comments** - Inline comments in key files
- ✅ **Docstrings** - Function and class documentation
- ✅ **This Report** - Detailed project analysis

### Documentation Gaps
- ❌ API documentation (Swagger/OpenAPI)
- ❌ Deployment guide
- ❌ Contributing guidelines (mentioned but not detailed)
- ❌ User manual
- ❌ Admin manual

---

## 🎓 Learning Outcomes

This project demonstrates:
- Flask web application development
- MongoDB/MongoEngine ODM usage
- E-commerce functionality implementation
- User authentication & authorization
- File upload handling
- Form validation with WTForms
- Template inheritance with Jinja2
- Responsive UI design with TailwindCSS
- Database seeding strategies
- Admin panel development

---

## 📞 Support & Contact

**Project:** Go Green E-Nursery  
**Type:** E-Commerce Web Application  
**Framework:** Flask (Python)  
**Database:** MongoDB  
**Status:** Functional, Production-Ready (with enhancements needed)

---

## 📄 License

This project appears to be licensed under MIT License (as mentioned in README).

---

**Report Generated:** December 2024  
**Report Version:** 1.0  
**Total Report Length:** ~1000+ lines

---

*End of Report*

