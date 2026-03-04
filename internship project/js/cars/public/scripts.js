async function fetchVehicles(query = '', type = '') {
    try {
        const response = await fetch(`api/vehicles.php?query=${query}&type=${type}`);
        const vehicles = await response.json();
        displayVehicles(vehicles);
    } catch (error) {
        alert('Error fetching vehicles: ' + error.message);
    }
}

function displayVehicles(vehicles) {
    const vehicleList = document.getElementById('vehicleList');
    if (!vehicleList) return;
    vehicleList.innerHTML = '';
    vehicles.forEach(vehicle => {
        const card = document.createElement('div');
        card.className = 'vehicle-card';
        card.innerHTML = `
            <img src="${vehicle.image}" alt="${vehicle.name}">
            <h3>${vehicle.name}</h3>
            <p>Type: ${vehicle.type}</p>
            <p>Status: ${vehicle.available ? 'Available' : 'Unavailable'}</p>
            ${vehicle.available ? `<button onclick="window.location.href='booking.html?vehicleId=${vehicle.id}'">Book Now</button>` : ''}
        `;
        vehicleList.appendChild(card);
    });
}

function searchVehicles() {
    const query = document.getElementById('searchQuery')?.value || '';
    const type = document.getElementById('filterType')?.value || '';
    fetchVehicles(query, type);
}

// Initialize
if (document.getElementById('vehicleList')) {
    fetchVehicles();
}

// Booking page
async function submitBooking() {
    const urlParams = new URLSearchParams(window.location.search);
    const vehicleId = urlParams.get('vehicleId');
    const userName = document.getElementById('userName')?.value;
    const userEmail = document.getElementById('userEmail')?.value;
    const bookingDate = document.getElementById('bookingDate')?.value;
    const promoCode = document.getElementById('promoCode')?.value;

    if (!vehicleId || !userName || !userEmail || !bookingDate) {
        alert('Please fill all required fields');
        return;
    }

    try {
        const response = await fetch('api/book.php', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ vehicleId, userName, userEmail, bookingDate, promoCode })
        });
        const result = await response.json();
        if (result.success) {
            alert(`Booking successful! Ticket ID: ${result.ticketId}`);
            window.location.href = 'profile.html';
        } else {
            alert('Booking failed: ' + result.message);
        }
    } catch (error) {
        alert('Error: ' + error.message);
    }
}

// Profile page
async function loadProfile() {
    const userEmail = localStorage.getItem('userEmail') || prompt('Enter your email to view profile');
    if (!userEmail) return;
    localStorage.setItem('userEmail', userEmail);
    try {
        const response = await fetch(`api/user.php?email=${userEmail}`);
        const profile = await response.json();
        const profileDiv = document.getElementById('profileInfo');
        if (profileDiv) {
            profileDiv.innerHTML = `
                <h3>${profile.name}'s Profile</h3>
                <p>Email: ${profile.email}</p>
                <h4>Booking History</h4>
                <ul>${profile.bookings.map(b => `<li>Ticket ${b.id}: ${b.vehicle_name} on ${b.booking_date}</li>`).join('')}</ul>
            `;
        }
    } catch (error) {
        alert('Error loading profile: ' + error.message);
    }
}

// Reviews page
async function submitReview() {
    const vehicleId = document.getElementById('reviewVehicleId')?.value;
    const rating = document.getElementById('rating')?.value;
    const comment = document.getElementById('comment')?.value;
    const userEmail = localStorage.getItem('userEmail');

    if (!vehicleId || !rating || !comment || !userEmail) {
        alert('Please fill all review fields');
        return;
    }

    try {
        const response = await fetch('api/reviews.php', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ vehicleId, rating, comment, userEmail })
        });
        const result = await response.json();
        if (result.success) {
            alert('Review submitted!');
            loadReviews();
        } else {
            alert('Review submission failed: ' + result.message);
        }
    } catch (error) {
        alert('Error: ' + error.message);
    }
}

async function loadReviews() {
    try {
        const response = await fetch('api/reviews.php');
        const reviews = await response.json();
        const reviewList = document.getElementById('reviewList');
        if (reviewList) {
            reviewList.innerHTML = reviews.map(r => `
                <div>
                    <h4>${r.vehicle_name}</h4>
                    <p>Rating: ${r.rating}/5</p>
                    <p>${r.comment}</p>
                    <p>By: ${r.user_email}</p>
                </div>
            `).join('');
        }
    } catch (error) {
        alert('Error loading reviews: ' + error.message);
    }
}

// Support page
async function submitSupportRequest() {
    const issue = document.getElementById('issue')?.value;
    const userEmail = localStorage.getItem('userEmail');

    if (!issue || !userEmail) {
        alert('Please provide an issue description');
        return;
    }

    try {
        const response = await fetch('api/support.php', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ issue, userEmail })
        });
        const result = await response.json();
        if (result.success) {
            alert('Support request submitted!');
        } else {
            alert('Submission failed: ' + result.message);
        }
    } catch (error) {
        alert('Error: ' + error.message);
    }
}

// Vehicle inspection
async function submitInspection() {
    const vehicleId = document.getElementById('inspectionVehicleId')?.value;
    const damageReport = document.getElementById('damageReport')?.value;
    const userEmail = localStorage.getItem('userEmail');

    if (!vehicleId || !damageReport || !userEmail) {
        alert('Please fill all inspection fields');
        return;
    }

    try {
        const response = await fetch('api/inspection.php', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ vehicleId, damageReport, userEmail })
        });
        const result = await response.json();
        if (result.success) {
            alert('Inspection report submitted!');
        } else {
            alert('Submission failed: ' + result.message);
        }
    } catch (error) {
        alert('Error: ' + error.message);
    }
}

// Initialize pages
if (document.getElementById('profileInfo')) loadProfile();
if (document.getElementById('reviewList')) loadReviews();