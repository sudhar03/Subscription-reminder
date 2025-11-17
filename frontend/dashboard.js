// Configuration
const API_BASE_URL = 'http://localhost:8000';  // Backend API URL

// Global variables
let currentEditingSubscriptionId = null;

// Check authentication
window.addEventListener('DOMContentLoaded', () => {
    const token = localStorage.getItem('access_token');
    if (!token) {
        // Not logged in, redirect to login
        window.location.href = 'index.html';
        return;
    }
    
    // Load user data and subscriptions
    loadUserData();
    displayToken();
    loadSubscriptions();
});

// Load and display user data
async function loadUserData() {
    const user = JSON.parse(localStorage.getItem('user'));
    
    if (user) {
        // Display user information
        document.getElementById('userName').textContent = user.name || 'User';
        document.getElementById('userEmail').textContent = user.email;
        document.getElementById('userAvatar').src = user.picture || 'https://via.placeholder.com/90';
        document.getElementById('userId').textContent = `#${user.id}`;
        document.getElementById('profileName').textContent = user.name || 'N/A';
        document.getElementById('profileEmail').textContent = user.email;
        document.getElementById('googleId').textContent = user.google_id || 'N/A';
        
        // Format dates
        if (user.created_at) {
            const date = new Date(user.created_at);
            document.getElementById('memberSince').textContent = date.toLocaleDateString('en-US', { 
                year: 'numeric', 
                month: 'short', 
                day: 'numeric' 
            });
        }
        
        // Set account status
        if (user.is_active) {
            document.getElementById('accountStatus').textContent = 'Active';
            document.getElementById('accountStatus').className = 'info-value badge-success';
        } else {
            document.getElementById('accountStatus').textContent = 'Inactive';
            document.getElementById('accountStatus').className = 'info-value badge-danger';
        }
    }
    
    // Verify token with backend
    await verifyTokenWithBackend();
}

// Verify token with backend
async function verifyTokenWithBackend() {
    const token = localStorage.getItem('access_token');
    
    try {
        const response = await fetch(`${API_BASE_URL}/users/me`, {
            headers: {
                'Authorization': `Bearer ${token}`
            }
        });
        
        if (response.ok) {
            const userData = await response.json();
            // Update local storage with fresh data
            localStorage.setItem('user', JSON.stringify(userData));
            document.getElementById('tokenStatus').textContent = 'Valid';
            document.getElementById('tokenStatus').className = 'info-value badge-success';
        } else if (response.status === 401) {
            // Token expired or invalid
            document.getElementById('tokenStatus').textContent = 'Invalid';
            document.getElementById('tokenStatus').className = 'info-value badge-danger';
            showToast('Your session has expired. Please login again.', 'error');
            setTimeout(() => {
                logout();
            }, 2000);
        }
    } catch (error) {
        console.error('Token verification error:', error);
        document.getElementById('tokenStatus').textContent = 'Error';
        document.getElementById('tokenStatus').className = 'info-value badge-danger';
    }
}

// Display JWT token
function displayToken() {
    const token = localStorage.getItem('access_token');
    if (token) {
        // Show first 50 characters and last 20 for security
        const displayToken = token.length > 70 
            ? `${token.substring(0, 50)}...${token.substring(token.length - 20)}`
            : token;
        document.getElementById('jwtToken').textContent = displayToken;
    }
}

// ============================================
// SUBSCRIPTION CRUD OPERATIONS
// ============================================

// Load all subscriptions
async function loadSubscriptions() {
    const token = localStorage.getItem('access_token');
    const subscriptionsList = document.getElementById('subscriptionsList');
    
    try {
        const response = await fetch(`${API_BASE_URL}/subscriptions/`, {
            headers: {
                'Authorization': `Bearer ${token}`
            }
        });
        
        if (!response.ok) {
            throw new Error('Failed to load subscriptions');
        }
        
        const subscriptions = await response.json();
        displaySubscriptions(subscriptions);
        
    } catch (error) {
        console.error('Error loading subscriptions:', error);
        subscriptionsList.innerHTML = `
            <div class="empty-state">
                <i class="fas fa-exclamation-circle"></i>
                <h3>Failed to load subscriptions</h3>
                <p>${error.message}</p>
            </div>
        `;
    }
}

