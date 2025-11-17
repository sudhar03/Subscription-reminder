// Configuration
const API_BASE_URL = 'http://localhost:8000';

/**
 * Callback Handler for Google OAuth
 * This script runs after Google redirects back to our application
 * It processes the token data and stores it in localStorage
 */

// Wait for DOM to be fully loaded
window.addEventListener('DOMContentLoaded', function() {
    console.log('=== Callback Page Loaded ===');
    console.log('Current URL:', window.location.href);
    
    // Parse URL parameters
    const urlParams = new URLSearchParams(window.location.search);
    const tokenDataParam = urlParams.get('token_data');
    const errorParam = urlParams.get('error');
    
    console.log('Token data param exists:', !!tokenDataParam);
    console.log('Error param:', errorParam);
    
    // Handle errors first
    if (errorParam) {
        console.error('Authentication error:', errorParam);
        showError(getErrorMessage(errorParam));
        return;
    }
    
    // Handle successful authentication
    if (tokenDataParam) {
        handleTokenData(tokenDataParam);
    } else {
        console.error('No token data or error in URL parameters');
        console.log('All URL params:', Array.from(urlParams.entries()));
        showError('No authentication data received. Please try again.');
    }
});

/**
 * Handle token data processing
 */
async function handleTokenData(tokenDataParam) {
    try {
        // Update progress UI
        updateProgress(2);
        
        console.log('Parsing token data...');
        console.log('Raw token data (first 100 chars):', tokenDataParam.substring(0, 100));
        
        // Decode and parse token data
        const tokenData = JSON.parse(decodeURIComponent(tokenDataParam));
        
        console.log('Token data parsed successfully:', {
            hasAccessToken: !!tokenData.access_token,
            tokenType: tokenData.token_type,
            hasUser: !!tokenData.user
        });
        
        if (!tokenData.access_token || !tokenData.user) {
            throw new Error('Incomplete token data received');
        }
        
        // Update progress UI
        updateProgress(3);
        
        // Small delay for visual feedback
        await new Promise(resolve => setTimeout(resolve, 500));
        
        // Store authentication data in localStorage
        console.log('Storing authentication data...');
        localStorage.setItem('access_token', tokenData.access_token);
        localStorage.setItem('token_type', tokenData.token_type);
        localStorage.setItem('user', JSON.stringify(tokenData.user));
        
        console.log('Authentication data stored successfully');
        console.log('User:', tokenData.user.email);
        
        // Update status message
        document.getElementById('statusMessage').textContent = 'Authentication successful! Redirecting to dashboard...';
        
        // Redirect to dashboard after a short delay
        setTimeout(() => {
            console.log('Redirecting to dashboard...');
            window.location.href = 'dashboard.html';
        }, 1000);
        
    } catch (error) {
        console.error('Error processing authentication:', error);
        console.error('Error stack:', error.stack);
        showError('Failed to process authentication data. Please try again.');
    }
}

/**
 * Update progress steps UI
 * @param {number} step - The current step (1, 2, or 3)
 */
function updateProgress(step) {
    if (step >= 2) {
        const step2 = document.getElementById('step2');
        step2.classList.add('active');
        step2.querySelector('i').className = 'fas fa-check-circle';
    }
    if (step >= 3) {
        const step3 = document.getElementById('step3');
        step3.classList.add('active');
        step3.querySelector('i').className = 'fas fa-check-circle';
    }
}

/**
 * Show error modal with message
 * @param {string} message - Error message to display
 */
function showError(message) {
    document.getElementById('errorMessage').textContent = message;
    document.getElementById('errorModal').style.display = 'flex';
    
    // Hide the loader and progress steps
    document.querySelector('.loader-large').style.display = 'none';
    document.querySelector('.progress-steps').style.display = 'none';
}

/**
 * Get user-friendly error message
 * @param {string} errorCode - Error code from backend
 * @returns {string} User-friendly error message
 */
function getErrorMessage(errorCode) {
    const errorMessages = {
        'no_code': 'No authorization code received from Google.',
        'no_access_token': 'Failed to get access token from Google.',
        'incomplete_user_info': 'Could not retrieve your profile information from Google.',
        'google_api_error': 'Error communicating with Google servers. Please try again.',
        'authentication_failed': 'Authentication failed. Please try again.'
    };
    
    return errorMessages[errorCode] || 'An unknown error occurred. Please try again.';
}

/**
 * Alternative method using POST to backend
 * This can be used if you want to send the code to backend via POST instead of GET
 */
async function authenticateWithCode(code) {
    try {
        const response = await fetch(`${API_BASE_URL}/users/auth/google`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ code })
        });
        
        const data = await response.json();
        
        if (data.error) {
            throw new Error(data.error);
        }
        
        // Store authentication data
        localStorage.setItem('access_token', data.access_token);
        localStorage.setItem('token_type', data.token_type);
        localStorage.setItem('user', JSON.stringify(data.user));
        
        // Redirect to dashboard
        window.location.href = 'dashboard.html';
        
    } catch (error) {
        console.error('Authentication error:', error);
        showError('Authentication failed: ' + error.message);
    }
}

