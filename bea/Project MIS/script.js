// Show specific section
function showSection(sectionId) {
    document.querySelectorAll('.section').forEach(section => section.classList.add('hidden'));
    document.getElementById(sectionId).classList.remove('hidden');
    document.querySelectorAll('.w-full.text-left').forEach(button => button.classList.remove('active'));
    document.querySelector(`button[onclick="showSection('${sectionId}')"]`).classList.add('active');

    if (sectionId === 'dashboard') fetchDashboardData();
    if (sectionId === 'departments') fetchDepartments();
    if (sectionId === 'doctors') { fetchDoctors(); fetchDepartmentsForDoctors(); }
    if (sectionId === 'patients') fetchPatients();
    if (sectionId === 'appointments') fetchAppointments();
    if (sectionId === 'medical_records') fetchMedicalRecords();
    if (sectionId === 'billing') fetchBilling();
    if (sectionId === 'inventory') fetchInventory();
    if (sectionId === 'staff') fetchStaff();
    if (sectionId === 'rooms') fetchRooms();
    if (sectionId === 'admissions') fetchAdmissions();
}

// Fetch dashboard data
function fetchDashboardData() {
    fetch('php/patients.php?action=count')
        .then(response => response.json())
        .then(data => document.getElementById('total-patients').textContent = data.total_patients || 0);
    fetch('php/appointments.php?action=countToday')
        .then(response => response.json())
        .then(data => document.getElementById('appointments-today').textContent = data.appointments_today || 0);
    fetch('php/inventory.php?action=countLow')
        .then(response => response.json())
        .then(data => document.getElementById('low-inventory').textContent = data.low_inventory || 0);
    fetch('php/admissions.php?action=countActive')
        .then(response => response.json())
        .then(data => document.getElementById('active-admissions').textContent = data.active_admissions || 0);
    fetch('php/rooms.php?action=countAvailable')
        .then(response => response.json())
        .then(data => document.getElementById('available-rooms').textContent = data.available_rooms || 0);
}

// Fetch departments
function fetchDepartments() {
    fetch('php/departments.php?action=list')
        .then(response => response.json())
        .then(data => {
            const tbody = document.querySelector('#department-table tbody');
            tbody.innerHTML = '';
            data.forEach(dept => {
                const row = `
                    <tr>
                        <td class="border p-2">${dept.department_id}</td>
                        <td class="border p-2">${dept.department_name}</td>
                        <td class="border p-2">${dept.head_doctor_name || 'N/A'}</td>
                        <td class="border p-2">${dept.description || ''}</td>
                    </tr>
                `;
                tbody.innerHTML += row;
            });
        });
}

// Fetch departments for doctor form dropdown
function fetchDepartmentsForDoctors() {
    fetch('php/departments.php?action=list')
        .then(response => response.json())
        .then(data => {
            const select = document.getElementById('doctor-department');
            select.innerHTML = '<option value="">Select Department</option>';
            data.forEach(dept => {
                select.innerHTML += `<option value="${dept.department_id}">${dept.department_name}</option>`;
            });
        });
}

// Fetch doctors
function fetchDoctors() {
    fetch('php/doctors.php?action=list')
        .then(response => response.json())
        .then(data => {
            const tbody = document.querySelector('#doctor-table tbody');
            tbody.innerHTML = '';
            data.forEach(doctor => {
                const row = `
                    <tr>
                        <td class="border p-2">${doctor.doctor_id}</td>
                        <td class="border p-2">${doctor.first_name} ${doctor.last_name}</td>
                        <td class="border p-2">${doctor.specialty || ''}</td>
                        <td class="border p-2">${doctor.department_name || 'N/A'}</td>
                        <td class="border p-2">${doctor.email}</td>
                        <td class="border p-2">${doctor.phone || ''}</td>
                    </tr>
                `;
                tbody.innerHTML += row;
            });
        });
}

