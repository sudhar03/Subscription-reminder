# FastAPI Google OAuth Authentication & Subscription Manager

A production-ready FastAPI application with Google OAuth 2.0 authentication, JWT authorization, and subscription reminder management.

## ✨ Features

- 🔐 **Google OAuth 2.0** authentication
- 🎫 **JWT token-based** authorization
- 👤 **Automatic user** creation/update on login
- 🛡️ **Protected API** endpoints
- 🗄️ **PostgreSQL database** with Tortoise ORM
- 📅 **Subscription Management** - Create, Read, Update, Delete subscription reminders
- 🔔 **Smart Reminders** - Calculate reminder dates automatically
- 💅 **Beautiful Frontend** - Modern, responsive dashboard UI
- ✨ **Clean architecture** with separated concerns
- 📝 **Comprehensive API** documentation (Swagger UI)

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd fastAPIproject
```

### 2. Set Up Environment Variables

Copy `.env.example` to `.env` and update with your values:

```bash
cp .env.example .env
```

Edit `.env`:
```env
# Database Configuration
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
DB_NAME=fastapi_auth

# JWT Configuration
SECRET_KEY=your-super-secret-jwt-key-change-in-production
ACCESS_TOKEN_EXPIRE_MINUTES=43200

# Google OAuth Configuration
GOOGLE_CLIENT_ID=your-client-id.apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=your-client-secret
GOOGLE_REDIRECT_URI=http://localhost:8000/users/callback
```

### 3. Install Dependencies

```bash
# Using uv (recommended)
uv pip install -e .

# Or using pip
pip install -r requirements.txt
```

### 4. Set Up Google OAuth

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project
3. Enable Google+ API
4. Create OAuth 2.0 credentials (Web application)
5. Add authorized redirect URIs:
   - `http://localhost:8000/users/callback`
   - `http://localhost:5500/frontend/callback.html` (for frontend)
6. Copy Client ID and Client Secret to `.env`

### 5. Set Up Database

```bash
# Create PostgreSQL database
createdb fastapi_auth

# Run migrations
python scripts/init_db.py
```

Or connect to PostgreSQL and run:
```sql
CREATE DATABASE fastapi_auth;
```

### 6. Run the Application

```bash
uvicorn app.main:app --reload
```

The API will be available at:
- **API**: http://localhost:8000
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **Frontend**: http://localhost:5500/frontend/index.html (using Live Server)

## 📚 API Endpoints

### Authentication Endpoints

- `GET /users/login/google` - Get Google OAuth login URL
- `GET /users/callback` - Google OAuth callback (handles authentication and returns JWT)
- `POST /users/auth/google` - Alternative JSON-based Google auth endpoint
- `GET /users/me` - Get current authenticated user information

### Subscription Endpoints (Protected - Require JWT Token)

- `POST /subscriptions/` - Create a new subscription reminder
- `GET /subscriptions/` - List all subscriptions (with pagination and filters)
- `GET /subscriptions/{id}` - Get a specific subscription by ID
- `PUT /subscriptions/{id}` - Update a subscription
- `PATCH /subscriptions/{id}/toggle-active` - Toggle subscription active status
- `DELETE /subscriptions/{id}` - Delete a subscription

## 🎯 Usage Examples

### 1. Authenticate with Google

**Request:**
```bash
curl -X GET "http://localhost:8000/users/login/google"
```

**Response:**
```json
{
  "url": "https://accounts.google.com/o/oauth2/auth?...",
  "message": "Redirect user to this URL for Google authentication"
}
```

Redirect the user to the provided URL. After authentication, Google will redirect back to your callback endpoint.

### 2. Access Protected Endpoints

**Get Current User:**
```bash
curl -X GET "http://localhost:8000/users/me" \
  -H "Authorization: Bearer <your_jwt_token>"
```

**Response:**
```json
{
  "id": 1,
  "email": "user@example.com",
  "name": "John Doe",
  "picture": "https://lh3.googleusercontent.com/...",
  "google_id": "123456789",
  "is_active": true,
  "created_at": "2025-11-15T10:00:00",
  "updated_at": "2025-11-15T10:00:00"
}
```

### 3. Create a Subscription

