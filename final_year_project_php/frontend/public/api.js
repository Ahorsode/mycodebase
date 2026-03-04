/**
 * API Configuration and Helper Functions
 * Connects frontend to PHP backend
 */

// API Configuration
const API_CONFIG = {
    BASE_URL: 'http://localhost:8000',
    ENDPOINTS: {
        // Auth
        REGISTER: '/api/auth/register',
        LOGIN: '/api/auth/login',
        
        // Events
        EVENTS: '/api/events',
        EVENT_DETAIL: (id) => `/api/events/${id}`,
        MY_EVENTS: '/api/events/organizer/my-events',
        APPROVE_EVENT: (id) => `/api/events/${id}/approve`,
    }
};

// Token Management
const TokenManager = {
    get: () => localStorage.getItem('access_token'),
    set: (token) => localStorage.setItem('access_token', token),
    remove: () => localStorage.removeItem('access_token'),
    isValid: () => !!TokenManager.get()
};

// User Management
const UserManager = {
    get: () => JSON.parse(localStorage.getItem('user') || 'null'),
    set: (user) => localStorage.setItem('user', JSON.stringify(user)),
    remove: () => localStorage.removeItem('user'),
    isLoggedIn: () => !!UserManager.get()
};

// API Client
class APIClient {
    /**
     * Make HTTP request to API
     */
    static async request(endpoint, options = {}) {
        const url = `${API_CONFIG.BASE_URL}${endpoint}`;
        const token = TokenManager.get();
        
        const config = {
            headers: {
                'Content-Type': 'application/json',
                ...(token && { 'Authorization': `Bearer ${token}` }),
                ...options.headers
            },
            ...options
        };

        try {
            const response = await fetch(url, config);
            const data = await response.json();

            if (!response.ok) {
                // PHP backend returns 'error' field, not 'detail'
                throw new Error(data.error || data.detail || `HTTP ${response.status}: ${response.statusText}`);
            }

            return data;
        } catch (error) {
            console.error('API Error:', error);
            
            // Handle 401 Unauthorized
            if (error.message.includes('401') || error.message.includes('Authentication required')) {
                TokenManager.remove();
                UserManager.remove();
                window.location.href = '/frontend/public/login.html';
            }
            
            throw error;
        }
    }

    /**
     * GET request
     */
    static async get(endpoint, params = {}) {
        const queryString = new URLSearchParams(params).toString();
        const url = queryString ? `${endpoint}?${queryString}` : endpoint;
        
        return this.request(url, { method: 'GET' });
    }

    /**
     * POST request
     */
    static async post(endpoint, data) {
        return this.request(endpoint, {
            method: 'POST',
            body: JSON.stringify(data)
        });
    }

    /**
     * PUT request
     */
    static async put(endpoint, data) {
        return this.request(endpoint, {
            method: 'PUT',
            body: JSON.stringify(data)
        });
    }

    /**
     * PATCH request
     */
    static async patch(endpoint, data) {
        return this.request(endpoint, {
            method: 'PATCH',
            body: JSON.stringify(data)
        });
    }

    /**
     * DELETE request
     */
    static async delete(endpoint) {
        return this.request(endpoint, { method: 'DELETE' });
    }
}

// Authentication API
const AuthAPI = {
    /**
     * Register new user
     */
    async register(userData) {
        const response = await APIClient.post(API_CONFIG.ENDPOINTS.REGISTER, userData);
        return response;
    },

    /**
     * Login user
     */
    async login(email, password) {
        const response = await APIClient.post(API_CONFIG.ENDPOINTS.LOGIN, { email, password });
        
        if (response.access_token) {
            TokenManager.set(response.access_token);
            // Decode token to get user info (basic JWT decode)
            const payload = JSON.parse(atob(response.access_token.split('.')[1]));
            UserManager.set({
                user_id: payload.sub,
                email: payload.email,
                role: payload.role
            });
        }
        
        return response;
    },

    /**
     * Logout user
     */
    logout() {
        TokenManager.remove();
        UserManager.remove();
        window.location.href = '/frontend/public/index.html';
    },

    /**
     * Check if user is authenticated
     */
    isAuthenticated() {
        return TokenManager.isValid() && UserManager.isLoggedIn();
    },

    /**
     * Get current user
     */
    getCurrentUser() {
        return UserManager.get();
    }
};

