/**
 * Prestige Events - Public View Script
 * Connects to PHP backend via API
 */

// Global state
let cart = [];
let currentFilter = 'all';
let allEvents = [];

// Initialize on page load
document.addEventListener('DOMContentLoaded', async function () {
  await loadFeaturedEvent();
  await loadEvents();
  updateCartCount();
  setupEventListeners();
});

/**
 * Load featured event from API
 */
async function loadFeaturedEvent() {
  const featuredContainer = document.getElementById('featuredEventCard');
  
  if (!featuredContainer) return;
  
  try {
    // Fetch first approved event as featured
    const response = await EventsAPI.getEvents({ status: 'approved', page_size: 1 });
    const events = response.events || [];
    
    if (events.length === 0) {
      featuredContainer.innerHTML = '<p style="text-align: center; padding: 2rem;">No featured events available</p>';
      return;
    }
    
    const event = events[0];
    const formattedDate = Utils.formatDate(event.date || event.event_date, event.time || event.event_time);
    const category = event.cultural_tags && event.cultural_tags.length > 0 
      ? event.cultural_tags[0] 
      : 'Event';
    const image = event.image || 'https://images.unsplash.com/photo-1492684223066-81342ee5ff30?w=600&h=400&fit=crop';
    
    featuredContainer.innerHTML = `
      <div class="event-card">
        <div class="event-image">
          <img src="${image}" alt="${event.title}">
          <span class="event-badge">Featured</span>
          <span class="event-category">${category}</span>
        </div>
        <div class="event-content">
          <h3 class="event-title">${event.title}</h3>
          <div class="event-date">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <rect x="3" y="4" width="18" height="18" rx="2" ry="2"/>
              <line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/>
              <line x1="3" y1="10" x2="21" y2="10"/>
            </svg>
            ${formattedDate}
          </div>
          <div class="event-location">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/>
              <circle cx="12" cy="10" r="3"/>
            </svg>
            ${event.venue}, ${event.location || 'TBA'}
          </div>
          <div class="event-stats">
            <div class="event-stat">
              <span class="event-stat-label">Capacity</span>
              <span class="event-stat-value">${event.capacity}</span>
            </div>
            <div class="event-stat">
              <span class="event-stat-label">Type</span>
              <span class="event-stat-value">${event.is_hybrid ? 'Hybrid' : 'In-Person'}</span>
            </div>
            <div class="event-stat">
              <span class="event-stat-label">Status</span>
              <span class="event-stat-value">✓ ${event.approval_status}</span>
            </div>
          </div>
          <div class="event-footer">
            <button class="btn-secondary" onclick="viewEventDetails(${event.event_id})">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"/>
                <circle cx="12" cy="12" r="3"/>
              </svg>
              View Details
            </button>
            <button class="btn-secondary" onclick="openCommunityChat(${event.event_id})">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>
              </svg>
              Community
            </button>
            <button class="btn-primary" onclick="addToCart(${event.event_id}, '${event.title}', 100, '${image}')">
              Buy Tickets
            </button>
          </div>
        </div>
      </div>
    `;
    
  } catch (error) {
    console.error('Error loading featured event:', error);
    featuredContainer.innerHTML = `
      <p style="text-align: center; padding: 2rem; color: var(--color-text-secondary);">
        Unable to load featured event
      </p>
    `;
  }
}

/**
 * Load events from API
 */
async function loadEvents() {
  const grid = document.getElementById('eventsGrid');
  
  try {
    // Show loading
    grid.innerHTML = '<div style="grid-column: 1/-1; text-align: center; padding: 4rem;"><h3>Loading events...</h3></div>';
    
    // Fetch events from API
    const response = await EventsAPI.getEvents({ status: 'approved' });
    allEvents = response.events || [];
    
    // Render events
    renderEvents();
    
  } catch (error) {
    console.error('Error loading events:', error);
    grid.innerHTML = `
      <div style="grid-column: 1/-1; text-align: center; padding: 4rem;">
        <h3 style="color: var(--color-text-secondary);">Unable to load events</h3>
        <p style="color: var(--color-text-secondary); margin-top: 1rem;">${error.message}</p>
        <button class="btn-primary" style="margin-top: 1rem;" onclick="loadEvents()">Retry</button>
      </div>
    `;
  }
}

