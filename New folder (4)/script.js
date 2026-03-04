function showSection(sectionId) {
    document.querySelectorAll('.section').forEach(section => section.classList.add('hidden'));
    document.getElementById(sectionId).classList.remove('hidden');
    
    document.querySelectorAll('.w-full.text-left').forEach(button => {
        button.classList.remove('bg-blue-700');
    });
    const activeButton = document.querySelector(`button[onclick="showSection('${sectionId}')"]`);
    if (activeButton) {
        activeButton.classList.add('bg-blue-700');
    }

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

function fetchDashboardData() {
    fetch('app.php?resource=patients&action=count')
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                document.getElementById('total-patients').textContent = data.data.total_patients || 0;
            } else {
                console.error('Error fetching total patients:', data.message);
            }
        })
        .catch(error => console.error('Fetch error:', error));

    fetch('app.php?resource=appointments&action=countToday')
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                document.getElementById('appointments-today').textContent = data.data.appointments_today || 0;
            } else {
                console.error('Error fetching appointments today:', data.message);
            }
        })
        .catch(error => console.error('Fetch error:', error));

    fetch('app.php?resource=inventory&action=countLow')
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                document.getElementById('low-inventory').textContent = data.data.low_inventory || 0;
            } else {
                console.error('Error fetching low inventory:', data.message);
            }
        })
        .catch(error => console.error('Fetch error:', error));

    fetch('app.php?resource=admissions&action=countActive')
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                document.getElementById('active-admissions').textContent = data.data.active_admissions || 0;
            } else {
                console.error('Error fetching active admissions:', data.message);
            }
        })
        .catch(error => console.error('Fetch error:', error));

    fetch('app.php?resource=rooms&action=countAvailable')
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                document.getElementById('available-rooms').textContent = data.data.available_rooms || 0;
            } else {
                console.error('Error fetching available rooms:', data.message);
            }
        })
        .catch(error => console.error('Fetch error:', error));
}

function fetchDepartments() {
    fetch('app.php?resource=departments&action=list')
        .then(response => response.json())
        .then(data => {
            if (data.success) {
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
            } else {
                console.error('Error fetching departments:', data.message);
            }
        })
        .catch(error => console.error('Fetch error:', error));
}

function fetchDepartmentsForDoctors() {
    fetch('app.php?resource=departments&action=list')
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                const select = document.getElementById('doctor-department');
                select.innerHTML = '<option value="">Select Department</option>';
                data.data.forEach(dept => {
                    select.innerHTML += `<option value="${dept.department_id}">${dept.department_name}</option>`;
                });
            } else {
                console.error('Error fetching departments for doctors:', data.message);
            }
        })
        .catch(error => console.error('Fetch error:', error));
}

function fetchDoctors() {
    fetch('app.php?resource=doctors&action=list')
        .then(response => response.json())
        .then(data => {
            if (data.success) {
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
            } else {
                console.error('Error fetching doctors:', data.message);
            }
        })
        .catch(error => console.error('Fetch error:', error));
}

function fetchPatients() {
    fetch('app.php?resource=patients&action=list')
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                const tbody = document.querySelector('#patient-table tbody');
                tbody.innerHTML = '';
                data.data.forEach(patient => {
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
            } else {
                console.error('Error fetching patients:', data.message);
            }
        })
        .catch(error => console.error('Fetch error:', error));
}

function fetchAppointments() {
    fetch('app.php?resource=appointments&action=list')
        .then(response => response.json())
        .then(data => {
            if (data.success) {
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
            } else {
                console.error('Error fetching appointments:', data.message);
            }
        })
        .catch(error => console.error('Fetch error:', error));
}

function fetchMedicalRecords() {
    fetch('app.php?resource=medical_records&action=list')
        .then(response => response.json())
        .then(data => {
            if (data.success) {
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
            } else {
                console.error('Error fetching medical records:', data.message);
            }
        })
        .catch(error => console.error('Fetch error:', error));
}

function fetchBilling() {
    fetch('app.php?resource=billing&action=list')
        .then(response => response.json())
        .then(data => {
            if (data.success) {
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
            } else {
                console.error('Error fetching billing:', data.message);
            }
        })
        .catch(error => console.error('Fetch error:', error));
}

function fetchInventory() {
    fetch('app.php?resource=inventory&action=list')
        .then(response => response.json())
        .then(data => {
            if (data.success) {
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
            } else {
                console.error('Error fetching inventory:', data.message);
            }
        })
        .catch(error => console.error('Fetch error:', error));
}

function fetchStaff() {
    fetch('app.php?resource=staff&action=list')
        .then(response => response.json())
        .then(data => {
            if (data.success) {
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
            } else {
                console.error('Error fetching staff:', data.message);
            }
        })
        .catch(error => console.error('Fetch error:', error));
}

function fetchRooms() {
    fetch('app.php?resource=rooms&action=list')
        .then(response => response.json())
        .then(data => {
            if (data.success) {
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
            } else {
                console.error('Error fetching rooms:', data.message);
            }
        })
        .catch(error => console.error('Fetch error:', error));
}

function fetchAdmissions() {
    fetch('app.php?resource=admissions&action=list')
        .then(response => response.json())
        .then(data => {
            if (data.success) {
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
            } else {
                console.error('Error fetching admissions:', data.message);
            }
        })
        .catch(error => console.error('Fetch error:', error));
}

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

    fetch('app.php?resource=patients&action=add', {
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
                console.error('Error adding patient:', data.message);
                alert('Error adding patient: ' + data.message);
            }
        })
        .catch(error => {
            console.error('Fetch error:', error);
            alert('Error adding patient: Network error');
        });
}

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

    fetch('app.php?resource=doctors&action=add', {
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
                console.error('Error adding doctor:', data.message);
                alert('Error adding doctor: ' + data.message);
            }
        })
        .catch(error => {
            console.error('Fetch error:', error);
            alert('Error adding doctor: Network error');
        });
}

document.addEventListener('DOMContentLoaded', () => {
    showSection('dashboard');
});