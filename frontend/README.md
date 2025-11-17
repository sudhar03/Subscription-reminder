# Frontend - Google OAuth Interface

A modern, responsive frontend for Google OAuth authentication with JWT token management.

## 🎨 Features

- **Modern UI Design** - Clean, professional interface similar to major OAuth implementations
- **Google OAuth Integration** - Seamless Google sign-in experience
- **JWT Token Management** - Secure token storage and handling
- **Protected Dashboard** - User profile and account information
- **API Testing** - Built-in API endpoint testing
- **Responsive Design** - Works on desktop, tablet, and mobile devices

## 📁 File Structure

```
frontend/
├── index.html          # Login page
├── callback.html       # OAuth callback handler
├── dashboard.html      # Protected user dashboard
├── styles.css          # All styles
├── auth.js            # Login page logic
├── callback.js        # Callback handler logic
├── dashboard.js       # Dashboard logic
└── README.md          # This file
```

## 🚀 Setup Instructions

### 1. Configure API Base URL

The frontend is configured to connect to the backend at `http://localhost:8000`.

If your backend is running on a different URL, update the `API_BASE_URL` in:
- `auth.js` (line 2)
- `callback.js` (line 2)
- `dashboard.js` (line 2)

```javascript
const API_BASE_URL = 'http://your-backend-url:port';
```

### 2. Update Google OAuth Redirect URI

Make sure your backend `.env` file has the correct redirect URI:

```env
GOOGLE_REDIRECT_URI=http://localhost:8000/users/callback
```

And in Google Cloud Console, add this to authorized redirect URIs:
```
http://localhost:8000/users/callback
```

### 3. Serve the Frontend

You can serve the frontend using any static file server:

#### Option A: Python HTTP Server
```bash
cd frontend
python -m http.server 3000
```
Access at: http://localhost:3000

#### Option B: Node.js http-server
```bash
npm install -g http-server
cd frontend
http-server -p 3000
```
Access at: http://localhost:3000

#### Option C: Live Server (VS Code Extension)
1. Install "Live Server" extension in VS Code
2. Right-click on `index.html`
3. Select "Open with Live Server"

#### Option D: Serve with FastAPI (Add to backend)
```python
# In app/main.py
from fastapi.staticfiles import StaticFiles

app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")
```
Access at: http://localhost:8000

### 4. Enable CORS on Backend

If frontend and backend are on different ports, add CORS middleware:

```python
# In app/main.py
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

## 📖 Usage Guide

### Login Flow

1. **Open Login Page**
   - Visit `index.html` in your browser
   - Click "Continue with Google" button

2. **Google Authentication**
   - Redirected to Google login page
   - Sign in with your Google account
   - Approve permissions

3. **Callback Processing**
   - Automatically redirected to `callback.html`
   - Backend exchanges code for JWT token
   - User data saved to localStorage

4. **Dashboard Access**
   - Redirected to `dashboard.html`
   - View your profile information
   - Test protected API endpoints
   - Access your JWT token

### Dashboard Features

#### Profile Card
- User avatar and name
- Email address
- Account status
- Member since date
- User ID

#### Profile Information
- Full name
- Email
- Google ID
- Account status

#### Security Information
- Authentication method
- Token status
- Session expiration
- Last login time

#### API Testing
- Test protected endpoints
- View API responses
- Verify JWT token validity

#### Token Display
- View your JWT token
- Copy token to clipboard
- Security warning

### Logout

Click the "Logout" button in the navigation bar to:
- Clear all stored data
- Remove JWT token
- Redirect to login page

## 🔒 Security Features

### Token Storage
- JWT token stored in browser's localStorage
- Token automatically included in API requests
- Token verified with backend on page load

### Auto-Refresh
- User data refreshed every 5 minutes
- Token validity checked automatically
- Auto-redirect on token expiration

### Protected Routes
- Dashboard requires valid JWT token
- Auto-redirect to login if not authenticated
- Token verification on page load

## 🎨 Customization

### Colors

Edit `styles.css` CSS variables:

```css
:root {
    --primary-color: #4285f4;      /* Primary blue */
    --primary-dark: #3367d6;       /* Darker blue */
    --secondary-color: #34a853;    /* Green */
    --danger-color: #ea4335;       /* Red */
    --warning-color: #fbbc05;      /* Yellow */
}
```

### Logo

Replace the rocket icon in `index.html`:

```html
<div class="logo">
    <i class="fas fa-rocket"></i>  <!-- Change this -->
