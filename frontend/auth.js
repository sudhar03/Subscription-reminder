// Configuration
const API_BASE_URL = 'http://localhost:8000';

// Get elements
const googleLoginBtn = document.getElementById('googleLoginBtn');
const loadingModal = document.getElementById('loadingModal');

// Check if user is already logged in
window.addEventListener('DOMContentLoaded', () => {
    const token = localStorage.getItem('access_token');
    if (token) {
        // User already logged in, redirect to dashboard
        window.location.href = 'dashboard.html';
    }
});

// Google Login Handler - Get OAuth URL from backend
googleLoginBtn.addEventListener('click', async () => {
    try {
        // Show loading modal
        loadingModal.classList.add('show');
        
        console.log('Getting Google OAuth URL from backend...');
        
        // Get Google OAuth URL from backend
        const response = await fetch(`${API_BASE_URL}/users/login/google`);
        
        if (!response.ok) {
            throw new Error(`Backend returned status ${response.status}`);
        }
        
        const data = await response.json();
        console.log('Received OAuth URL from backend');
        
        if (data.url) {
            // Redirect to Google OAuth
            setTimeout(() => {
                window.location.href = data.url;
            }, 500);
        } else {
            throw new Error('No OAuth URL in response');
        }
    } catch (error) {
        console.error('Login error:', error);
        loadingModal.classList.remove('show');
        alert('Failed to initiate Google login. Please try again.\n\nError: ' + error.message);
    }
});

// Add some visual feedback
googleLoginBtn.addEventListener('mouseenter', function() {
    this.style.transform = 'translateY(-2px)';
});

googleLoginBtn.addEventListener('mouseleave', function() {
    this.style.transform = 'translateY(0)';
});