/**
 * Render events to the grid
 */
function renderEvents() {
  const grid = document.getElementById('eventsGrid');
  const filteredEvents = currentFilter === 'all' 
    ? allEvents 
    : allEvents.filter((e) => e.category_id === parseInt(currentFilter));

  if (filteredEvents.length === 0) {
    grid.innerHTML = `
      <div style="grid-column: 1/-1; text-align: center; padding: 4rem;">
        <h3 style="color: var(--color-text-secondary);">No events found</h3>
        <p style="color: var(--color-text-secondary); margin-top: 1rem;">Try a different filter</p>
      </div>
    `;
    return;
  }

  grid.innerHTML = filteredEvents
    .map((event) => {
      // Format date and time
      const formattedDate = Utils.formatDate(event.date || event.event_date, event.time || event.event_time);
      
      // Get category name from cultural_tags or use default
      const category = event.cultural_tags && event.cultural_tags.length > 0 
        ? event.cultural_tags[0] 
        : 'Event';
      
      // Determine badge
      const badge = event.approval_status === 'approved' ? 'Featured' : '';
      
      // Use placeholder image if none provided
      const image = event.image || 'https://images.unsplash.com/photo-1492684223066-81342ee5ff30?w=600&h=400&fit=crop';
      
      return `
        <div class="event-card" data-category="${event.category_id}">
          <div class="event-image">
            <img src="${image}" alt="${event.title}">
            ${badge ? `<span class="event-badge">${badge}</span>` : ''}
            <span class="event-category">${category}</span>
          </div>
          <div class="event-content">
            <h3 class="event-title">${event.title}</h3>
            <div class="event-date">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <rect x="3" y="4" width="18" height="18" rx="2" ry="2"/>
                <line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/>
                <line x1="3" y1="10" x2="21" y2="10"/>
              </svg>
              ${formattedDate}
            </div>
            <div class="event-location">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/>
                <circle cx="12" cy="10" r="3"/>
              </svg>
              ${event.venue}, ${event.location || 'TBA'}
            </div>
            <div class="event-stats">
              <div class="event-stat">
                <span class="event-stat-label">Capacity</span>
                <span class="event-stat-value">${event.capacity}</span>
              </div>
              <div class="event-stat">
                <span class="event-stat-label">Type</span>
                <span class="event-stat-value">${event.is_hybrid ? 'Hybrid' : 'In-Person'}</span>
              </div>
              <div class="event-stat">
                <span class="event-stat-label">Status</span>
                <span class="event-stat-value">✓ ${event.approval_status}</span>
              </div>
            </div>
            <div class="event-footer">
              <button class="btn-secondary" onclick="viewEventDetails(${event.event_id})">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"/>
                  <circle cx="12" cy="12" r="3"/>
                </svg>
                Details
              </button>
              <button class="btn-secondary" onclick="openCommunityChat(${event.event_id})">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>
                </svg>
                Community
              </button>
              <button class="btn-primary" onclick="addToCart(${event.event_id}, '${event.title}', 100, '${image}')">
                Buy Tickets
              </button>
            </div>
          </div>
        </div>
      `;
    })
    .join('');
}

/**
 * Filter events by category
 */
function filterEvents(category) {
  currentFilter = category;

  // Update active button
  document.querySelectorAll('.filter-btn').forEach((btn) => {
    btn.classList.remove('active');
  });
  
  // Find and activate the clicked button
  const clickedBtn = event.target.closest('.filter-btn');
  if (clickedBtn) {
    clickedBtn.classList.add('active');
  }

  renderEvents();
}

/**
 * Search events
 */
async function searchEvents() {
  const query = document.getElementById('searchInput').value.trim();
  const grid = document.getElementById('eventsGrid');

  if (!query) {
    renderEvents();
    return;
  }

  try {
    grid.innerHTML = '<div style="grid-column: 1/-1; text-align: center; padding: 4rem;"><h3>Searching...</h3></div>';
    
    const response = await EventsAPI.searchEvents(query);
    allEvents = response.events || [];
    renderEvents();
    
  } catch (error) {
    console.error('Search error:', error);
    Utils.showNotification('Search failed. Please try again.', 'error');
    renderEvents();
  }
}

/**
 * View event details
 */