</div>
```

Or use an image:

```html
<div class="logo">
    <img src="your-logo.png" alt="Logo">
</div>
```

### Branding

Update the title and brand name in all HTML files:

```html
<title>Your App Name</title>

<div class="nav-brand">
    <i class="fas fa-rocket"></i>
    <span>Your App Name</span>
</div>
```

## 📱 Responsive Design

The frontend is fully responsive and works on:
- Desktop (1200px+)
- Tablet (768px - 1199px)
- Mobile (< 768px)

## 🔧 Troubleshooting

### Issue: CORS Error

**Error:** "Access to fetch at 'http://localhost:8000' from origin 'http://localhost:3000' has been blocked by CORS policy"

**Solution:** Add CORS middleware to backend (see Setup Instructions #4)

### Issue: Redirect URI Mismatch

**Error:** "redirect_uri_mismatch" from Google

**Solution:** 
1. Check Google Cloud Console authorized redirect URIs
2. Ensure backend GOOGLE_REDIRECT_URI matches exactly
3. Must include protocol (http/https) and port

### Issue: Token Invalid

**Error:** "Could not validate credentials"

**Solution:**
1. Check if SECRET_KEY matches backend
2. Verify token hasn't expired
3. Try logging out and logging in again

### Issue: White Screen on Dashboard

**Problem:** Dashboard shows white screen

**Solution:**
1. Check browser console for errors
2. Verify token exists in localStorage
3. Check if backend is running
4. Verify API_BASE_URL is correct

## 📊 Browser Support

- Chrome (recommended) - ✅
- Firefox - ✅
- Safari - ✅
- Edge - ✅
- Opera - ✅

## 🚀 Production Deployment

### 1. Update API Base URL

Change to your production backend URL:

```javascript
const API_BASE_URL = 'https://api.yourdomain.com';
```

### 2. Use HTTPS

Ensure both frontend and backend use HTTPS in production.

### 3. Update Google OAuth

Update redirect URI in:
- Backend `.env` file
- Google Cloud Console

```env
GOOGLE_REDIRECT_URI=https://yourdomain.com/users/callback
```

### 4. Optimize Assets

- Minify CSS and JavaScript
- Compress images
- Enable CDN for Font Awesome

### 5. Deploy Frontend

Deploy to:
- **Vercel** (recommended for static sites)
- **Netlify**
- **GitHub Pages**
- **AWS S3 + CloudFront**
- **Firebase Hosting**

### 6. Environment-Based Configuration

Create a config file:

```javascript
// config.js
const config = {
    development: {
        API_BASE_URL: 'http://localhost:8000'
    },
    production: {
        API_BASE_URL: 'https://api.yourdomain.com'
    }
};

const API_BASE_URL = config[window.location.hostname === 'localhost' ? 'development' : 'production'].API_BASE_URL;
```

## 📝 Additional Features to Add

### Optional Enhancements:

1. **Remember Me** - Longer token expiration
2. **Dark Mode** - Theme toggle
3. **Multi-language** - i18n support
4. **Profile Editing** - Update user information
5. **Activity Log** - View login history
6. **2FA** - Two-factor authentication
7. **Password Recovery** - For non-OAuth users
8. **Email Verification** - Verify email addresses
9. **Notifications** - Real-time notifications
10. **Settings Page** - User preferences

## 🤝 Integration Examples

### React Integration

```jsx
// Use the same logic in React components
import { useEffect, useState } from 'react';

function Login() {
    const handleGoogleLogin = async () => {
        const response = await fetch('http://localhost:8000/users/login/google');
        const data = await response.json();
        window.location.href = data.url;
    };

    return (
        <button onClick={handleGoogleLogin}>
            Continue with Google
        </button>
    );
}
```

### Vue Integration

```vue
<template>
    <button @click="handleGoogleLogin">
        Continue with Google
    </button>
</template>

<script>
export default {
    methods: {
        async handleGoogleLogin() {
            const response = await fetch('http://localhost:8000/users/login/google');
            const data = await response.json();
            window.location.href = data.url;
        }
    }
}
</script>
```

## 📚 Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Google OAuth 2.0](https://developers.google.com/identity/protocols/oauth2)
- [JWT.io](https://jwt.io/)
- [Font Awesome Icons](https://fontawesome.com/icons)

## 📄 License

MIT License - Feel free to use this in your own projects!

---

**Need Help?** Check the main project documentation or open an issue on GitHub.

