# MySite Application

This is a full-featured web application with the following components:

## Features
- User authentication and authorization
- Blog system with posts and comments
- E-commerce functionality
- Private messaging system
- Referral program
- Admin panel
- Responsive web interface

## Technologies
- FastAPI for backend
- SQLAlchemy for database ORM
- SQLite for database (production ready)
- Jinja2 for templating
- Bootstrap for frontend

## API Endpoints
- `/api/v1/auth` - Authentication endpoints
- `/api/v1/users` - User management
- `/api/v1/messages` - Private messaging
- `/api/v1/blog` - Blog system
- `/api/v1/shop` - E-commerce
- `/api/v1/admin` - Admin panel

## Getting Started
1. Install dependencies: `pip install -r requirements.txt`
2. Run database migrations: `alembic upgrade head`
3. Start the server: `python src/myapp/main.py`