async function viewEventDetails(eventId) {
  try {
    const event = await EventsAPI.getEvent(eventId);
    
    const culturalTags = event.cultural_tags ? event.cultural_tags.join(', ') : 'N/A';
    const formattedDate = Utils.formatDate(event.date || event.event_date, event.time || event.event_time);
    const image = event.image || 'https://images.unsplash.com/photo-1492684223066-81342ee5ff30?w=600&h=400&fit=crop';
    
    // Create modal
    const modal = document.createElement('div');
    modal.className = 'modal-overlay active';
    modal.innerHTML = `
      <div class="modal" style="max-width: 800px;">
        <div class="modal-header">
          <h3 class="modal-title">${event.title}</h3>
          <button class="close-modal" onclick="this.closest('.modal-overlay').remove()">×</button>
        </div>
        <div style="padding: 0 2rem 2rem 2rem;">
          <img src="${image}" alt="${event.title}" style="width: 100%; height: 300px; object-fit: cover; border-radius: 12px; margin-bottom: 1.5rem;">
          
          <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1rem; margin-bottom: 1.5rem;">
            <div style="background: rgba(212, 175, 55, 0.1); padding: 1rem; border-radius: 8px;">
              <div style="color: var(--color-primary); font-size: 0.85rem; margin-bottom: 0.5rem;">📅 Date & Time</div>
              <div style="color: var(--color-text); font-weight: 600;">${formattedDate}</div>
            </div>
            <div style="background: rgba(212, 175, 55, 0.1); padding: 1rem; border-radius: 8px;">
              <div style="color: var(--color-primary); font-size: 0.85rem; margin-bottom: 0.5rem;">📍 Location</div>
              <div style="color: var(--color-text); font-weight: 600;">${event.venue || 'TBA'}</div>
            </div>
            <div style="background: rgba(212, 175, 55, 0.1); padding: 1rem; border-radius: 8px;">
              <div style="color: var(--color-primary); font-size: 0.85rem; margin-bottom: 0.5rem;">🏷️ Tags</div>
              <div style="color: var(--color-text); font-weight: 600;">${culturalTags}</div>
            </div>
          </div>
          
          <div style="margin-bottom: 1.5rem;">
            <h4 style="color: var(--color-text); margin-bottom: 0.75rem;">About This Event</h4>
            <p style="color: var(--color-text-secondary); line-height: 1.6;">${event.description || 'No description available.'}</p>
          </div>
          
          <div style="display: flex; gap: 1rem; margin-top: 2rem;">
            <button class="btn-primary" onclick="addToCart(${event.event_id}, '${event.title}', 100, '${image}'); this.closest('.modal-overlay').remove();" style="flex: 1;">
              Buy Tickets
            </button>
            <button class="btn-secondary" onclick="openCommunityChat(${event.event_id})" style="flex: 1;">
              Join Community
            </button>
          </div>
        </div>
      </div>
    `;
    
    document.body.appendChild(modal);
    
    // Close on outside click
    modal.addEventListener('click', function(e) {
      if (e.target === modal) {
        modal.remove();
      }
    });
    
  } catch (error) {
    console.error('Error loading event details:', error);
    Utils.showNotification('Unable to load event details', 'error');
  }
}

/**
 * Open community chat room for an event
 */
function openCommunityChat(eventId) {
  // Navigate to event community page with event ID as query parameter
  window.location.href = `event-community.html?event_id=${eventId}`;
}

/**
 * Add item to cart
 */
function addToCart(id, title, price, image) {
  const existingItem = cart.find((item) => item.id === id);

  if (existingItem) {
    existingItem.quantity++;
  } else {
    cart.push({ id, title, price, image, quantity: 1 });
  }

  updateCartCount();
  updateCartDisplay();
  Utils.showNotification('✓ Added to cart!', 'success');
}

/**
 * Update cart count badge
 */
function updateCartCount() {
  const count = cart.reduce((total, item) => total + item.quantity, 0);
  const badge = document.getElementById('cartCount');
  if (badge) {
    badge.textContent = count;
  }
}

/**
 * Update cart display in modal
 */