// Display subscriptions
function displaySubscriptions(subscriptions) {
    const subscriptionsList = document.getElementById('subscriptionsList');
    
    if (subscriptions.length === 0) {
        subscriptionsList.innerHTML = `
            <div class="empty-state">
                <i class="fas fa-calendar-times"></i>
                <h3>No Subscriptions Yet</h3>
                <p>Start by adding your first subscription reminder</p>
                <button class="btn-primary" onclick="openAddSubscriptionModal()">
                    <i class="fas fa-plus"></i>
                    Add Subscription
                </button>
            </div>
        `;
        return;
    }
    
    subscriptionsList.innerHTML = subscriptions.map(sub => createSubscriptionCard(sub)).join('');
}

// Create subscription card HTML
function createSubscriptionCard(subscription) {
    const iconClass = getSubscriptionIconClass(subscription.type);
    const icon = getSubscriptionIcon(subscription.type);
    
    return `
        <div class="subscription-card">
            <div class="subscription-header">
                <div class="subscription-title">
                    <div class="subscription-icon ${iconClass}">
                        <i class="${icon}"></i>
                    </div>
                    <div class="subscription-info">
                        <h4>${subscription.subscription_name}</h4>
                        <span class="subscription-type">${formatSubscriptionType(subscription.type)}</span>
                    </div>
                </div>
                <div class="subscription-actions">
                    <button class="btn-icon btn-edit" onclick="editSubscription(${subscription.id})" title="Edit">
                        <i class="fas fa-edit"></i>
                    </button>
                    <button class="btn-icon btn-delete" onclick="deleteSubscription(${subscription.id})" title="Delete">
                        <i class="fas fa-trash"></i>
                    </button>
                </div>
            </div>
            
            <div class="subscription-details">
                <div class="detail-item">
                    <span class="detail-label">Amount</span>
                    <span class="detail-value">₹${subscription.subscription_amount.toFixed(2)}</span>
                </div>
                <div class="detail-item">
                    <span class="detail-label">Start Date</span>
                    <span class="detail-value">${formatDate(subscription.subscription_start_date)}</span>
                </div>
                <div class="detail-item">
                    <span class="detail-label">End Date</span>
                    <span class="detail-value">${formatDate(subscription.subscription_end_date)}</span>
                </div>
                <div class="detail-item">
                    <span class="detail-label">Reminder</span>
                    <span class="detail-value">${subscription.subscription_reminder_before_days} days before</span>
                </div>
            </div>
            
            <div class="subscription-footer">
                <div class="reminder-info">
                    ${subscription.is_whatsapp_reminder ? '<span class="reminder-badge active"><i class="fab fa-whatsapp"></i> WhatsApp</span>' : '<span class="reminder-badge inactive"><i class="fab fa-whatsapp"></i> WhatsApp</span>'}
                    ${subscription.is_email_reminder ? '<span class="reminder-badge active"><i class="fas fa-envelope"></i> Email</span>' : '<span class="reminder-badge inactive"><i class="fas fa-envelope"></i> Email</span>'}
                </div>
                <span class="status-badge ${subscription.is_active ? 'active' : 'inactive'}">
                    ${subscription.is_active ? 'Active' : 'Inactive'}
                </span>
            </div>
        </div>
    `;
}

// Get subscription icon class
function getSubscriptionIconClass(type) {
    const iconMap = {
        'NETFLIX': 'netflix',
        'AMAZON_PRIME': 'amazon',
        'APPLE_TV_PLUS': 'apple',
        'JIO_HOTSTAR': 'jio',
        'ZEE5': 'zee5',
        'SPOTIFY': 'spotify',
        'YOUTUBE_MUSIC': 'youtube',
        'YOUTUBE_PREMIUM': 'youtube'
    };
    return iconMap[type] || 'netflix';
}