// Events API
const EventsAPI = {
    /**
     * Get all events with filters
     */
    async getEvents(filters = {}) {
        return await APIClient.get(API_CONFIG.ENDPOINTS.EVENTS, filters);
    },

    /**
     * Get single event by ID
     */
    async getEvent(eventId) {
        return await APIClient.get(API_CONFIG.ENDPOINTS.EVENT_DETAIL(eventId));
    },

    /**
     * Create new event (Organizer/Admin only)
     */
    async createEvent(eventData) {
        return await APIClient.post(API_CONFIG.ENDPOINTS.EVENTS, eventData);
    },

    /**
     * Update event (Owner/Admin only)
     */
    async updateEvent(eventId, eventData) {
        return await APIClient.put(API_CONFIG.ENDPOINTS.EVENT_DETAIL(eventId), eventData);
    },

    /**
     * Delete event (Owner/Admin only)
     */
    async deleteEvent(eventId) {
        return await APIClient.delete(API_CONFIG.ENDPOINTS.EVENT_DETAIL(eventId));
    },

    /**
     * Get my events (Organizer only)
     */
    async getMyEvents() {
        return await APIClient.get(API_CONFIG.ENDPOINTS.MY_EVENTS);
    },

    /**
     * Approve/Reject event (Admin only)
     */
    async approveEvent(eventId, status) {
        return await APIClient.patch(API_CONFIG.ENDPOINTS.APPROVE_EVENT(eventId), {
            approval_status: status
        });
    },

    /**
     * Search events
     */
    async searchEvents(query) {
        return await APIClient.get(API_CONFIG.ENDPOINTS.EVENTS, { search: query });
    },

    /**
     * Filter events by location
     */
    async filterByLocation(location) {
        return await APIClient.get(API_CONFIG.ENDPOINTS.EVENTS, { location });
    },

    /**
     * Filter events by category
     */
    async filterByCategory(categoryId) {
        return await APIClient.get(API_CONFIG.ENDPOINTS.EVENTS, { category_id: categoryId });
    },

    /**
     * Filter events by date range
     */
    async filterByDateRange(dateFrom, dateTo) {
        return await APIClient.get(API_CONFIG.ENDPOINTS.EVENTS, {
            date_from: dateFrom,
            date_to: dateTo
        });
    }
};

// Utility Functions
const Utils = {
    /**
     * Format date from API format to display format
     */
    formatDate(dateString, timeString) {
        if (!dateString) return 'Date TBA';
        
        const date = new Date(dateString);
        const months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
        const month = months[date.getMonth()];
        const day = date.getDate();
        const year = date.getFullYear();
        
        // Format time (HH:MM:SS to HH:MM AM/PM)
        if (timeString) {
            const [hours, minutes] = timeString.split(':');
            const hour = parseInt(hours);
            const ampm = hour >= 12 ? 'PM' : 'AM';
            const displayHour = hour % 12 || 12;
            return `${month} ${day}, ${year} • ${displayHour}:${minutes} ${ampm}`;
        }
        
        return `${month} ${day}, ${year}`;
    },

    /**
     * Show loading spinner
     */
    showLoading(element) {
        element.innerHTML = '<div class="loading">Loading...</div>';
    },

    /**
     * Show error message
     */
    showError(element, message) {
        element.innerHTML = `<div class="error">${message}</div>`;
    },

    /**
     * Show success notification
     */
    showNotification(message, type = 'success') {
        const notification = document.createElement('div');
        notification.className = `notification notification-${type}`;
        notification.textContent = message;
        document.body.appendChild(notification);
        
        setTimeout(() => {
            notification.classList.add('show');
        }, 100);
        
        setTimeout(() => {
            notification.classList.remove('show');
            setTimeout(() => notification.remove(), 300);
        }, 3000);
    }
};

// Export for use in other files
if (typeof module !== 'undefined' && module.exports) {
    module.exports = { APIClient, AuthAPI, EventsAPI, TokenManager, UserManager, Utils, API_CONFIG };
}