// Fetch patients
function fetchPatients() {
    fetch('php/patients.php?action=list')
        .then(response => response.json())
        .then(data => {
            const tbody = document.querySelector('#patient-table tbody');
            tbody.innerHTML = '';
            data.forEach(patient => {
                const row = `
                    <tr>
                        <td class="border p-2">${patient.patient_id}</td>
                        <td class="border p-2">${patient.first_name} ${patient.last_name}</td>
                        <td class="border p-2">${patient.date_of_birth}</td>
                        <td class="border p-2">${patient.gender}</td>
                        <td class="border p-2">${patient.email || ''}</td>
                        <td class="border p-2">${patient.phone || ''}</td>
                        <td class="border p-2">${patient.blood_group || ''}</td>
                    </tr>
                `;
                tbody.innerHTML += row;
            });
        });
}

// Fetch appointments
function fetchAppointments() {
    fetch('php/appointments.php?action=list')
        .then(response => response.json())
        .then(data => {
            const tbody = document.querySelector('#appointment-table tbody');
            tbody.innerHTML = '';
            data.forEach(appointment => {
                const row = `
                    <tr>
                        <td class="border p-2">${appointment.appointment_id}</td>
                        <td class="border p-2">${appointment.patient_name}</td>
                        <td class="border p-2">${appointment.doctor_name}</td>
                        <td class="border p-2">${appointment.department_name}</td>
                        <td class="border p-2">${appointment.appointment_date}</td>
                        <td class="border p-2">${appointment.status}</td>
                        <td class="border p-2">${appointment.reason || ''}</td>
                    </tr>
                `;
                tbody.innerHTML += row;
            });
        });
}

// Fetch medical records
function fetchMedicalRecords() {
    fetch('php/medical_records.php?action=list')
        .then(response => response.json())
        .then(data => {
            const tbody = document.querySelector('#medical-record-table tbody');
            tbody.innerHTML = '';
            data.forEach(record => {
                const row = `
                    <tr>
                        <td class="border p-2">${record.record_id}</td>
                        <td class="border p-2">${record.patient_name}</td>
                        <td class="border p-2">${record.doctor_name}</td>
                        <td class="border p-2">${record.visit_date}</td>
                        <td class="border p-2">${record.diagnosis || ''}</td>
                    </tr>
                `;
                tbody.innerHTML += row;
            });
        });
}

// Fetch billing
function fetchBilling() {
    fetch('php/billing.php?action=list')
        .then(response => response.json())
        .then(data => {
            const tbody = document.querySelector('#billing-table tbody');
            tbody.innerHTML = '';
            data.forEach(bill => {
                const row = `
                    <tr>
                        <td class="border p-2">${bill.bill_id}</td>
                        <td class="border p-2">${bill.patient_name}</td>
                        <td class="border p-2">${bill.total_amount}</td>
                        <td class="border p-2">${bill.payment_status}</td>
                        <td class="border p-2">${bill.bill_date}</td>
                    </tr>
                `;
                tbody.innerHTML += row;
            });
        });
}

// Fetch inventory
function fetchInventory() {
    fetch('php/inventory.php?action=list')
        .then(response => response.json())
        .then(data => {
            const tbody = document.querySelector('#inventory-table tbody');
            tbody.innerHTML = '';
            data.forEach(item => {
                const row = `
                    <tr>
                        <td class="border p-2">${item.item_id}</td>
                        <td class="border p-2">${item.item_name}</td>
                        <td class="border p-2">${item.item_type}</td>
                        <td class="border p-2">${item.quantity}</td>
                        <td class="border p-2">${item.unit_price}</td>
                        <td class="border p-2">${item.expiry_date || 'N/A'}</td>
                    </tr>
                `;
                tbody.innerHTML += row;
            });
        });
}

