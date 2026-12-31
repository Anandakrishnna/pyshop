# PyShop

A basic grocery store web application built with **Python 3** and **Django**.

## Features

- **Storefront Homepage (`/`) & Products (`/products/`):** Displays all grocery products in the database with name, price, and current stock status.
- **Admin Dashboard (`/admin/`):** Manage `Product` entries (`name`, `price`, `stock`) and update stock quantities inline from the product list.
- **Clean URL Routing:** Includes `/`, `/products/`, `/about/`, `/contact/`, `/shopping-cart/` (placeholder for future cart work), and `/admin/`.

## Tech Stack

- **Python:** 3.x (developed on Python 3.14.2)
- **Framework:** Django 6.1.4
- **Database:** SQLite (`db.sqlite3`, local only and ignored by Git)

## Project Structure

```text
pyshop/
├── manage.py
├── products/
│   ├── admin.py
│   ├── apps.py
│   ├── migrations/
│   │   └── 0001_initial.py
│   ├── models.py
│   ├── templates/
│   │   └── products/
│   │       ├── _product_list.html
│   │       ├── about.html
│   │       ├── base.html
│   │       ├── contact.html
│   │       ├── home.html
│   │       ├── products.html
│   │       └── shopping_cart.html
│   ├── tests.py
│   ├── urls.py
│   └── views.py
└── pyshop/
    ├── asgi.py
    ├── prd.md
    ├── settings.py
    ├── urls.py
    └── wsgi.py
```

## Available Routes

| Route | Description |
|---|---|
| `/` | Storefront homepage displaying all products |
| `/products/` | Product catalog listing |
| `/about/` | About PyShop information page |
| `/contact/` | Store contact page |
| `/shopping-cart/` | Placeholder page for future shopping cart functionality |
| `/admin/` | Django admin interface for managing products and stock |

## Local Setup

1. **Create and activate a virtual environment**

   Windows (PowerShell):
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   macOS / Linux:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. **Install Django**

   ```bash
   pip install django
   ```

3. **Apply database migrations**

   ```bash
   python manage.py migrate
   ```

4. **Create an admin user**

   ```bash
   python manage.py createsuperuser
   ```

5. **Start the development server**

   ```bash
   python manage.py runserver
   ```

6. **Open in your browser**
   - Storefront: `http://127.0.0.1:8000/`
   - Admin Dashboard: `http://127.0.0.1:8000/admin/`

## Running Tests

```bash
python manage.py test
```

## Future Enhancements

Planned extensions outlined in [pyshop/prd.md](pyshop/prd.md) include product details, categories, interactive shopping cart functionality, customer authentication, and checkout/order management.
