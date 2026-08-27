# DIYHub, Django DIY Tutorials, Affiliate Blog and Content Platform

**DIYHub** is a production ready **Django web application** for publishing DIY tutorials, project guides, how to articles, affiliate product recommendations, and educational content.

The platform combines a Pinterest inspired visual layout with a structured content management system, SEO friendly publishing features, user engagement tools, newsletter capture, affiliate product sections, and production deployment support.

It is built with **Python, Django, Bootstrap, PostgreSQL, Cloudinary, Gunicorn, Docker, and Render**.

This project demonstrates how to build a scalable **Django content platform, tutorial website, affiliate blog, SEO focused website, and custom publishing system**.

## Live Demo

Add your deployed application here:

**Live Website:** www.zeecomedia.net

**GitHub Repository:** https://github.com/Zeecoworld/Diy-hub

**Developer:** ISAAC YAKUBU

**Contact:** engrisaac1234@gmail.com

## Why DIYHub?

DIYHub was designed for businesses, content creators, publishers, bloggers, affiliate marketers, and organizations that need a custom content platform rather than a basic static website.

The platform provides:

* Structured DIY project tutorials
* Categories and tags
* Rich tutorial content
* Materials and tools sections
* Project difficulty and estimated cost
* Safety recommendations
* Affiliate product recommendations
* User likes and bookmarks
* Moderated comments
* Newsletter subscription
* Contact form and message management
* SEO metadata
* XML sitemap
* Robots.txt
* Open Graph metadata
* Responsive Bootstrap interface
* Cloud based image storage
* Production ready deployment configuration

## Key Features

### DIY Tutorial Publishing

Create detailed project tutorials containing:

* Project title
* Featured image
* Category
* Tags
* Excerpt
* Rich content
* Video embed
* Difficulty level
* Estimated project cost
* Estimated completion time
* Required materials
* Required tools
* Safety tips
* Publication status
* Featured content status
* SEO meta description

This structure makes the platform suitable for publishing **DIY tutorials, home improvement guides, woodworking projects, craft tutorials, repair guides, gardening tutorials, and how to articles**.

### SEO Friendly Content Architecture

DIYHub includes foundational SEO functionality designed to make published content easier for search engines to understand and index.

Included features include:

* Custom page titles
* Meta descriptions
* Canonical URL support
* XML sitemap
* Robots.txt
* Open Graph metadata
* Search friendly slugs
* Structured content categories
* SEO friendly article URLs
* Image metadata and alt text support
* Internal linking opportunities
* Breadcrumb navigation support
* Mobile responsive pages

The architecture can be extended with additional structured data such as Article, BreadcrumbList, Organization, and WebSite schema.

### Affiliate Product Recommendations

Tutorials can contain related affiliate products.

Each affiliate product can include:

* Product name
* Product image
* Price
* Rating
* Affiliate URL
* Pros
* Cons
* Best for
* Related tutorial

This makes DIYHub suitable for building **affiliate marketing websites, product recommendation blogs, niche content websites, and monetized tutorial platforms**.

### User Engagement

Registered users can:

* Create accounts
* Log in and log out
* Like tutorials
* Bookmark tutorials
* Leave comments
* Manage saved content

Comments can be moderated through the Django admin interface before appearing publicly.

### Newsletter Capture

Visitors can subscribe to the newsletter through the website.

Subscriber records are stored through the newsletter application and can be connected to an external email marketing provider when required.

### Django Admin

The Django admin provides centralized management for:

* Site settings
* Categories
* Tags
* Tutorials
* Affiliate products
* Comments
* Newsletter subscribers
* Contact messages
* FAQs
* Users

This allows non technical administrators to manage the website without modifying source code.

## Technology Stack

| Technology | Purpose |
| **Python 3.12+** | Backend programming |
| **Django 6** | Web application framework |
| **PostgreSQL** | Production database |
| **SQLite** | Local development database |
| **Bootstrap 5** | Responsive frontend |
| **Bootstrap Icons** | Interface icons |
| **Cloudinary** | Persistent media storage |
| **WhiteNoise** | Static file serving |
| **Gunicorn** | Production WSGI server |
| **Docker** | Containerized deployment |
| **Render** | Production hosting |

## Project Architecture