**Request:**
```bash
curl -X POST "http://localhost:8000/subscriptions/" \
  -H "Authorization: Bearer <your_jwt_token>" \
  -H "Content-Type: application/json" \
  -d '{
    "type": "NETFLIX",
    "subscription_name": "Netflix Premium",
    "subscription_amount": 649.0,
    "subscription_start_date": "2025-01-01",
    "subscription_end_date": "2025-12-31",
    "subscription_reminder_before_days": 7,
    "is_whatsapp_reminder": true,
    "is_email_reminder": true
  }'
```

**Response:**
```json
{
  "id": 1,
  "type": "NETFLIX",
  "user_id": 1,
  "subscription_name": "Netflix Premium",
  "subscription_amount": 649.0,
  "subscription_start_date": "2025-01-01",
  "subscription_end_date": "2025-12-31",
  "subscription_reminder_before_days": 7,
  "created_at": "2025-11-17T12:00:00",
  "is_active": true,
  "is_whatsapp_reminder": true,
  "is_email_reminder": true
}
```

### 4. List All Subscriptions

**Request:**
```bash
curl -X GET "http://localhost:8000/subscriptions/?skip=0&limit=10&is_active=true" \
  -H "Authorization: Bearer <your_jwt_token>"
```

### 5. Update a Subscription

**Request:**
```bash
curl -X PUT "http://localhost:8000/subscriptions/1" \
  -H "Authorization: Bearer <your_jwt_token>" \
  -H "Content-Type: application/json" \
  -d '{
    "subscription_amount": 799.0,
    "subscription_end_date": "2026-01-01"
  }'
```

### 6. Delete a Subscription

**Request:**
```bash
curl -X DELETE "http://localhost:8000/subscriptions/1" \
  -H "Authorization: Bearer <your_jwt_token>"
```

## 📁 Project Structure

```
fastAPIproject/
├── app/
│   ├── core/
│   │   ├── auth.py           # JWT authentication utilities
│   │   ├── config.py         # Configuration management
│   │   └── database.py       # Database connection (Tortoise ORM)
│   ├── models/
│   │   ├── models.py         # Tortoise ORM models
│   │   └── schemas.py        # Pydantic schemas for validation
│   ├── route/
│   │   └── router.py         # API routes (auth + subscriptions)
│   └── main.py              # FastAPI application entry point
├── frontend/
│   ├── index.html           # Login page
│   ├── callback.html        # OAuth callback handler page
│   ├── dashboard.html       # Main dashboard with subscriptions
│   ├── auth.js              # Login logic
│   ├── callback.js          # OAuth callback handler
│   ├── dashboard.js         # Dashboard and subscription CRUD logic
│   ├── styles.css           # Complete styling
│   └── SUBSCRIPTION_GUIDE.md # Frontend usage guide
├── migrations/              # Database migrations (Aerich)
│   └── models/
├── scripts/
│   └── init_db.py          # Database initialization script
├── .env                    # Environment variables (not in git)
├── .env.example            # Example environment file
├── .gitignore
├── pyproject.toml          # Project dependencies
├── uv.lock                 # Dependency lock file
├── README.md               # This file
└── WORKING_SETUP.md        # Working setup notes
```

## 🎨 Frontend Features

The included frontend provides a complete subscription management dashboard:

- ✅ **Google OAuth Login** - Beautiful login page with Google sign-in
- ✅ **User Dashboard** - Profile information and account details
- ✅ **Subscription Management**:
  - Create new subscriptions with detailed form
  - View all subscriptions in beautiful cards
  - Edit existing subscriptions
  - Delete subscriptions
  - Color-coded icons for each service (Netflix, Spotify, etc.)
- ✅ **Smart Reminders** - Shows calculated reminder date
  - Example: End date 31-12-2025, Remind 7 days before = **24-12-2025**
- ✅ **Responsive Design** - Works on desktop, tablet, and mobile
- ✅ **Modern UI** - Clean, professional interface with smooth animations

### Frontend Usage

1. Start your backend: `uvicorn app.main:app --reload`
2. Open frontend with Live Server: `http://localhost:5500/frontend/index.html`
3. Click "Continue with Google" to authenticate
4. Manage your subscriptions from the dashboard

See [frontend/SUBSCRIPTION_GUIDE.md](frontend/SUBSCRIPTION_GUIDE.md) for detailed frontend documentation.

## 🗄️ Database Models

