// Show specific section
function showSection(sectionId) {
    document.querySelectorAll('.section').forEach(section => section.classList.add('hidden'));
    document.getElementById(sectionId).classList.remove('hidden');
    
    // Fix button highlighting
    document.querySelectorAll('.w-full.text-left').forEach(button => {
        button.classList.remove('bg-blue-700');
    });
    const activeButton = document.querySelector(`button[onclick="showSection('${sectionId}')"]`);
    if (activeButton) {
        activeButton.classList.add('bg-blue-700');
    }

    // Load data for the selected section
    try {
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
    } catch (error) {
        console.error('Error loading section:', error);
        alert('Failed to load section data. Please try again.');
    }
}

// Fetch dashboard data
function fetchDashboardData() {
    Promise.all([
        fetch('/api/patients/count')
            .then(response => response.json())
            .then(data => {
                if (!data.success) throw new Error(data.message);
                document.getElementById('total-patients').textContent = data.data.total_patients || 0;
            }),
        fetch('/api/appointments/countToday')
            .then(response => response.json())
            .then(data => {
                if (!data.success) throw new Error(data.message);
                document.getElementById('appointments-today').textContent = data.data.appointments_today || 0;
            }),
        fetch('/api/inventory/countLow')
            .then(response => response.json())
            .then(data => {
                if (!data.success) throw new Error(data.message);
                document.getElementById('low-inventory').textContent = data.data.low_inventory || 0;
            }),
        fetch('/api/admissions/countActive')
            .then(response => response.json())
            .then(data => {
                if (!data.success) throw new Error(data.message);
                document.getElementById('active-admissions').textContent = data.data.active_admissions || 0;
            }),
        fetch('/api/rooms/countAvailable')
            .then(response => response.json())
            .then(data => {
                if (!data.success) throw new Error(data.message);
                document.getElementById('available-rooms').textContent = data.data.available_rooms || 0;
            })
    ]).catch(error => {
        console.error('Error fetching dashboard data:', error);
        alert('Failed to load dashboard data: ' + error.message);
    });
}

