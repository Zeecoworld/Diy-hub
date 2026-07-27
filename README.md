# DIYHub - Django DIY Tutorials & Affiliate Blog

A production-ready DIY tutorials platform built with Django. Pinterest-inspired
layout, category browsing, project tutorials with materials/tools/safety
tips, affiliate product boxes, likes/bookmarks/comments, newsletter capture,
and full SEO basics (sitemap, meta tags, Open Graph).

## Tech stack

- Python 3.12+, Django 6
- SQLite by default locally; Render Postgres in production
- Bootstrap 5 + Bootstrap Icons (via CDN)
- Cloudinary for durable media uploads
- WhiteNoise for static file serving
- Gunicorn + Docker for deployment

## Project structure

```text
diyhub_project/   # Django settings, root urls, wsgi/asgi
core/             # Site settings, About/Contact pages, FAQ, sitemaps
blog/             # Categories, Tags, Posts, Comments, Likes, Bookmarks, Affiliate products
newsletter/       # Newsletter subscriber capture
accounts/         # Signup (login/logout use Django's built-in auth views)
templates/        # All HTML templates (base.html + per-app folders)
static/css/       # custom.css - design tokens & components
```

## Local setup

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env            # then edit values as needed
python manage.py migrate
python manage.py createsuperuser
python manage.py seed_demo_data  # optional: adds sample categories/posts/FAQs
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` for the site and `http://127.0.0.1:8000/admin/`
to manage content.

## Environment variables

See `.env.example`. Key ones:

- `DJANGO_SECRET_KEY` - set a long random string in production
- `DJANGO_DEBUG` - `False` in production
- `DJANGO_ALLOWED_HOSTS` - comma-separated list of your domain(s)
- `DJANGO_CSRF_TRUSTED_ORIGINS` - comma-separated trusted origins with scheme
- `SITE_DOMAIN` - hostname used in sitemap and site metadata
- `DATABASE_URL` - Postgres connection URL for production
- `CLOUDINARY_URL` - Cloudinary connection URL for media uploads
- `EMAIL_BACKEND` / `DEFAULT_FROM_EMAIL` - configure SMTP to send real emails;
  defaults to console logging

## Content model

- **Categories** - name, slug, description, image
- **Tags**
- **Posts** - title, category, tags, featured image, excerpt, rich content,
  video embed URL, difficulty, estimated cost/time, materials, tools,
  safety tips, meta description, status (draft/published), featured flag
- **Affiliate Products** - attached to a post; image, price, rating, pros/cons,
  best-for, affiliate link
- **Comments** - tied to logged-in users, moderatable via `is_approved`
- **Newsletter Subscribers**
- **Contact Messages** - submitted via the Contact page, readable in admin
- **FAQs** - shown on the Contact page
- **Site Settings** - single record controlling site name, tagline, social
  links, footer text, and Google Analytics ID

## Deployment (Docker)

```bash
cp .env.example .env   # fill in real values
docker compose up --build -d
```

This builds the image, runs `collectstatic`, and serves the app with
Gunicorn on port 8000. Put Nginx or a platform load balancer in front of it
for TLS termination.

## Render deployment (without Docker)

This project is set up to work with Render Postgres through `DATABASE_URL`
and Cloudinary through `CLOUDINARY_URL`. You can deploy it through the Render
dashboard or with the included `render.yaml` Blueprint.

### Option 1: Use the included Blueprint

1. Push this project to GitHub.
2. In Render, create a new Blueprint and point it at the repo.
3. Render will create:
   - a Python web service
   - a Render Postgres database
4. In Cloudinary, create an account and copy your API environment variable.
5. In Render, set `CLOUDINARY_URL` on the web service.
6. After the first deploy, create a Django admin user from the Render shell:
   `python manage.py createsuperuser`

### Option 2: Create the service manually

1. Create a Render Postgres database.
2. Create a new Render Web Service using this repo.
3. Choose `Python` as the runtime.
4. Set:
   - Build Command: `bash build.sh`
   - Start Command: `bash start.sh`
5. Add these environment variables:
   - `DJANGO_SECRET_KEY`
   - `DJANGO_DEBUG=False`
   - `DJANGO_ALLOWED_HOSTS=your-app.onrender.com`
   - `DJANGO_CSRF_TRUSTED_ORIGINS=https://your-app.onrender.com`
   - `SITE_DOMAIN=your-app.onrender.com`
   - `DATABASE_URL` = the connection string from your Render Postgres instance
   - `CLOUDINARY_URL` = the API environment variable from your Cloudinary dashboard
6. After deploy, run `python manage.py createsuperuser` from the Render shell.

### Notes for Render

- `build.sh` installs dependencies and runs `collectstatic`.
- `start.sh` applies migrations before starting Gunicorn.
- If you change the Render service name, update `SITE_DOMAIN` to match the
  public `onrender.com` hostname Render assigns.
- Static files are served by WhiteNoise.
- Uploaded media goes to Cloudinary when `CLOUDINARY_URL` is set.
- Existing local `/media/...` files are not migrated automatically. Re-upload
  them in admin or run a one-time migration script if you need to preserve them.

## Notes for a buyer / new owner

- Demo data (`seed_demo_data`) is safe to delete - clear it from the admin
  or drop `db.sqlite3` and re-run `migrate` for a clean slate.
- Replace category/post images via the admin; nothing is hardcoded.
- The default superuser created during setup should have its password
  rotated immediately after handover.
- Update `Site Settings` in the admin (site name, tagline, socials,
  Google Analytics ID) before launch - templates pull from that record.
- `robots.txt` and `sitemap.xml` are already wired up and will reflect
  whatever posts/categories exist in the database.