### User Model
```python
- id: Integer (Primary Key)
- name: String
- email: String (Unique)
- google_id: String (Unique)
- picture: String
- password: String (Nullable)
- is_active: Boolean
- created_at: DateTime
- updated_at: DateTime
```

### Subscription Reminder Model
```python
- id: Integer (Primary Key)
- type: Enum (NETFLIX, AMAZON_PRIME, SPOTIFY, etc.)
- user_id: Foreign Key to User
- subscription_name: String
- subscription_amount: Float
- subscription_start_date: Date
- subscription_end_date: Date
- subscription_reminder_before_days: Integer
- created_at: DateTime
- is_active: Boolean
- is_whatsapp_reminder: Boolean
- is_email_reminder: Boolean
```

## 🔧 Development

### Database Migrations (Aerich with Tortoise ORM)

```bash
# Initialize Aerich (first time only)
aerich init -t app.core.database.TORTOISE_ORM

# Create migration
aerich migrate --name "your_migration_name"

# Apply migrations
aerich upgrade

# Rollback migration
aerich downgrade
```

### Code Formatting

```bash
# Format code with black
black app/

# Sort imports
isort app/

# Type checking
mypy app/
```

### Running Tests

```bash
# Run tests with pytest
pytest

# With coverage
pytest --cov=app tests/
```

## 🔒 Security Notes

⚠️ **Important Security Considerations:**

1. **Never commit `.env` file** - Contains sensitive credentials
2. **Change SECRET_KEY** - Use a strong, random key in production
3. **Use HTTPS in production** - Never send tokens over HTTP
4. **Rotate secrets regularly** - Update JWT secret and Google credentials periodically
5. **Implement rate limiting** - Prevent brute force attacks
6. **Add logging** - Monitor authentication attempts
7. **Validate user input** - All input is validated with Pydantic
8. **User isolation** - Users can only access their own subscriptions

## 🌐 Frontend Integration

The API is designed to work with any frontend framework. A complete vanilla JavaScript implementation is included in the `frontend/` directory.

**Basic Flow:**
1. User clicks "Sign in with Google"
2. Frontend redirects to Google OAuth URL (from `/users/login/google`)
3. User authenticates with Google
4. Google redirects to `/users/callback` with code
5. Backend exchanges code for user info and returns JWT
6. Frontend stores JWT token in localStorage
7. Frontend includes token in `Authorization: Bearer <token>` header for all protected requests

**Subscription Flow:**
1. User views subscriptions on dashboard
2. User creates/edits subscription via modal form
3. System calculates reminder date automatically
4. Toast notification shows: "We will remind you on DD-MM-YYYY"
5. Subscriptions are displayed in beautiful cards with icons

## 🛠️ Tech Stack

**Backend:**
- [FastAPI](https://fastapi.tiangolo.com/) - Modern Python web framework
- [Tortoise ORM](https://tortoise.github.io/) - Async Python ORM
- [PostgreSQL](https://www.postgresql.org/) - Database
- [python-jose](https://python-jose.readthedocs.io/) - JWT implementation
- [Pydantic](https://docs.pydantic.dev/) - Data validation
- [passlib](https://passlib.readthedocs.io/) - Password hashing
- [python-dotenv](https://github.com/theskumar/python-dotenv) - Environment management

**Frontend:**
- Vanilla JavaScript (ES6+)
- HTML5 & CSS3
- Font Awesome Icons
- Responsive Design

## 📖 Documentation

For detailed documentation about the implementation, architecture, and usage examples, see:

- 📘 **[WORKING_SETUP.md](./WORKING_SETUP.md)** - Working setup and configuration
- 📗 **[frontend/SUBSCRIPTION_GUIDE.md](./frontend/SUBSCRIPTION_GUIDE.md)** - Frontend usage guide

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

MIT License - feel free to use this project for your own purposes.

## 💬 Support

For questions, issues, or feature requests, please open an issue on GitHub.

## 🙏 Credits

Built with:
- [FastAPI](https://fastapi.tiangolo.com/) - Modern Python web framework
- [Tortoise ORM](https://tortoise.github.io/) - Async Python ORM
- [python-jose](https://python-jose.readthedocs.io/) - JWT implementation
- [Pydantic](https://docs.pydantic.dev/) - Data validation
- [PostgreSQL](https://www.postgresql.org/) - Relational database

---

**Happy coding! 🚀**

Made with ❤️ using FastAPI and Tortoise ORM
