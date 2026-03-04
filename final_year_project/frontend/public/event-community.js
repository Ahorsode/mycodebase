/**
 * Event Community - Chat, Polls, and Member Management
 */

// Global state
let currentEventId = null;
let currentUser = null;
let isOrganizer = false;
let messages = [];
let polls = [];
let pinnedMessages = [];
let currentTab = 'chat';

// Initialize on page load
document.addEventListener('DOMContentLoaded', async function() {
    // Get event ID from URL
    const urlParams = new URLSearchParams(window.location.search);
    currentEventId = urlParams.get('eventId');
    
    if (!currentEventId) {
        alert('Event not found');
        window.history.back();
        return;
    }

    // Check authentication
    if (AuthAPI.isAuthenticated()) {
        currentUser = AuthAPI.getCurrentUser();
    } else if (GuestManager.isGuestMode()) {
        currentUser = {
            user_id: 'guest_' + Date.now(),
            email: 'Guest User',
            role: GuestManager.getGuestType()
        };
    } else {
        if (confirm('You need to login or continue as guest to access the community. Go to login?')) {
            window.location.href = 'login.html';
        }
        return;
    }

    // Load event details
    await loadEventDetails();
    
    // Check if user has access (purchased ticket or is organizer)
    await checkAccess();
    
    // Load initial data
    await loadMessages();
    await loadPolls();
    
    // Setup real-time updates (polling every 5 seconds)
    setInterval(loadMessages, 5000);
    setInterval(loadPolls, 10000);
});

/**
 * Load event details
 */
async function loadEventDetails() {
    try {
        const event = await EventsAPI.getEvent(currentEventId);
        
        document.getElementById('eventTitle').textContent = event.title;
        document.getElementById('eventDate').textContent = `📅 ${Utils.formatDate(event.date, event.time)}`;
        document.getElementById('eventLocation').textContent = `📍 ${event.venue}, ${event.location}`;
        
        // Check if current user is organizer
        if (currentUser.user_id === event.organizer_id || currentUser.role === 'admin') {
            isOrganizer = true;
            document.getElementById('organizerControls').classList.add('active');
        }
    } catch (error) {
        console.error('Error loading event:', error);
        alert('Failed to load event details');
    }
}

/**
 * Check if user has access to community
 */
async function checkAccess() {
    // TODO: Check if user has purchased ticket or is organizer
    // For now, allow all authenticated users
    return true;
}

/**
 * Load chat messages
 */
async function loadMessages() {
    try {
        // TODO: Replace with actual API call
        // const response = await fetch(`/api/events/${currentEventId}/messages`);
        // messages = await response.json();
        
        // Mock data for now
        if (messages.length === 0) {
            messages = [
                {
                    message_id: 1,
                    user_id: 2,
                    user_name: 'Kwame Mensah',
                    is_organizer: true,
                    message: 'Welcome to the event community! Feel free to ask questions and connect with other attendees.',
                    timestamp: new Date(Date.now() - 3600000).toISOString(),
                    is_pinned: true
                },
                {
                    message_id: 2,
                    user_id: 4,
                    user_name: 'Kofi Asante',
                    is_organizer: false,
                    message: 'Excited for this event! When do doors open?',
                    timestamp: new Date(Date.now() - 1800000).toISOString(),
                    is_pinned: false
                },
                {
                    message_id: 3,
                    user_id: 2,
                    user_name: 'Kwame Mensah',
                    is_organizer: true,
                    message: 'Doors open at 6:30 PM, 30 minutes before the event starts!',
                    timestamp: new Date(Date.now() - 1200000).toISOString(),
                    is_pinned: false
                }
            ];
        }
        
        renderMessages();
    } catch (error) {
        console.error('Error loading messages:', error);
    }
}

/**
 * Render messages to DOM
 */
