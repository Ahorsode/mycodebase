document.getElementById('studentForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const formData = {
        student_name: document.getElementById('student_name').value,
        email: document.getElementById('email').value,
        phone: document.getElementById('phone').value,
        course: document.getElementById('course').value
    };

    try {
        const response = await fetch('/api/students', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(formData)
        });

        const result = await response.json();
        document.getElementById('formMessage').textContent = result.message;
        document.getElementById('studentForm').reset();
    } catch (error) {
        document.getElementById('formMessage').textContent = 'Error submitting form';
        document.getElementById('formMessage').style.color = 'red';
    }
});

document.getElementById('viewStudentsBtn').addEventListener('click', async () => {
    try {
        const response = await fetch('/api/students');
        const students = await response.json();
        
        const tableBody = document.getElementById('studentsTableBody');
        tableBody.innerHTML = '';
        
        students.forEach(student => {
            const row = document.createElement('tr');
            row.innerHTML = `
                <td>${student.id}</td>
                <td>${student.student_name}</td>
                <td>${student.email}</td>
                <td>${student.phone || ''}</td>
                <td>${student.course || ''}</td>
                <td>${new Date(student.submission_date).toLocaleString()}</td>
            `;
            tableBody.appendChild(row);
        });
        
        document.getElementById('studentsTable').style.display = 'table';
    } catch (error) {
        console.error('Error fetching students:', error);
    }
});