// Get subscription icon
function getSubscriptionIcon(type) {
    const iconMap = {
        'NETFLIX': 'fas fa-film',
        'AMAZON_PRIME': 'fas fa-video',
        'APPLE_TV_PLUS': 'fab fa-apple',
        'JIO_HOTSTAR': 'fas fa-star',
        'ZEE5': 'fas fa-play-circle',
        'SPOTIFY': 'fab fa-spotify',
        'YOUTUBE_MUSIC': 'fab fa-youtube',
        'YOUTUBE_PREMIUM': 'fab fa-youtube'
    };
    return iconMap[type] || 'fas fa-bell';
}

// Format subscription type
function formatSubscriptionType(type) {
    return type.replace(/_/g, ' ');
}

// Format date
function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString('en-IN', { 
        day: '2-digit', 
        month: 'short', 
        year: 'numeric' 
    });
}

// Calculate reminder date
function calculateReminderDate(endDate, daysBefore) {
    const end = new Date(endDate);
    const reminder = new Date(end);
    reminder.setDate(reminder.getDate() - daysBefore);
    return reminder;
}

// Open add subscription modal
function openAddSubscriptionModal() {
    currentEditingSubscriptionId = null;
    document.getElementById('modalTitle').innerHTML = '<i class="fas fa-plus-circle"></i> Add Subscription';
    document.getElementById('subscriptionForm').reset();
    document.getElementById('subscriptionModal').classList.add('show');
}

// Open edit subscription modal
async function editSubscription(subscriptionId) {
    currentEditingSubscriptionId = subscriptionId;
    const token = localStorage.getItem('access_token');
    
    try {
        const response = await fetch(`${API_BASE_URL}/subscriptions/${subscriptionId}`, {
            headers: {
                'Authorization': `Bearer ${token}`
            }
        });
        
        if (!response.ok) {
            throw new Error('Failed to load subscription');
        }
        
        const subscription = await response.json();
        
        // Populate form
        document.getElementById('subscriptionType').value = subscription.type;
        document.getElementById('subscriptionName').value = subscription.subscription_name;
        document.getElementById('subscriptionAmount').value = subscription.subscription_amount;
        document.getElementById('subscriptionStartDate').value = subscription.subscription_start_date;
        document.getElementById('subscriptionEndDate').value = subscription.subscription_end_date;
        document.getElementById('reminderBeforeDays').value = subscription.subscription_reminder_before_days;
        document.getElementById('whatsappReminder').checked = subscription.is_whatsapp_reminder;
        document.getElementById('emailReminder').checked = subscription.is_email_reminder;
        
        // Update modal title
        document.getElementById('modalTitle').innerHTML = '<i class="fas fa-edit"></i> Edit Subscription';
        document.getElementById('subscriptionModal').classList.add('show');
        
    } catch (error) {
        console.error('Error loading subscription:', error);
        showToast('Failed to load subscription details', 'error');
    }
}

// Close subscription modal
function closeSubscriptionModal() {
    document.getElementById('subscriptionModal').classList.remove('show');
    document.getElementById('subscriptionForm').reset();
    currentEditingSubscriptionId = null;
}

// Handle subscription form submission
document.getElementById('subscriptionForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const token = localStorage.getItem('access_token');
    const submitBtn = document.getElementById('submitSubscriptionBtn');
    
    // Disable button and show loading
    submitBtn.disabled = true;
    submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Saving...';
    
    // Collect form data
    const formData = {
        type: document.getElementById('subscriptionType').value,
        subscription_name: document.getElementById('subscriptionName').value,
        subscription_amount: parseFloat(document.getElementById('subscriptionAmount').value),
        subscription_start_date: document.getElementById('subscriptionStartDate').value,
        subscription_end_date: document.getElementById('subscriptionEndDate').value,
        subscription_reminder_before_days: parseInt(document.getElementById('reminderBeforeDays').value),
        is_whatsapp_reminder: document.getElementById('whatsappReminder').checked,
        is_email_reminder: document.getElementById('emailReminder').checked,
        is_active: true
    };
    
    try {
        let response;
        
        if (currentEditingSubscriptionId) {
            // Update existing subscription
            response = await fetch(`${API_BASE_URL}/subscriptions/${currentEditingSubscriptionId}`, {
                method: 'PUT',
                headers: {
                    'Authorization': `Bearer ${token}`,
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(formData)
            });
        } else {
            // Create new subscription
            response = await fetch(`${API_BASE_URL}/subscriptions/`, {
                method: 'POST',
                headers: {
                    'Authorization': `Bearer ${token}`,
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(formData)
            });
        }
        
        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.detail || 'Failed to save subscription');
        }
        
        const savedSubscription = await response.json();
        
        // Close modal
        closeSubscriptionModal();
        
        // Reload subscriptions
        await loadSubscriptions();
        
        // Show success toast with reminder date
        if (!currentEditingSubscriptionId) {
            const reminderDate = calculateReminderDate(
                formData.subscription_end_date, 
                formData.subscription_reminder_before_days
            );
            const reminderDateStr = reminderDate.toLocaleDateString('en-IN', {
                day: '2-digit',
                month: '2-digit',
                year: 'numeric'
            });
            showToast(`Subscription created! We will remind you on ${reminderDateStr}`, 'success', 5000);
        } else {
            showToast('Subscription updated successfully!', 'success');
        }
        
    } catch (error) {
        console.error('Error saving subscription:', error);
        showToast(error.message, 'error');
    } finally {
        // Re-enable button
        submitBtn.disabled = false;
        submitBtn.innerHTML = '<i class="fas fa-save"></i> Save Subscription';
    }
});