function renderMessages() {
    const container = document.getElementById('messagesContainer');
    const pinnedContainer = document.getElementById('pinnedMessagesList');
    
    // Separate pinned and regular messages
    pinnedMessages = messages.filter(m => m.is_pinned);
    const regularMessages = messages.filter(m => !m.is_pinned);
    
    // Show/hide pinned section
    if (pinnedMessages.length > 0) {
        document.getElementById('pinnedMessages').classList.add('active');
        pinnedContainer.innerHTML = pinnedMessages.map(msg => createMessageHTML(msg, true)).join('');
    } else {
        document.getElementById('pinnedMessages').classList.remove('active');
    }
    
    // Render regular messages
    container.innerHTML = regularMessages.map(msg => createMessageHTML(msg, false)).join('');
    
    // Scroll to bottom
    container.scrollTop = container.scrollHeight;
}

/**
 * Create message HTML
 */
function createMessageHTML(msg, isPinnedView = false) {
    const initials = msg.user_name.split(' ').map(n => n[0]).join('').toUpperCase();
    const timeAgo = getTimeAgo(new Date(msg.timestamp));
    const isCurrentUser = msg.user_id === currentUser.user_id;
    
    return `
        <div class="message ${msg.is_pinned && !isPinnedView ? 'pinned' : ''}" data-message-id="${msg.message_id}">
            <div class="message-avatar">${initials}</div>
            <div class="message-content">
                <div class="message-header">
                    <span class="message-author">${msg.user_name}</span>
                    ${msg.is_organizer ? '<span class="organizer-badge">Organizer</span>' : ''}
                    <span class="message-time">${timeAgo}</span>
                </div>
                <div class="message-text">${escapeHtml(msg.message)}</div>
                <div class="message-actions">
                    ${isOrganizer && !msg.is_pinned ? `
                        <button class="message-action" onclick="pinMessage(${msg.message_id})">
                            📌 Pin
                        </button>
                    ` : ''}
                    ${isOrganizer && msg.is_pinned ? `
                        <button class="message-action" onclick="unpinMessage(${msg.message_id})">
                            📌 Unpin
                        </button>
                    ` : ''}
                    ${(isCurrentUser || isOrganizer) ? `
                        <button class="message-action" onclick="deleteMessage(${msg.message_id})">
                            🗑️ Delete
                        </button>
                    ` : ''}
                </div>
            </div>
        </div>
    `;
}

/**
 * Send message
 */
async function sendMessage() {
    const input = document.getElementById('messageInput');
    const message = input.value.trim();
    
    if (!message) return;
    
    try {
        // TODO: Replace with actual API call
        // await fetch(`/api/events/${currentEventId}/messages`, {
        //     method: 'POST',
        //     body: JSON.stringify({ message })
        // });
        
        // Mock: Add message locally
        const newMessage = {
            message_id: messages.length + 1,
            user_id: currentUser.user_id,
            user_name: currentUser.email.split('@')[0],
            is_organizer: isOrganizer,
            message: message,
            timestamp: new Date().toISOString(),
            is_pinned: false
        };
        
        messages.push(newMessage);
        renderMessages();
        
        // Clear input
        input.value = '';
        input.style.height = 'auto';
        
    } catch (error) {
        console.error('Error sending message:', error);
        alert('Failed to send message');
    }
}

/**
 * Handle Enter key in message input
 */
function handleEnter(event) {
    if (event.key === 'Enter' && !event.shiftKey) {
        event.preventDefault();
        sendMessage();
    }
}

/**
 * Pin message (organizer only)
 */
async function pinMessage(messageId) {
    if (!isOrganizer) {
        alert('Only organizers can pin messages');
        return;
    }
    
    try {
        // TODO: API call to pin message
        // await fetch(`/api/events/${currentEventId}/messages/${messageId}/pin`, { method: 'POST' });
        
        // Mock: Update locally
        const message = messages.find(m => m.message_id === messageId);
        if (message) {
            message.is_pinned = true;
            renderMessages();
        }
    } catch (error) {
        console.error('Error pinning message:', error);
    }
}

/**
 * Unpin message (organizer only)
 */