function updateCartDisplay() {
  const cartItems = document.getElementById('cartItems');
  const cartTotal = document.getElementById('cartTotal');

  if (!cartItems || !cartTotal) return;

  if (cart.length === 0) {
    cartItems.innerHTML = '<p style="text-align: center; color: var(--color-text-secondary); padding: 2rem;">Your cart is empty</p>';
    cartTotal.style.display = 'none';
  } else {
    cartItems.innerHTML = cart
      .map(
        (item) => `
        <div class="cart-item">
          <img src="${item.image}" alt="${item.title}" class="cart-item-image">
          <div class="cart-item-details">
            <div class="cart-item-title">${item.title}</div>
            <div class="cart-item-price">GH₵${item.price} × ${item.quantity}</div>
            <div class="quantity-control">
              <button class="quantity-btn" onclick="updateQuantity(${item.id}, -1)">−</button>
              <span style="color: var(--color-text); font-weight: 600;">${item.quantity}</span>
              <button class="quantity-btn" onclick="updateQuantity(${item.id}, 1)">+</button>
              <button class="quantity-btn" style="margin-left: auto;" onclick="removeFromCart(${item.id})">
                <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <polyline points="3 6 5 6 21 6"/><path d="M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6m3 0V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"/>
                </svg>
              </button>
            </div>
          </div>
        </div>
      `
      )
      .join('');

    const total = cart.reduce((sum, item) => sum + item.price * item.quantity, 0);
    document.getElementById('totalAmount').textContent = `GH₵${total.toFixed(2)}`;
    cartTotal.style.display = 'block';
  }
}

/**
 * Update item quantity in cart
 */
function updateQuantity(id, change) {
  const item = cart.find((item) => item.id === id);
  if (item) {
    item.quantity += change;
    if (item.quantity <= 0) {
      removeFromCart(id);
    } else {
      updateCartCount();
      updateCartDisplay();
    }
  }
}

/**
 * Remove item from cart
 */
function removeFromCart(id) {
  cart = cart.filter((item) => item.id !== id);
  updateCartCount();
  updateCartDisplay();
  Utils.showNotification('✓ Removed from cart', 'success');
}

/**
 * Toggle cart modal
 */
function toggleCart() {
  const modal = document.getElementById('cartModal');
  if (modal) {
    modal.classList.toggle('active');
    if (modal.classList.contains('active')) {
      updateCartDisplay();
    }
  }
}

/**
 * Checkout process
 */
function checkout() {
  if (cart.length === 0) {
    Utils.showNotification('Your cart is empty', 'error');
    return;
  }

  // Check guest mode restrictions
  if (GuestManager.isGuestMode()) {
    const canBuy = GuestManager.checkAccess('buyTickets');
    if (!canBuy) {
      return; // Guest manager will show upgrade prompt
    }
  }

  const total = cart.reduce((sum, item) => sum + item.price * item.quantity, 0);
  const itemCount = cart.reduce((count, item) => count + item.quantity, 0);

  // Check if user is authenticated
  if (!AuthAPI.isAuthenticated() && !GuestManager.isGuestMode()) {
    if (confirm('You need to login or continue as guest to checkout. Go to login page?')) {
      window.location.href = 'login.html';
    }
    return;
  }

  // TODO: Implement actual payment integration
  alert(
    `🎉 Proceeding to Checkout\n\nItems: ${itemCount} ticket(s)\nTotal: GH₵${total.toFixed(2)}\n\nYou will be redirected to secure payment gateway.\n\nPayment Methods:\n• MTN MoMo\n• Vodafone Cash\n• AirtelTigo Money\n• Credit/Debit Card`
  );

  // Simulate successful checkout
  setTimeout(() => {
    cart = [];
    updateCartCount();
    toggleCart();
    Utils.showNotification('✓ Order placed successfully! Check your email for tickets.', 'success');
  }, 1000);
}

/**
 * Setup event listeners
 */
function setupEventListeners() {
  // Close modal on outside click
  const cartModalEl = document.getElementById('cartModal');
  if (cartModalEl) {
    cartModalEl.addEventListener('click', function (e) {
      if (e.target === this) {
        toggleCart();
      }
    });
  }

  // Search on Enter key
  const searchInputEl = document.getElementById('searchInput');
  if (searchInputEl) {
    searchInputEl.addEventListener('keypress', function (e) {
      if (e.key === 'Enter') {
        searchEvents();
      }
    });
  }
}
