# Book Manager — Django Book Catalog

A responsive book catalog web app inspired by the provided screenshots. It supports adding, viewing, editing, searching, and deleting books, including uploading a book-cover image.

## Features
- Home page with welcome message and navigation
- Book catalog displayed as responsive cards
- Add a book (title, author, description, cover image)
- View complete book details
- Edit book details and replace cover image
- Delete book with a confirmation page
- Search books by title or author
- Django Admin support

## Database backends (four)
The project is configured to use any one of these Django database backends by changing `DB_ENGINE` in `.env`:
1. SQLite (default; easiest to run)
2. PostgreSQL
3. MySQL
4. Oracle

The app uses Django ORM, so the same catalog features work with any configured backend. SQLite is selected by default. For PostgreSQL, MySQL, or Oracle, install the matching optional driver listed in `requirements.txt` and provide your database credentials in `.env`.

## Run locally (SQLite)
1. Install Python 3.10 or newer.
2. Open a terminal in the `myproject` folder.
3. Create a virtual environment:
   - Windows: `py -m venv venv` then `venv\\Scripts\\activate`
   - macOS/Linux: `python3 -m venv venv` then `source venv/bin/activate`
4. Install packages: `pip install -r requirements.txt`
5. Copy `.env.example` to `.env` (keep `DB_ENGINE=sqlite`).
6. Create database tables: `python manage.py migrate`
7. Start the server: `python manage.py runserver`
8. Open `http://127.0.0.1:8000/`

## Switch database backend
Edit `.env` and set `DB_ENGINE` to `postgresql`, `mysql`, or `oracle`. Then set `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, and `DB_PORT` to match your database server. Install the matching driver first, then run `python manage.py migrate`.

## Optional admin account
Run `python manage.py createsuperuser`, then visit `http://127.0.0.1:8000/admin/`.

## Project structure
- `myproject/` — Django project settings and URL configuration
- `catalog/` — book model, forms, views, URLs, admin, migration
- `templates/` — HTML pages
- `static/css/` — responsive front-end styling
- `media/book_covers/` — uploaded book cover images (created when needed)

Note: This starter package does not include a pre-populated catalog. Add your own books through the Add New Book page.