```text
diyhub_project/
│
├── diyhub_project/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── core/
│   ├── Site Settings
│   ├── About
│   ├── Contact
│   ├── FAQ
│   └── Sitemaps
│
├── blog/
│   ├── Categories
│   ├── Tags
│   ├── Posts
│   ├── Comments
│   ├── Likes
│   ├── Bookmarks
│   └── Affiliate Products
│
├── newsletter/
│   └── Subscriber Management
│
├── accounts/
│   └── User Authentication
│
├── templates/
│   ├── base.html
│   └── application templates
│
├── static/
│   └── css/
│
├── media/
│
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── render.yaml
├── build.sh
├── start.sh
├── manage.py
└── README.md
```

## Content Model

### Categories

Categories organize tutorials into logical subject areas.

Fields include:

* Name
* Slug
* Description
* Image

### Tags

Tags provide additional content classification and internal linking opportunities.

### Posts

Posts represent the main DIY tutorials.

They contain:

* Title
* Slug
* Category
* Tags
* Featured image
* Excerpt
* Rich content
* Video URL
* Difficulty
* Estimated cost
* Estimated time
* Materials
* Tools
* Safety tips
* Meta description
* Publication status
* Featured status

### Affiliate Products

Products can be associated with individual tutorials and displayed as product recommendation cards.

### Comments

Comments belong to authenticated users and include moderation controls.

### Likes

Authenticated users can like tutorials.

### Bookmarks

Users can save tutorials for later access.

### Newsletter Subscribers

Stores visitor email addresses for newsletter communication.

### Contact Messages

Stores messages submitted through the website contact form.

### FAQs

Frequently asked questions can be managed from the Django admin.

### Site Settings

A centralized settings record controls:

* Website name
* Tagline
* Social media links
* Footer content
* Google Analytics measurement ID

## Local Development

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd diyhub
```

Create a virtual environment:

```bash
python3 -m venv venv
```

Activate it on Linux or macOS:

```bash
source venv/bin/activate
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create the environment file:

```bash
cp .env.example .env
```

Run database migrations:

```bash
python manage.py migrate
```

Create an administrator:

```bash
python manage.py createsuperuser
```

Optional demo content:

```bash
python manage.py seed_demo_data
```

Start the development server:

```bash
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
```

Admin:

```text
http://127.0.0.1:8000/admin/
```

## Environment Variables

Configure the following variables for production:

```text
DJANGO_SECRET_KEY=
DJANGO_DEBUG=False
DJANGO_ALLOWED_HOSTS=
DJANGO_CSRF_TRUSTED_ORIGINS=
SITE_DOMAIN=
DATABASE_URL=
CLOUDINARY_URL=
EMAIL_BACKEND=
DEFAULT_FROM_EMAIL=
```

Never commit your real `.env` file, production credentials, API keys, database credentials, or Django secret key to GitHub.

Django specifically recommends keeping production secrets out of source control and running the deployment security checks before production deployment.

## Production Deployment

DIYHub supports production deployment using Docker or Render.

### Docker

Build the application:

```bash
docker compose up --build -d
```

The production container is configured to:

* Install dependencies
* Run static file collection
* Apply database migrations
* Start Gunicorn
* Serve the Django application

A reverse proxy or managed load balancer should be used for HTTPS termination.

### Render

DIYHub supports Render Postgres and Cloudinary.

The deployment can be configured through the included Render Blueprint.

Required production configuration includes:

```text
DJANGO_SECRET_KEY
DJANGO_DEBUG
DJANGO_ALLOWED_HOSTS
DJANGO_CSRF_TRUSTED_ORIGINS
SITE_DOMAIN
DATABASE_URL
CLOUDINARY_URL
```

After deployment, create the administrator through the Render shell:

```bash
python manage.py createsuperuser
```

## Production Security Checklist

Before launching the application:

```bash
python manage.py check --deploy
```

Confirm that:

* DEBUG is disabled
* SECRET_KEY is stored securely
* ALLOWED_HOSTS is configured
* CSRF trusted origins are configured
* HTTPS is enabled
* Secure cookies are enabled
* HSTS is configured appropriately
* Database credentials are not committed
* Cloudinary credentials are not committed
* Production email credentials are protected
* Admin credentials are strong
* Error pages do not expose sensitive information
* Production uses Gunicorn rather than Django development server

Django recommends running the deployment checks and reviewing security, HTTPS, performance, and error reporting configuration before production deployment.

## SEO Configuration

DIYHub is designed with SEO in mind.

Recommended production configuration includes:

### Technical SEO

* XML sitemap
* Robots.txt
* Canonical URLs
* SEO friendly URLs
* Custom meta titles
* Meta descriptions
* Open Graph metadata
* Social sharing metadata
* Responsive design
* Fast static file delivery
* Image optimization
* Breadcrumb navigation
* Internal linking

