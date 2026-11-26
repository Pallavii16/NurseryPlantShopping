# 🌿 Go Green E-Nursery - Setup Guide

Follow these steps to run the project on your computer.

---

## 📋 Prerequisites

Before you begin, make sure you have the following installed:

| Software | Version        | Download Link                                                                        |
| -------- | -------------- | ------------------------------------------------------------------------------------ |
| Python   | 3.10 or higher | [python.org/downloads](https://www.python.org/downloads/)                            |
| MongoDB  | 4.4 or higher  | [mongodb.com/try/download/community](https://www.mongodb.com/try/download/community) |

> **Note:** During Python installation, make sure to check ✅ "Add Python to PATH"

---

## 🚀 Step-by-Step Setup

### Step 1: Extract the Project

Extract the ZIP file to your desired location (e.g., `C:\Projects\go-green-nursery`)

### Step 2: Open Terminal/Command Prompt

Navigate to the project folder:

```bash
cd path/to/go-green-nursery
```

### Step 3: Create Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate Virtual Environment

**Windows (Command Prompt):**

```bash
venv\Scripts\activate
```

**Windows (PowerShell):**

```bash
venv\Scripts\Activate.ps1
```

**Mac/Linux:**

```bash
source venv/bin/activate
```

> You should see `(venv)` at the beginning of your terminal prompt.

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Create Environment File

Create a new file named `.env` in the project root folder with the following content:

```env
# Flask Configuration
SECRET_KEY=your-super-secret-key-change-this

# MongoDB Configuration
MONGODB_DB=gogreen_nursery
MONGODB_HOST=localhost
MONGODB_PORT=27017

# Admin Credentials (change in production)
ADMIN_EMAIL=admin@gogreen.com
ADMIN_PASSWORD=admin123

# Stripe Payment Gateway (Optional - Get keys from https://dashboard.stripe.com/test/apikeys)
STRIPE_PUBLIC_KEY=pk_test_your_publishable_key_here
STRIPE_SECRET_KEY=sk_test_your_secret_key_here
```

### Step 7: Start MongoDB

Make sure MongoDB is running on your system:

**Windows:**

- If installed as a service, it should be running automatically
- Or run: `mongod` in a separate terminal

**Mac (with Homebrew):**

```bash
brew services start mongodb-community
```

**Linux:**

```bash
sudo systemctl start mongod
```

### Step 8: Seed the Database (First Time Only)

This will populate the database with sample categories, products, and coupons:

```bash
python seed.py
```

### Step 9: Run the Application

```bash
python run.py
```

### Step 10: Open in Browser

Open your web browser and go to:

```
http://localhost:5000
```

🎉 **The application should now be running!**

---

## 🔐 Default Login Credentials

| Role      | Email             | Password |
| --------- | ----------------- | -------- |
| **Admin** | admin@gogreen.com | admin123 |

> **Admin Dashboard:** http://localhost:5000/admin

---

## 💳 Testing Stripe Payments (Optional)

If you want to test card payments:

1. Create a free account at [stripe.com](https://stripe.com)
2. Get your **test** API keys from [dashboard.stripe.com/test/apikeys](https://dashboard.stripe.com/test/apikeys)
3. Add them to your `.env` file
4. Restart the application

**Test Card Numbers:**

| Card Number           | Result                |
| --------------------- | --------------------- |
| `4242 4242 4242 4242` | ✅ Successful payment |
| `4000 0000 0000 0002` | ❌ Card declined      |
| `4000 0025 0000 3155` | 🔐 Requires 3D Secure |

Use any future expiration date, any 3-digit CVV, and any 5-digit ZIP code.

---

## 🛠️ Troubleshooting

### "ModuleNotFoundError: No module named 'xxx'"

Make sure your virtual environment is activated and run:

```bash
pip install -r requirements.txt
```

### "Connection refused" or MongoDB errors

Make sure MongoDB is running:

```bash
# Check if MongoDB is running (Windows)
Get-Service MongoDB

# Start MongoDB (Windows)
net start MongoDB
```

### Port 5000 already in use

Either stop the other application using port 5000, or change the port in `run.py`:

```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

### PowerShell Execution Policy Error

If you get an error activating venv in PowerShell, run:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

---

## 📁 Project Structure

```
go-green-nursery/
├── app/
│   ├── models/          # Database models
│   ├── routes/          # URL routes & controllers
│   ├── forms/           # WTForms for validation
│   ├── templates/       # HTML templates
│   ├── static/          # CSS, JS, images, uploads
│   └── utils/           # Helper functions
├── venv/                # Virtual environment (don't share)
├── .env                 # Environment variables (don't share)
├── requirements.txt     # Python dependencies
├── run.py              # Application entry point
├── seed.py             # Database seeder
└── SETUP.md            # This file
```

---

## ❓ Need Help?

If you encounter any issues, please check:

1. Python version: `python --version` (should be 3.10+)
2. MongoDB is running
3. Virtual environment is activated
4. All dependencies are installed

---

Happy coding! 🌱