// Fetch staff
function fetchStaff() {
    fetch('php/staff.php?action=list')
        .then(response => response.json())
        .then(data => {
            const tbody = document.querySelector('#staff-table tbody');
            tbody.innerHTML = '';
            data.forEach(staff => {
                const row = `
                    <tr>
                        <td class="border p-2">${staff.staff_id}</td>
                        <td class="border p-2">${staff.first_name} ${staff.last_name}</td>
                        <td class="border p-2">${staff.role}</td>
                        <td class="border p-2">${staff.email}</td>
                        <td class="border p-2">${staff.phone || ''}</td>
                    </tr>
                `;
                tbody.innerHTML += row;
            });
        });
}

// Fetch rooms
function fetchRooms() {
    fetch('php/rooms.php?action=list')
        .then(response => response.json())
        .then(data => {
            const tbody = document.querySelector('#room-table tbody');
            tbody.innerHTML = '';
            data.forEach(room => {
                const row = `
                    <tr>
                        <td class="border p-2">${room.room_id}</td>
                        <td class="border p-2">${room.room_number}</td>
                        <td class="border p-2">${room.room_type}</td>
                        <td class="border p-2">${room.department_name || 'N/A'}</td>
                        <td class="border p-2">${room.status}</td>
                    </tr>
                `;
                tbody.innerHTML += row;
            });
        });
}

// Fetch admissions
function fetchAdmissions() {
    fetch('php/admissions.php?action=list')
        .then(response => response.json())
        .then(data => {
            const tbody = document.querySelector('#admission-table tbody');
            tbody.innerHTML = '';
            data.forEach(admission => {
                const row = `
                    <tr>
                        <td class="border p-2">${admission.admission_id}</td>
                        <td class="border p-2">${admission.patient_name}</td>
                        <td class="border p-2">${admission.room_number}</td>
                        <td class="border p-2">${admission.doctor_name}</td>
                        <td class="border p-2">${admission.admission_date}</td>
                        <td class="border p-2">${admission.discharge_date || 'N/A'}</td>
                    </tr>
                `;
                tbody.innerHTML += row;
            });
        });
}

// Add new patient
function addPatient() {
    const patient = {
        first_name: document.getElementById('patient-first-name').value.trim(),
        last_name: document.getElementById('patient-last-name').value.trim(),
        date_of_birth: document.getElementById('patient-dob').value,
        gender: document.getElementById('patient-gender').value,
        email: document.getElementById('patient-email').value.trim(),
        phone: document.getElementById('patient-phone').value.trim(),
        address: document.getElementById('patient-address').value.trim(),
        blood_group: document.getElementById('patient-blood-group').value,
        emergency_contact: document.getElementById('patient-emergency-contact').value.trim()
    };

    if (!patient.first_name || !patient.date_of_birth || !patient.gender) {
        alert('Please fill all required fields (First Name, DOB, Gender)');
        return;
    }

    fetch('php/patients.php?action=add', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(patient)
    })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                alert('Patient added successfully');
                document.querySelectorAll('#patients input, #patients select').forEach(input => input.value = '');
                fetchPatients();
            } else {
                alert('Error adding patient: ' + data.message);
            }
        });
}

// Add new doctor
function addDoctor() {
    const doctor = {
        first_name: document.getElementById('doctor-first-name').value.trim(),
        last_name: document.getElementById('doctor-last-name').value.trim(),
        email: document.getElementById('doctor-email').value.trim(),
        phone: document.getElementById('doctor-phone').value.trim(),
        specialty: document.getElementById('doctor-specialty').value.trim(),
        department_id: document.getElementById('doctor-department').value
    };

    if (!doctor.first_name || !doctor.last_name || !doctor.email) {
        alert('Please fill all required fields (First Name, Last Name, Email)');
        return;
    }

    fetch('php/doctors.php?action=add', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(doctor)
    })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                alert('Doctor added successfully');
                document.querySelectorAll('#doctors input, #doctors select').forEach(input => input.value = '');
                fetchDoctors();
            } else {
                alert('Error adding doctor: ' + data.message);
            }
        });
}

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    showSection('dashboard');
});