async function unpinMessage(messageId) {
    if (!isOrganizer) return;
    
    try {
        // TODO: API call
        const message = messages.find(m => m.message_id === messageId);
        if (message) {
            message.is_pinned = false;
            renderMessages();
        }
    } catch (error) {
        console.error('Error unpinning message:', error);
    }
}

/**
 * Delete message
 */
async function deleteMessage(messageId) {
    if (!confirm('Delete this message?')) return;
    
    try {
        // TODO: API call
        messages = messages.filter(m => m.message_id !== messageId);
        renderMessages();
    } catch (error) {
        console.error('Error deleting message:', error);
    }
}

/**
 * Load polls
 */
async function loadPolls() {
    try {
        // TODO: Replace with actual API call
        // const response = await fetch(`/api/events/${currentEventId}/polls`);
        // polls = await response.json();
        
        // Mock data
        if (polls.length === 0) {
            polls = [
                {
                    poll_id: 1,
                    question: 'What time would you prefer for the after-party?',
                    options: [
                        { text: '10:00 PM', votes: 15, percentage: 45 },
                        { text: '11:00 PM', votes: 12, percentage: 36 },
                        { text: '12:00 AM', votes: 6, percentage: 19 }
                    ],
                    total_votes: 33,
                    created_by: 'Kwame Mensah',
                    created_at: new Date(Date.now() - 7200000).toISOString(),
                    is_active: true,
                    user_voted: false
                }
            ];
        }
        
        renderPolls();
    } catch (error) {
        console.error('Error loading polls:', error);
    }
}

/**
 * Render polls
 */
function renderPolls() {
    const container = document.getElementById('pollsList');
    
    if (polls.length === 0) {
        container.innerHTML = `
            <div style="text-align: center; padding: 4rem; color: var(--color-text-secondary);">
                <h3>No polls yet</h3>
                <p>The organizer hasn't created any polls.</p>
            </div>
        `;
        return;
    }
    
    container.innerHTML = polls.map(poll => `
        <div class="poll-card">
            <div class="poll-header">
                <h3 class="poll-question">${escapeHtml(poll.question)}</h3>
                <span class="poll-status">${poll.is_active ? 'Active' : 'Closed'}</span>
            </div>
            <div class="poll-options">
                ${poll.options.map((option, index) => `
                    <div class="poll-option ${poll.user_voted ? '' : 'clickable'}" 
                         onclick="${poll.user_voted ? '' : `votePoll(${poll.poll_id}, ${index})`}">
                        <div class="poll-option-text">${escapeHtml(option.text)}</div>
                        <div class="poll-option-bar">
                            <div class="poll-option-fill" style="width: ${option.percentage}%"></div>
                        </div>
                        <div class="poll-option-stats">
                            <span>${option.votes} votes</span>
                            <span>${option.percentage}%</span>
                        </div>
                    </div>
                `).join('')}
            </div>
            <div class="poll-footer">
                <div class="poll-meta">
                    ${poll.total_votes} total votes • Created by ${poll.created_by}
                </div>
                ${isOrganizer ? `
                    <button class="message-action" onclick="closePoll(${poll.poll_id})">
                        ${poll.is_active ? 'Close Poll' : 'Reopen Poll'}
                    </button>
                ` : ''}
            </div>
        </div>
    `).join('');
}

/**
 * Vote on poll
 */
async function votePoll(pollId, optionIndex) {
    try {
        // TODO: API call
        const poll = polls.find(p => p.poll_id === pollId);
        if (poll && !poll.user_voted) {
            poll.options[optionIndex].votes++;
            poll.total_votes++;
            poll.user_voted = true;
            
            // Recalculate percentages
            poll.options.forEach(opt => {
                opt.percentage = Math.round((opt.votes / poll.total_votes) * 100);
            });
            
            renderPolls();
        }
    } catch (error) {
        console.error('Error voting:', error);
    }
}

/**
 * Close/Reopen poll (organizer only)
 */