### Content SEO

The tutorial architecture supports content targeting around search queries such as:

```text
DIY tutorials
DIY projects
DIY project ideas
home improvement tutorials
woodworking projects
craft tutorials
home repair guides
DIY tools
DIY materials
how to DIY projects
beginner DIY projects
```

The actual production site should target keywords based on search demand, competition, user intent, and the site's specific niche rather than inserting keywords artificially.

## Recommended SEO Enhancements

For a production content website, consider adding:

* Automatic canonical URL generation
* Article structured data
* Breadcrumb structured data
* Organization structured data
* WebSite structured data
* Author profiles
* Published and updated dates
* Related posts
* Category landing page SEO
* Search functionality
* Pagination with crawl friendly URLs
* Image alt text validation
* Automatic image resizing
* WebP or AVIF image delivery
* Lazy loading
* Content table of contents
* Related tutorial recommendations
* Broken link monitoring
* Google Search Console integration
* Analytics integration

## Testing

Before deployment:

```bash
python manage.py test
```

Also test:

* User registration
* Login and logout
* Tutorial publishing
* Category navigation
* Tag navigation
* Comments
* Likes
* Bookmarks
* Newsletter subscription
* Contact forms
* Affiliate links
* Image uploads
* Sitemap
* Robots.txt
* Mobile responsiveness
* Production database connection
* Static files
* Media files
* SEO metadata

## GitHub Repository Configuration

To make this project easier to discover on GitHub, configure the repository metadata.

### Repository Description

Use a description similar to:

```text
Production ready Django DIY tutorials and affiliate blog platform built with Python, PostgreSQL, Bootstrap, Cloudinary and Render.
```

### Recommended GitHub Topics

Use relevant lowercase topics such as:

```text
django
python
django-project
django-blog
django-cms
django-development
python-web-development
django-rest
postgresql
bootstrap
seo
affiliate-marketing
content-management-system
tutorial-platform
web-application
docker
render
cloudinary
```

GitHub states that repository topics help people discover projects by subject, purpose, language, and other classifications. GitHub permits up to 20 topics per repository.

### Social Preview

Create a professional repository preview image containing:

```text
DIYHub

Django DIY Tutorials & Affiliate Platform

Python • Django • PostgreSQL • SEO • Docker
```

GitHub recommends a social preview image of at least 1280 by 640 pixels for the best display quality.

## Project Screenshots

Add screenshots here:

```text
docs/
├── homepage.png
├── tutorial-page.png
├── category-page.png
├── admin-dashboard.png
└── affiliate-products.png
```

Then display them in this README.

Screenshots make it much easier for potential clients, recruiters, and developers to understand the project before reading the source code.

## Why This Project Matters for Django Development

DIYHub demonstrates practical experience building a complete Django application rather than a simple tutorial project.

The application covers:

* Django application architecture
* Relational database modeling
* Authentication
* Content management
* CRUD operations
* User generated content
* Database relationships
* SEO implementation
* Media management
* Affiliate functionality
* Email capture
* Production configuration
* PostgreSQL
* Docker
* Cloudinary
* Gunicorn
* Render deployment

The architecture can be adapted for:

* Blog platforms
* Affiliate websites
* Magazine websites
* Tutorial platforms
* Learning management systems
* Content management systems
* Product recommendation websites
* Niche publishing websites
* Business websites
* Membership platforms

## Looking for a Django Developer?

Need a **custom Django web application, Python backend, content management system, API, affiliate platform, or production ready web application**?

I can help with:

* Django application development
* Python backend development
* Django REST API development
* Database architecture
* PostgreSQL integration
* React and Django integration
* SEO friendly Django websites
* Third party API integration
* Cloudinary media integration
* Docker deployment
* Render deployment
* Website performance optimization
* Existing Django application fixes
* Feature development and maintenance

**Available for freelance Django and Python development projects.**

Contact:

**Email:** engrisaac1234@gmail.com

**Portfolio:** www.zeecomedia.net


## License

Add your chosen license here.

For example:

```text
MIT License
```

If this repository is intended to be open source, include an actual `LICENSE` file rather than mentioning the license only in the README. GitHub recommends a license as part of a well documented repository.

## Author

**ISAAC YAKUBU**

Python Developer | Django Developer | Full Stack Developer

Building production ready web applications, APIs, SaaS platforms, and business solutions with Python, Django, React, PostgreSQL, and modern cloud infrastructure.
