# Fresh Nest Food Market 🥦

Fresh Nest is a premium, high-fidelity online food market built with Flask and Vanilla CSS. It features a curated selection of 100+ organic and artisanal food products, presented in a modern glassmorphic interface.

**Developed by Tonde**

## ✨ Features

- **Premium UI**: Modern dark theme with glassmorphism, smooth animations, and responsive layouts.
- **Product Catalog**: Dynamic browsing with featured collections.
- **Shopping Cart**: Fully functional session-based cart (Add/Remove/Update).
- **Authentication**: Secure user registration and login/logout system.
- **Database Architecture**: SQLite with SQLAlchemy ORM handling Users, Products, Categories, and Orders.

## 🚀 Quick Start

### 1. Installation
Ensure you have Python installed, then install the required dependencies:
```bash
pip install -r requirements.txt
```

### 2. Database Initialization
Seed the database with sample products and categories:
```bash
python seed.py
```

### 3. Run the App
Start the development server:
```bash
python app.py
```
Visit `http://127.0.0.1:5000` in your browser.

## 🛠️ Tech Stack

- **Backend**: Flask (Python)
- **Database**: SQLite & SQLAlchemy
- **Security**: Flask-Bcrypt & Flask-Login
- **Frontend**: HTML5, Vanilla CSS, Vanilla JS

## ⚖️ License
This project is licensed under the MIT License - see the `LICENSE` file for details.