async function closePoll(pollId) {
    if (!isOrganizer) return;
    
    try {
        const poll = polls.find(p => p.poll_id === pollId);
        if (poll) {
            poll.is_active = !poll.is_active;
            renderPolls();
        }
    } catch (error) {
        console.error('Error toggling poll:', error);
    }
}

/**
 * Open create poll modal
 */
function openCreatePoll() {
    if (!isOrganizer) {
        alert('Only organizers can create polls');
        return;
    }
    document.getElementById('createPollModal').classList.add('active');
}

/**
 * Close create poll modal
 */
function closeCreatePoll() {
    document.getElementById('createPollModal').classList.remove('active');
    document.getElementById('createPollForm').reset();
    
    // Reset to 2 options
    const builder = document.getElementById('pollOptionsBuilder');
    builder.innerHTML = `
        <div class="poll-option-input">
            <input type="text" class="form-input" placeholder="Option 1" required>
        </div>
        <div class="poll-option-input">
            <input type="text" class="form-input" placeholder="Option 2" required>
        </div>
    `;
}

/**
 * Add poll option
 */
function addPollOption() {
    const builder = document.getElementById('pollOptionsBuilder');
    const optionCount = builder.children.length + 1;
    
    if (optionCount > 10) {
        alert('Maximum 10 options allowed');
        return;
    }
    
    const optionDiv = document.createElement('div');
    optionDiv.className = 'poll-option-input';
    optionDiv.innerHTML = `
        <input type="text" class="form-input" placeholder="Option ${optionCount}" required>
        <button type="button" class="btn-remove" onclick="this.parentElement.remove()">×</button>
    `;
    builder.appendChild(optionDiv);
}

/**
 * Submit poll
 */
async function submitPoll(event) {
    event.preventDefault();
    
    const question = document.getElementById('pollQuestion').value;
    const optionInputs = document.querySelectorAll('#pollOptionsBuilder input');
    const options = Array.from(optionInputs).map(input => ({
        text: input.value,
        votes: 0,
        percentage: 0
    }));
    
    try {
        // TODO: API call
        const newPoll = {
            poll_id: polls.length + 1,
            question,
            options,
            total_votes: 0,
            created_by: currentUser.email.split('@')[0],
            created_at: new Date().toISOString(),
            is_active: true,
            user_voted: false
        };
        
        polls.unshift(newPoll);
        renderPolls();
        closeCreatePoll();
        
        // Switch to polls tab
        switchTab('polls');
        
    } catch (error) {
        console.error('Error creating poll:', error);
        alert('Failed to create poll');
    }
}

/**
 * Switch tabs
 */
function switchTab(tab) {
    currentTab = tab;
    
    // Update tab buttons
    document.querySelectorAll('.tab-btn').forEach(btn => btn.classList.remove('active'));
    event.target.closest('.tab-btn').classList.add('active');
    
    // Update section title
    const titles = {
        chat: 'Chat Room',
        polls: 'Polls',
        members: 'Members'
    };
    document.getElementById('sectionTitle').textContent = titles[tab];
    
    // Show/hide sections
    document.getElementById('chatSection').style.display = tab === 'chat' ? 'flex' : 'none';
    document.getElementById('pollsSection').classList.toggle('active', tab === 'polls');
    document.getElementById('membersSection').classList.toggle('active', tab === 'members');
    
    // Show/hide organizer controls
    const showControls = tab === 'polls' && isOrganizer;
    document.getElementById('organizerControls').style.display = showControls ? 'block' : 'none';
}

/**
 * Utility: Get time ago
 */
function getTimeAgo(date) {
    const seconds = Math.floor((new Date() - date) / 1000);
    
    if (seconds < 60) return 'Just now';
    if (seconds < 3600) return `${Math.floor(seconds / 60)}m ago`;
    if (seconds < 86400) return `${Math.floor(seconds / 3600)}h ago`;
    return `${Math.floor(seconds / 86400)}d ago`;
}

/**
 * Utility: Escape HTML
 */
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}