// Delete subscription
async function deleteSubscription(subscriptionId) {
    if (!confirm('Are you sure you want to delete this subscription?')) {
        return;
    }
    
    const token = localStorage.getItem('access_token');
    
    try {
        const response = await fetch(`${API_BASE_URL}/subscriptions/${subscriptionId}`, {
            method: 'DELETE',
            headers: {
                'Authorization': `Bearer ${token}`
            }
        });
        
        if (!response.ok) {
            throw new Error('Failed to delete subscription');
        }
        
        // Reload subscriptions
        await loadSubscriptions();
        showToast('Subscription deleted successfully!', 'success');
        
    } catch (error) {
        console.error('Error deleting subscription:', error);
        showToast('Failed to delete subscription', 'error');
    }
}

// Add subscription button handler
document.getElementById('addSubscriptionBtn').addEventListener('click', openAddSubscriptionModal);

// Close modal when clicking outside
document.getElementById('subscriptionModal').addEventListener('click', (e) => {
    if (e.target.id === 'subscriptionModal') {
        closeSubscriptionModal();
    }
});

// Copy token to clipboard
document.getElementById('copyTokenBtn').addEventListener('click', () => {
    const token = localStorage.getItem('access_token');
    
    navigator.clipboard.writeText(token).then(() => {
        showToast('Token copied to clipboard!', 'success');
        
        // Visual feedback
        const btn = document.getElementById('copyTokenBtn');
        const originalHTML = btn.innerHTML;
        btn.innerHTML = '<i class="fas fa-check"></i> Copied!';
        setTimeout(() => {
            btn.innerHTML = originalHTML;
        }, 2000);
    }).catch(err => {
        console.error('Failed to copy:', err);
        showToast('Failed to copy token', 'error');
    });
});

// Logout function
function logout() {
    // Clear all stored data
    localStorage.removeItem('access_token');
    localStorage.removeItem('token_type');
    localStorage.removeItem('user');
    
    // Redirect to login
    window.location.href = 'index.html';
}

// Logout button handler
document.getElementById('logoutBtn').addEventListener('click', () => {
    if (confirm('Are you sure you want to logout?')) {
        logout();
    }
});

// Toast notification
function showToast(message, type = 'success', duration = 3000) {
    const toast = document.getElementById('toast');
    const toastMessage = document.getElementById('toastMessage');
    const icon = toast.querySelector('i');
    
    toastMessage.textContent = message;
    
    // Set icon and color based on type
    if (type === 'success') {
        icon.className = 'fas fa-check-circle';
        toast.style.background = '#34a853';
    } else if (type === 'error') {
        icon.className = 'fas fa-exclamation-circle';
        toast.style.background = '#ea4335';
    }
    
    // Show toast
    toast.classList.add('show');
    
    // Hide after duration
    setTimeout(() => {
        toast.classList.remove('show');
    }, duration);
}

// Auto-refresh subscriptions every 5 minutes
setInterval(() => {
    loadSubscriptions();
}, 5 * 60 * 1000);
