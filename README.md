# 🌿 Go Green E-Nursery

A full-featured Nursery Plant Shopping Website built with Python Flask, featuring a beautiful modern UI for browsing, purchasing plants, and managing orders.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-2.3+-000000?style=for-the-badge&logo=flask&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB-4.4+-47A248?style=for-the-badge&logo=mongodb&logoColor=white)
![TailwindCSS](https://img.shields.io/badge/Tailwind-3.0+-38B2AC?style=for-the-badge&logo=tailwind-css&logoColor=white)

---

## 📋 Table of Contents

- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Installation](#-installation)
- [Usage](#-usage)
- [Database Schema](#-database-schema)
- [API Endpoints](#-api-endpoints)
- [Development Roadmap](#-development-roadmap)
- [Screenshots](#-screenshots)

---

## ✨ Features

### Customer Features
- 🌱 Browse plants by categories (Indoor, Outdoor, Flowering, Succulents, etc.)
- 🔍 Search plants with filters (price, size, care level, sunlight needs)
- 🛒 Shopping cart with quantity management
- 💚 Wishlist functionality
- 👤 User registration & authentication
- 📦 Order tracking
- ⭐ Product reviews & ratings
- 🏷️ Discount coupons support

### Admin Features
- 📊 Dashboard with sales analytics
- 🌿 Plant/Product management (CRUD)
- 📁 Category management
- 📋 Order management & status updates
- 👥 Customer management
- 🎫 Coupon/Discount management
- 📈 Inventory tracking

### Additional Features
- 📱 Responsive design (Mobile-first)
- 🌙 Light/Dark mode toggle
- 🔔 Email notifications (optional)
- 📄 Invoice generation (PDF)

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|------------|
| **Backend** | Python 3.10+, Flask 2.3+ |
| **Database** | MongoDB 4.4+ |
| **ODM** | MongoEngine / Flask-MongoEngine |
| **Frontend** | HTML5, TailwindCSS (CDN), JavaScript |
| **Templating** | Jinja2 |
| **Authentication** | Flask-Login, Flask-Bcrypt |
| **Forms** | Flask-WTF |
| **File Uploads** | Werkzeug |
| **PDF Generation** | ReportLab (Optional) |
| **Email** | Flask-Mail (Optional) |

---

## 📁 Project Structure

```
Go Green E-Nursery/
│
├── app/
│   ├── __init__.py              # App factory & extensions
│   ├── config.py                # Configuration settings
│   ├── models/                  # Database models
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── product.py
│   │   ├── category.py
│   │   ├── cart.py
│   │   ├── order.py
│   │   ├── review.py
│   │   └── coupon.py
│   │
│   ├── routes/                  # Route blueprints
│   │   ├── __init__.py
│   │   ├── main.py              # Home, about, contact
│   │   ├── auth.py              # Login, register, logout
│   │   ├── shop.py              # Product listing, details
│   │   ├── cart.py              # Cart operations
│   │   ├── checkout.py          # Checkout & orders
│   │   ├── user.py              # User profile, wishlist
│   │   └── admin.py             # Admin dashboard & management
│   │
│   ├── forms/                   # WTForms
│   │   ├── __init__.py
│   │   ├── auth_forms.py
│   │   ├── product_forms.py
│   │   └── checkout_forms.py
│   │
│   ├── utils/                   # Utility functions
│   │   ├── __init__.py
│   │   ├── helpers.py
│   │   ├── decorators.py
│   │   └── email.py
│   │
│   ├── static/                  # Static files
│   │   ├── css/
│   │   │   └── style.css
│   │   ├── js/
│   │   │   └── main.js
│   │   ├── images/
│   │   │   ├── plants/
│   │   │   └── banners/
│   │   └── uploads/             # User uploaded images
│   │
│   └── templates/               # Jinja2 templates
│       ├── base.html            # Base layout
│       ├── components/          # Reusable components
│       │   ├── navbar.html
│       │   ├── footer.html
│       │   ├── product_card.html
│       │   └── pagination.html
│       ├── main/
│       │   ├── home.html
│       │   ├── about.html
│       │   └── contact.html
│       ├── auth/
│       │   ├── login.html
│       │   └── register.html
│       ├── shop/
│       │   ├── products.html
│       │   ├── product_detail.html
│       │   └── category.html
│       ├── cart/
│       │   ├── cart.html
│       │   └── checkout.html
│       ├── user/
│       │   ├── profile.html
│       │   ├── orders.html
│       │   └── wishlist.html
│       └── admin/
│           ├── dashboard.html
│           ├── products.html
│           ├── orders.html
│           └── customers.html
│
├── migrations/                  # Database migrations
├── tests/                       # Unit tests
│   ├── __init__.py
│   ├── test_auth.py
│   ├── test_shop.py
│   └── test_cart.py
│
├── .env                         # Environment variables
├── .gitignore
├── requirements.txt             # Python dependencies
├── run.py                       # Application entry point
└── README.md
```

---

## 🚀 Installation

### Prerequisites
- Python 3.10 or higher
- pip (Python package manager)
- Git

### Prerequisites
- Python 3.10 or higher
- MongoDB 4.4+ (Local or Atlas)
- pip (Python package manager)

### Step-by-Step Setup

1. **Install MongoDB** (if not already installed)
   ```bash
   # Windows: Download from https://www.mongodb.com/try/download/community
   # Or use MongoDB Atlas (cloud) - free tier available
   ```

2. **Clone/Navigate to the project**
   ```bash
   cd "Go Green E-Nursery"
   ```

3. **Create a virtual environment**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Start MongoDB** (if using local installation)
   ```bash
   # Windows: MongoDB should start as a service
   # Or run: mongod
   ```

6. **Seed sample data**
   ```bash
   python seed.py
   ```

7. **Run the application**
   ```bash
   python run.py
   ```

8. **Access the website**
   ```
   http://localhost:5000
   ```

---

## 💻 Usage

### Default Admin Credentials
```
Email: admin@gogreen.com
Password: admin123
```

### Running in Debug Mode
```bash
flask run --debug
```

### Creating a New Admin User
```bash
flask create-admin --email admin@example.com --password securepassword
```

---

## 🗄️ Database Schema

### Entity Relationship Diagram

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│    User     │     │   Product   │     │  Category   │
├─────────────┤     ├─────────────┤     ├─────────────┤
│ id (PK)     │     │ id (PK)     │     │ id (PK)     │
│ email       │     │ name        │     │ name        │
│ password    │     │ description │     │ slug        │
│ first_name  │     │ price       │     │ image       │
│ last_name   │     │ sale_price  │     │ description │
│ phone       │     │ stock       │     └──────┬──────┘
│ address     │     │ image       │            │
│ is_admin    │     │ category_id ├────────────┘
│ created_at  │     │ care_level  │
└──────┬──────┘     │ sunlight    │
       │            │ water_needs │
       │            │ is_featured │
       │            │ created_at  │
       │            └──────┬──────┘
       │                   │
       ▼                   ▼
┌─────────────┐     ┌─────────────┐
│   Order     │     │   Review    │
├─────────────┤     ├─────────────┤
│ id (PK)     │     │ id (PK)     │
│ user_id(FK) │     │ user_id(FK) │
│ total       │     │ product_id  │
│ status      │     │ rating      │
│ address     │     │ comment     │
│ created_at  │     │ created_at  │
└──────┬──────┘     └─────────────┘
       │
       ▼
┌─────────────┐     ┌─────────────┐
│ OrderItem   │     │  CartItem   │
├─────────────┤     ├─────────────┤
│ id (PK)     │     │ id (PK)     │
│ order_id    │     │ user_id(FK) │
│ product_id  │     │ product_id  │
│ quantity    │     │ quantity    │
│ price       │     │ created_at  │
└─────────────┘     └─────────────┘

┌─────────────┐     ┌─────────────┐
│  Wishlist   │     │   Coupon    │
├─────────────┤     ├─────────────┤
│ id (PK)     │     │ id (PK)     │
│ user_id(FK) │     │ code        │
│ product_id  │     │ discount    │
│ created_at  │     │ min_amount  │
└─────────────┘     │ valid_until │
                    │ is_active   │
                    └─────────────┘
```

---

## 🔗 API Endpoints

### Authentication
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/auth/login` | Login page |
| POST | `/auth/login` | Process login |
| GET | `/auth/register` | Registration page |
| POST | `/auth/register` | Process registration |
| GET | `/auth/logout` | Logout user |

### Shop
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Home page |
| GET | `/shop` | All products |
| GET | `/shop/<slug>` | Product details |
| GET | `/category/<slug>` | Products by category |
| GET | `/search` | Search products |

### Cart
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/cart` | View cart |
| POST | `/cart/add/<id>` | Add to cart |
| POST | `/cart/update/<id>` | Update quantity |
| POST | `/cart/remove/<id>` | Remove from cart |
| POST | `/cart/apply-coupon` | Apply coupon |

### Checkout & Orders
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/checkout` | Checkout page |
| POST | `/checkout` | Process order |
| GET | `/orders` | User orders |
| GET | `/orders/<id>` | Order details |

### User Profile
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/profile` | User profile |
| POST | `/profile/update` | Update profile |
| GET | `/wishlist` | User wishlist |
| POST | `/wishlist/add/<id>` | Add to wishlist |
| POST | `/wishlist/remove/<id>` | Remove from wishlist |

### Admin
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/admin` | Admin dashboard |
| GET | `/admin/products` | Manage products |
| GET | `/admin/products/add` | Add product form |
| POST | `/admin/products/add` | Create product |
| GET | `/admin/products/edit/<id>` | Edit product form |
| POST | `/admin/products/edit/<id>` | Update product |
| POST | `/admin/products/delete/<id>` | Delete product |
| GET | `/admin/orders` | Manage orders |
| POST | `/admin/orders/<id>/status` | Update order status |
| GET | `/admin/categories` | Manage categories |
| GET | `/admin/customers` | View customers |
| GET | `/admin/coupons` | Manage coupons |

---

## 🗺️ Development Roadmap

### Phase 1: Foundation (Week 1-2) ✅
- [x] Project setup & folder structure
- [x] Flask app initialization
- [x] Database models (SQLAlchemy)
- [x] Basic configuration
- [ ] User authentication (Register/Login/Logout)
- [ ] Base template with TailwindCSS
- [ ] Responsive navbar & footer

### Phase 2: Core Shopping (Week 3-4) 🔄
- [ ] Home page with featured plants
- [ ] Product listing page with grid view
- [ ] Product detail page
- [ ] Category pages
- [ ] Search functionality
- [ ] Filtering & sorting
- [ ] Pagination

### Phase 3: Cart & Checkout (Week 5) 📦
- [ ] Shopping cart functionality
- [ ] Add/Update/Remove cart items
- [ ] Cart persistence (session/database)
- [ ] Checkout flow
- [ ] Order creation
- [ ] Order confirmation page

### Phase 4: User Features (Week 6) 👤
- [ ] User profile page
- [ ] Order history
- [ ] Wishlist functionality
- [ ] Product reviews & ratings
- [ ] Address management

### Phase 5: Admin Panel (Week 7-8) ⚙️
- [ ] Admin dashboard with stats
- [ ] Product management (CRUD)
- [ ] Category management
- [ ] Order management
- [ ] Customer management
- [ ] Coupon/Discount system
- [ ] Inventory alerts

### Phase 6: Polish & Extras (Week 9) ✨
- [ ] Dark/Light mode toggle
- [ ] Image optimization
- [ ] SEO optimization
- [ ] Performance improvements
- [ ] Error pages (404, 500)
- [ ] Email notifications
- [ ] Invoice PDF generation

### Phase 7: Testing & Documentation (Week 10) 📝
- [ ] Unit tests
- [ ] Integration tests
- [ ] Code documentation
- [ ] User guide
- [ ] Final bug fixes

---

## 🎨 UI/UX Design

### Color Palette
```css
:root {
  --primary: #2D5A27;      /* Forest Green */
  --secondary: #8BC34A;    /* Light Green */
  --accent: #FF9800;       /* Orange */
  --background: #F5F5DC;   /* Beige */
  --text: #1A1A1A;         /* Dark Gray */
  --white: #FFFFFF;
  --success: #4CAF50;
  --warning: #FFC107;
  --error: #F44336;
}
```

### Typography
- **Headings**: Playfair Display (Elegant, nature-inspired)
- **Body**: Nunito (Clean, readable)

---

## 📸 Screenshots

> Screenshots will be added as development progresses

| Home Page | Shop Page |
|-----------|-----------|
| ![Home](docs/screenshots/home.png) | ![Shop](docs/screenshots/shop.png) |

| Product Detail | Cart |
|----------------|------|
| ![Product](docs/screenshots/product.png) | ![Cart](docs/screenshots/cart.png) |

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 📞 Contact

**Go Green E-Nursery**
- Website: [localhost:5000](http://localhost:5000)
- Email: support@gogreen.local

---

<p align="center">
  Made with 💚 for plant lovers
</p>