// Fetch departments
function fetchDepartments() {
    fetch('/api/departments/list')
        .then(response => response.json())
        .then(data => {
            if (!data.success) throw new Error(data.message);
            const tbody = document.querySelector('#department-table tbody');
            tbody.innerHTML = '';
            data.data.forEach(dept => {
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
        })
        .catch(error => {
            console.error('Error fetching departments:', error);
            alert('Failed to load departments: ' + error.message);
        });
}

// Fetch departments for doctor form dropdown
function fetchDepartmentsForDoctors() {
    fetch('/api/departments/list')
        .then(response => response.json())
        .then(data => {
            if (!data.success) throw new Error(data.message);
            const select = document.getElementById('doctor-department');
            select.innerHTML = '<option value="">Select Department</option>';
            data.data.forEach(dept => {
                select.innerHTML += `<option value="${dept.department_id}">${dept.department_name}</option>`;
            });
        })
        .catch(error => {
            console.error('Error fetching departments for doctors:', error);
            alert('Failed to load departments for doctor form: ' + error.message);
        });
}

// Fetch doctors
function fetchDoctors() {
    fetch('/api/doctors/list')
        .then(response => response.json())
        .then(data => {
            if (!data.success) throw new Error(data.message);
            const tbody = document.querySelector('#doctor-table tbody');
            tbody.innerHTML = '';
            data.data.forEach(doctor => {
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
        })
        .catch(error => {
            console.error('Error fetching doctors:', error);
            alert('Failed to load doctors: ' + error.message);
        });
}

// Fetch patients
function fetchPatients() {
    fetch('/api/patients/list')
        .then(response => response.json())
        .then(data => {
            if (!data.success) throw new Error(data.message);
            const tbody = document.querySelector('#patient-table tbody');
            tbody.innerHTML = '';
            data.data.forEach(patient => {
                const row = `
                    <tr>
                        <td class="border p-2">${patient.patient_id}</td>
                        <td class="border p-2">${patient.first_name} ${patient.last_name || ''}</td>
                        <td class="border p-2">${patient.date_of_birth}</td>
                        <td class="border p-2">${patient.gender}</td>
                        <td class="border p-2">${patient.email || ''}</td>
                        <td class="border p-2">${patient.phone || ''}</td>
                        <td class="border p-2">${patient.blood_group || ''}</td>
                    </tr>
                `;
                tbody.innerHTML += row;
            });
        })
        .catch(error => {
            console.error('Error fetching patients:', error);
            alert('Failed to load patients: ' + error.message);
        });
}

// Fetch appointments
function fetchAppointments() {
    fetch('/api/appointments/list')
        .then(response => response.json())
        .then(data => {
            if (!data.success) throw new Error(data.message);
            const tbody = document.querySelector('#appointment-table tbody');
            tbody.innerHTML = '';
            data.data.forEach(appointment => {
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
        })
        .catch(error => {
            console.error('Error fetching appointments:', error);
            alert('Failed to load appointments: ' + error.message);
        });
}

// Fetch medical records
function fetchMedicalRecords() {
    fetch('/api/medical_records/list')
        .then(response => response.json())
        .then(data => {
            if (!data.success) throw new Error(data.message);
            const tbody = document.querySelector('#medical-record-table tbody');
            tbody.innerHTML = '';
            data.data.forEach(record => {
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
        })
        .catch(error => {
            console.error('Error fetching medical records:', error);
            alert('Failed to load medical records: ' + error.message);
        });
}

// Fetch billing
function fetchBilling() {
    fetch('/api/billing/list')
        .then(response => response.json())
        .then(data => {
            if (!data.success) throw new Error(data.message);
            const tbody = document.querySelector('#billing-table tbody');
            tbody.innerHTML = '';
            data.data.forEach(bill => {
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
        })
        .catch(error => {
            console.error('Error fetching billing:', error);
            alert('Failed to load billing data: ' + error.message);
        });
}

// Fetch inventory
function fetchInventory() {
    fetch('/api/inventory/list')
        .then(response => response.json())
        .then(data => {
            if (!data.success) throw new Error(data.message);
            const tbody = document.querySelector('#inventory-table tbody');
            tbody.innerHTML = '';
            data.data.forEach(item => {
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
        })
        .catch(error => {
            console.error('Error fetching inventory:', error);
            alert('Failed to load inventory: ' + error.message);
        });
}

// Fetch staff
function fetchStaff() {
    fetch('/api/staff/list')
        .then(response => response.json())
        .then(data => {
            if (!data.success) throw new Error(data.message);
            const tbody = document.querySelector('#staff-table tbody');
            tbody.innerHTML = '';
            data.data.forEach(staff => {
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
        })
        .catch(error => {
            console.error('Error fetching staff:', error);
            alert('Failed to load staff: ' + error.message);
        });
}

// Fetch rooms
function fetchRooms() {
    fetch('/api/rooms/list')
        .then(response => response.json())
        .then(data => {
            if (!data.success) throw new Error(data.message);
            const tbody = document.querySelector('#room-table tbody');
            tbody.innerHTML = '';
            data.data.forEach(room => {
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
        })
        .catch(error => {
            console.error('Error fetching rooms:', error);
            alert('Failed to load rooms: ' + error.message);
        });
}

// Fetch admissions
function fetchAdmissions() {
    fetch('/api/admissions/list')
        .then(response => response.json())
        .then(data => {
            if (!data.success) throw new Error(data.message);
            const tbody = document.querySelector('#admission-table tbody');
            tbody.innerHTML = '';
            data.data.forEach(admission => {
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
        })
        .catch(error => {
            console.error('Error fetching admissions:', error);
            alert('Failed to load admissions: ' + error.message);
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

    fetch('/api/patients/add', {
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
                throw new Error(data.message || 'Unknown error');
            }
        })
        .catch(error => {
            console.error('Error adding patient:', error);
            alert('Error adding patient: ' + error.message);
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

    fetch('/api/doctors/add', {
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
                throw new Error(data.message || 'Unknown error');
            }
        })
        .catch(error => {
            console.error('Error adding doctor:', error);
            alert('Error adding doctor: ' + error.message);
        });
}

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    showSection('dashboard');
});