document.getElementById('studentForm').addEventListener('submit', async (e) => {
    e.preventDefault();

    const student = {
        firstName: document.getElementById('firstName').value,
        lastName: document.getElementById('lastName').value,
        dateOfBirth: document.getElementById('dateOfBirth').value,
        email: document.getElementById('email').value,
        phoneNumber: document.getElementById('phoneNumber').value || null
    };

    try {
        const response = await fetch('http://localhost:5000/api/students', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(student)
        });

        const message = document.getElementById('message');
        if (response.ok) {
            message.textContent = 'Student data submitted successfully!';
            message.style.color = 'green';
            document.getElementById('studentForm').reset();
        } else {
            const error = await response.json();
            message.textContent = error.message || 'Failed to submit student data.';
            message.style.color = 'red';
        }
    } catch (error) {
        document.getElementById('message').textContent = 'Error: Could not connect to the server.';
        document.getElementById('message').style.color = 'red';
    }
});