document.addEventListener('DOMContentLoaded', function() {
    const navLinks = document.querySelectorAll('.nav-link');
    const tabContents = document.querySelectorAll('.tab-content');

    navLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            navLinks.forEach(nav => nav.classList.remove('active'));
            this.classList.add('active');
            tabContents.forEach(content => content.classList.remove('active'));
            const targetSection = this.getAttribute('data-section');
            document.getElementById(targetSection).classList.add('active');
        });
    });

    // Load initial data
    loadDashboardData();
    loadPrograms();
    loadSchools();
    loadDonations();
    loadVolunteers();
    loadProjects();
    loadLivesChanged();
    loadImpactStats();
    loadInquiries();
});

// Modal handling
function openModal(modalId, data) {
    const modal = document.getElementById(modalId);
    const form = modal.querySelector('form');
    for (const key in data) {
        const input = form.querySelector(`[name="${key}"]`);
        if (input) input.value = data[key] || '';
    }
    modal.style.display = 'flex';
    if (modalId === 'edit-lives-changed-modal' || modalId === 'add-lives-changed-form') {
        populateDropdowns(modalId === 'edit-lives-changed-modal' ? 'edit' : 'add');
    }
}

function closeModal(modalId) {
    document.getElementById(modalId).style.display = 'none';
}

// Populate dropdowns for lives_changed
async function populateDropdowns(mode = 'add') {
    try {
        const programResponse = await fetch('admin.php?action=get_programs_for_dropdown', {
            method: 'GET',
            headers: { 'Content-Type': 'application/json' }
        });
        const programs = await programResponse.json();
        const projectResponse = await fetch('admin.php?action=get_projects_for_dropdown', {
            method: 'GET',
            headers: { 'Content-Type': 'application/json' }
        });
        const projects = await projectResponse.json();

        const programSelect = document.getElementById(mode === 'edit' ? 'edit-lives-changed-program-id' : 'lives-changed-program-id');
        const projectSelect = document.getElementById(mode === 'edit' ? 'edit-lives-changed-project-id' : 'lives-changed-project-id');

        programSelect.innerHTML = '<option value="">Select Program</option>' + programs.map(p => `<option value="${p.id}">${p.name}</option>`).join('');
        projectSelect.innerHTML = '<option value="">Select Project</option>' + projects.map(p => `<option value="${p.id}">${p.title}</option>`).join('');
    } catch (error) {
        showAlert('Error loading dropdowns!', 'error');
    }
}

// Dashboard data loading
async function loadDashboardData() {
    try {
        const response = await fetch('admin.php?action=get_dashboard', {
            method: 'GET',
            headers: { 'Content-Type': 'application/json' }
        });
        const data = await response.json();
        document.getElementById('total-donations').textContent = data.total_donations || 0;
        document.getElementById('active-volunteers').textContent = data.active_volunteers || 0;
        document.getElementById('open-inquiries').textContent = data.open_inquiries || 0;
        document.getElementById('active-programs').textContent = data.active_programs || 0;
        document.getElementById('schools-supported').textContent = data.schools_supported || 0;
        document.getElementById('active-projects').textContent = data.active_projects || 0;
        document.getElementById('lives-changed').textContent = data.lives_changed || 0;
    } catch (error) {
        showAlert('Error loading dashboard data!', 'error');
    }
}

// Programs
document.getElementById('add-program-form').addEventListener('submit', async function(e) {
    e.preventDefault();
    const formData = new FormData(this);
    const program = {
        name: formData.get('name'),
        description: formData.get('description'),
        image_url: formData.get('image_url')
    };
    try {
        const response = await fetch('admin.php?action=add_program', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(program)
        });
        const result = await response.json();
        if (result.success) {
            this.reset();
            loadPrograms();
            loadDashboardData();
            showAlert('Program added successfully!', 'success');
        } else {
            showAlert('Error adding program!', 'error');
        }
    } catch (error) {
        showAlert('Error adding program!', 'error');
    }
});

document.getElementById('edit-program-form').addEventListener('submit', async function(e) {
    e.preventDefault();
    const formData = new FormData(this);
    const program = {
        id: formData.get('id'),
        name: formData.get('name'),
        description: formData.get('description'),
        image_url: formData.get('image_url')
    };
    try {
        const response = await fetch('admin.php?action=update_program', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(program)
        });
        const result = await response.json();
        if (result.success) {
            closeModal('edit-program-modal');
            loadPrograms();
            showAlert('Program updated successfully!', 'success');
        } else {
            showAlert('Error updating program!', 'error');
        }
    } catch (error) {
        showAlert('Error updating program!', 'error');
    }
});

async function loadPrograms() {
    try {
        const response = await fetch('admin.php?action=get_programs', {
            method: 'GET',
            headers: { 'Content-Type': 'application/json' }
        });
        const programs = await response.json();
        const tbody = document.querySelector('#program-table tbody');
        tbody.innerHTML = '';
        programs.forEach(program => {
            const row = tbody.insertRow();
            row.innerHTML = `
                <td>${program.id}</td>
                <td>${program.name}</td>
                <td>${program.description ? program.description.substring(0, 50) + '...' : ''}</td>
                <td>${program.image_url || 'N/A'}</td>
                <td>${program.updated_at}</td>
                <td>
                    <button class="btn btn-primary btn-sm" onclick='openModal("edit-program-modal", ${JSON.stringify(program)})'>
                        <i class="fas fa-edit"></i>
                    </button>
                    <button class="btn btn-danger btn-sm" onclick="deleteProgram(${program.id})">
                        <i class="fas fa-trash"></i>
                    </button>
                </td>
            `;
        });
    } catch (error) {
        showAlert('Error loading programs!', 'error');
    }
}

async function deleteProgram(id) {
    if (confirm('Are you sure you want to delete this program?')) {
        try {
            const response = await fetch('admin.php?action=delete_program', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ id })
            });
            const result = await response.json();
            if (result.success) {
                loadPrograms();
                loadDashboardData();
                showAlert('Program deleted successfully!', 'success');
            } else {
                showAlert('Error deleting program!', 'error');
            }
        } catch (error) {
            showAlert('Error deleting program!', 'error');
        }
    }
}

// Schools Supported
document.getElementById('add-school-form').addEventListener('submit', async function(e) {
    e.preventDefault();
    const formData = new FormData(this);
    const school = {
        school_name: formData.get('school_name'),
        location: formData.get('location'),
        supported_since: formData.get('supported_since'),
        support_details: formData.get('support_details'),
        student_count: formData.get('student_count')
    };
    try {
        const response = await fetch('admin.php?action=add_school', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(school)
        });
        const result = await response.json();
        if (result.success) {
            this.reset();
            loadSchools();
            loadDashboardData();
            showAlert('School added successfully!', 'success');
        } else {
            showAlert('Error adding school!', 'error');
        }
    } catch (error) {
        showAlert('Error adding school!', 'error');
    }
});

document.getElementById('edit-school-form').addEventListener('submit', async function(e) {
    e.preventDefault();
    const formData = new FormData(this);
    const school = {
        id: formData.get('id'),
        school_name: formData.get('school_name'),
        location: formData.get('location'),
        supported_since: formData.get('supported_since'),
        support_details: formData.get('support_details'),
        student_count: formData.get('student_count')
    };
    try {
        const response = await fetch('admin.php?action=update_school', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(school)
        });
        const result = await response.json();
        if (result.success) {
            closeModal('edit-school-modal');
            loadSchools();
            showAlert('School updated successfully!', 'success');
        } else {
            showAlert('Error updating school!', 'error');
        }
    } catch (error) {
        showAlert('Error updating school!', 'error');
    }
});

async function loadSchools() {
    try {
        const response = await fetch('admin.php?action=get_schools', {
            method: 'GET',
            headers: { 'Content-Type': 'application/json' }
        });
        const schools = await response.json();
        const tbody = document.querySelector('#school-table tbody');
        tbody.innerHTML = '';
        schools.forEach(school => {
            const row = tbody.insertRow();
            row.innerHTML = `
                <td>${school.id}</td>
                <td>${school.school_name}</td>
                <td>${school.location || 'N/A'}</td>
                <td>${school.supported_since || 'N/A'}</td>
                <td>${school.support_details ? school.support_details.substring(0, 50) + '...' : ''}</td>
                <td>${school.student_count || 'N/A'}</td>
                <td>
                    <button class="btn btn-primary btn-sm" onclick='openModal("edit-school-modal", ${JSON.stringify(school)})'>
                        <i class="fas fa-edit"></i>
                    </button>
                    <button class="btn btn-danger btn-sm" onclick="deleteSchool(${school.id})">
                        <i class="fas fa-trash"></i>
                    </button>
                </td>
            `;
        });
    } catch (error) {
        showAlert('Error loading schools!', 'error');
    }
}

async function deleteSchool(id) {
    if (confirm('Are you sure you want to delete this school?')) {
        try {
            const response = await fetch('admin.php?action=delete_school', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ id })
            });
            const result = await response.json();
            if (result.success) {
                loadSchools();
                loadDashboardData();
                showAlert('School deleted successfully!', 'success');
            } else {
                showAlert('Error deleting school!', 'error');
            }
        } catch (error) {
            showAlert('Error deleting school!', 'error');
        }
    }
}

// Donations
document.getElementById('add-donation-form').addEventListener('submit', async function(e) {
    e.preventDefault();
    const formData = new FormData(this);
    const donation = {
        donor_name: formData.get('donor_name'),
        donor_email: formData.get('donor_email'),
        amount: parseFloat(formData.get('amount')),
        designation: formData.get('designation')
    };
    try {
        const response = await fetch('admin.php?action=add_donation', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(donation)
        });
        const result = await response.json();
        if (result.success) {
            this.reset();
            loadDonations();
            loadDashboardData();
            showAlert('Donation added successfully!', 'success');
        } else {
            showAlert('Error adding donation!', 'error');
        }
    } catch (error) {
        showAlert('Error adding donation!', 'error');
    }
});

document.getElementById('edit-donation-form').addEventListener('submit', async function(e) {
    e.preventDefault();
    const formData = new FormData(this);
    const donation = {
        id: formData.get('id'),
        donor_name: formData.get('donor_name'),
        donor_email: formData.get('donor_email'),
        amount: parseFloat(formData.get('amount')),
        designation: formData.get('designation')
    };
    try {
        const response = await fetch('admin.php?action=update_donation', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(donation)
        });
        const result = await response.json();
        if (result.success) {
            closeModal('edit-donation-modal');
            loadDonations();
            showAlert('Donation updated successfully!', 'success');
        } else {
            showAlert('Error updating donation!', 'error');
        }
    } catch (error) {
        showAlert('Error updating donation!', 'error');
    }
});

async function loadDonations() {
    try {
        const response = await fetch('admin.php?action=get_donations', {
            method: 'GET',
            headers: { 'Content-Type': 'application/json' }
        });
        const donations = await response.json();
        const tbody = document.querySelector('#donation-table tbody');
        tbody.innerHTML = '';
        donations.forEach(donation => {
            const row = tbody.insertRow();
            row.innerHTML = `
                <td>${donation.id}</td>
                <td>${donation.donor_name}</td>
                <td>${donation.donor_email}</td>
                <td>$${parseFloat(donation.amount).toFixed(2)}</td>
                <td>${donation.designation || 'N/A'}</td>
                <td>${donation.created_at}</td>
                <td>
                    <button class="btn btn-primary btn-sm" onclick='openModal("edit-donation-modal", ${JSON.stringify(donation)})'>
                        <i class="fas fa-edit"></i>
                    </button>
                    <button class="btn btn-danger btn-sm" onclick="deleteDonation(${donation.id})">
                        <i class="fas fa-trash"></i>
                    </button>
                </td>
            `;
        });
    } catch (error) {
        showAlert('Error loading donations!', 'error');
    }
}

async function deleteDonation(id) {
    if (confirm('Are you sure you want to delete this donation?')) {
        try {
            const response = await fetch('admin.php?action=delete_donation', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ id })
            });
            const result = await response.json();
            if (result.success) {
                loadDonations();
                loadDashboardData();
                showAlert('Donation deleted successfully!', 'success');
            } else {
                showAlert('Error deleting donation!', 'error');
            }
        } catch (error) {
            showAlert('Error deleting donation!', 'error');
        }
    }
}

// Volunteers
document.getElementById('add-volunteer-form').addEventListener('submit', async function(e) {
    e.preventDefault();
    const formData = new FormData(this);
    const volunteer = {
        name: formData.get('name'),
        email: formData.get('email'),
        phone: formData.get('phone')
    };
    try {
        const response = await fetch('admin.php?action=add_volunteer', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(volunteer)
        });
        const result = await response.json();
        if (result.success) {
            this.reset();
            loadVolunteers();
            loadDashboardData();
            showAlert('Volunteer added successfully!', 'success');
        } else {
            showAlert('Error adding volunteer!', 'error');
        }
    } catch (error) {
        showAlert('Error adding volunteer!', 'error');
    }
});

document.getElementById('edit-volunteer-form').addEventListener('submit', async function(e) {
    e.preventDefault();
    const formData = new FormData(this);
    const volunteer = {
        id: formData.get('id'),
        name: formData.get('name'),
        email: formData.get('email'),
        phone: formData.get('phone'),
        status: formData.get('status')
    };
    try {
        const response = await fetch('admin.php?action=update_volunteer', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(volunteer)
        });
        const result = await response.json();
        if (result.success) {
            closeModal('edit-volunteer-modal');
            loadVolunteers();
            showAlert('Volunteer updated successfully!', 'success');
        } else {
            showAlert('Error updating volunteer!', 'error');
        }
    } catch (error) {
        showAlert('Error updating volunteer!', 'error');
    }
});

async function loadVolunteers() {
    try {
        const response = await fetch('admin.php?action=get_volunteers', {
            method: 'GET',
            headers: { 'Content-Type': 'application/json' }
        });
        const volunteers = await response.json();
        const tbody = document.querySelector('#volunteer-table tbody');
        tbody.innerHTML = '';
        volunteers.forEach(volunteer => {
            const row = tbody.insertRow();
            row.innerHTML = `
                <td>${volunteer.id}</td>
                <td>${volunteer.name}</td>
                <td>${volunteer.email}</td>
                <td>${volunteer.phone || 'N/A'}</td>
                <td>${volunteer.status}</td>
                <td>${volunteer.joined_at}</td>
                <td>
                    <button class="btn btn-primary btn-sm" onclick='openModal("edit-volunteer-modal", ${JSON.stringify(volunteer)})'>
                        <i class="fas fa-edit"></i>
                    </button>
                    <button class="btn btn-danger btn-sm" onclick="deleteVolunteer(${volunteer.id})">
                        <i class="fas fa-trash"></i>
                    </button>
                </td>
            `;
        });
    } catch (error) {
        showAlert('Error loading volunteers!', 'error');
    }
}

async function deleteVolunteer(id) {
    if (confirm('Are you sure you want to delete this volunteer?')) {
        try {
            const response = await fetch('admin.php?action=delete_volunteer', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ id })
            });
            const result = await response.json();
            if (result.success) {
                loadVolunteers();
                loadDashboardData();
                showAlert('Volunteer deleted successfully!', 'success');
            } else {
                showAlert('Error deleting volunteer!', 'error');
            }
        } catch (error) {
            showAlert('Error deleting volunteer!', 'error');
        }
    }
}

// Projects
document.getElementById('add-project-form').addEventListener('submit', async function(e) {
    e.preventDefault();
    const formData = new FormData(this);
    const project = {
        title: formData.get('title'),
        description: formData.get('description'),
        image_url: formData.get('image_url'),
        status: formData.get('status'),
        start_date: formData.get('start_date'),
        end_date: formData.get('end_date')
    };
    try {
        const response = await fetch('admin.php?action=add_project', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(project)
        });
        const result = await response.json();
        if (result.success) {
            this.reset();
            loadProjects();
            loadDashboardData();
            showAlert('Project added successfully!', 'success');
        } else {
            showAlert('Error adding project!', 'error');
        }
    } catch (error) {
        showAlert('Error adding project!', 'error');
    }
});

document.getElementById('edit-project-form').addEventListener('submit', async function(e) {
    e.preventDefault();
    const formData = new FormData(this);
    const project = {
        id: formData.get('id'),
        title: formData.get('title'),
        description: formData.get('description'),
        image_url: formData.get('image_url'),
        status: formData.get('status'),
        start_date: formData.get('start_date'),
        end_date: formData.get('end_date')
    };
    try {
        const response = await fetch('admin.php?action=update_project', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(project)
        });
        const result = await response.json();
        if (result.success) {
            closeModal('edit-project-modal');
            loadProjects();
            showAlert('Project updated successfully!', 'success');
        } else {
            showAlert('Error updating project!', 'error');
        }
    } catch (error) {
        showAlert('Error updating project!', 'error');
    }
});

async function loadProjects() {
    try {
        const response = await fetch('admin.php?action=get_projects', {
            method: 'GET',
            headers: { 'Content-Type': 'application/json' }
        });
        const projects = await response.json();
        const tbody = document.querySelector('#project-table tbody');
        tbody.innerHTML = '';
        projects.forEach(project => {
            const row = tbody.insertRow();
            row.innerHTML = `
                <td>${project.id}</td>
                <td>${project.title}</td>
                <td>${project.description ? project.description.substring(0, 50) + '...' : ''}</td>
                <td>${project.image_url || 'N/A'}</td>
                <td>${project.status}</td>
                <td>${project.start_date || 'N/A'}</td>
                <td>${project.end_date || 'N/A'}</td>
                <td>
                    <button class="btn btn-primary btn-sm" onclick='openModal("edit-project-modal", ${JSON.stringify(project)})'>
                        <i class="fas fa-edit"></i>
                    </button>
                    <button class="btn btn-danger btn-sm" onclick="deleteProject(${project.id})">
                        <i class="fas fa-trash"></i>
                    </button>
                </td>
            `;
        });
    } catch (error) {
        showAlert('Error loading projects!', 'error');
    }
}

async function deleteProject(id) {
    if (confirm('Are you sure you want to delete this project?')) {
        try {
            const response = await fetch('admin.php?action=delete_project', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ id })
            });
            const result = await response.json();
            if (result.success) {
                loadProjects();
                loadDashboardData();
                showAlert('Project deleted successfully!', 'success');
            } else {
                showAlert('Error deleting project!', 'error');
            }
        } catch (error) {
            showAlert('Error deleting project!', 'error');
        }
    }
}

// Lives Changed
document.getElementById('add-lives-changed-form').addEventListener('submit', async function(e) {
    e.preventDefault();
    const formData = new FormData(this);
    const livesChanged = {
        program_id: formData.get('program_id'),
        project_id: formData.get('project_id'),
        count: parseInt(formData.get('count')),
        description: formData.get('description')
    };
    try {
        const response = await fetch('admin.php?action=add_lives_changed', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(livesChanged)
        });
        const result = await response.json();
        if (result.success) {
            this.reset();
            loadLivesChanged();
            loadDashboardData();
            showAlert('Lives Changed record added successfully!', 'success');
        } else {
            showAlert('Error adding lives changed record!', 'error');
        }
    } catch (error) {
        showAlert('Error adding lives changed record!', 'error');
    }
});

document.getElementById('edit-lives-changed-form').addEventListener('submit', async function(e) {
    e.preventDefault();
    const formData = new FormData(this);
    const livesChanged = {
        id: formData.get('id'),
        program_id: formData.get('program_id'),
        project_id: formData.get('project_id'),
        count: parseInt(formData.get('count')),
        description: formData.get('description')
    };
    try {
        const response = await fetch('admin.php?action=update_lives_changed', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(livesChanged)
        });
        const result = await response.json();
        if (result.success) {
            closeModal('edit-lives-changed-modal');
            loadLivesChanged();
            showAlert('Lives Changed record updated successfully!', 'success');
        } else {
            showAlert('Error updating lives changed record!', 'error');
        }
    } catch (error) {
        showAlert('Error updating lives changed record!', 'error');
    }
});

async function loadLivesChanged() {
    try {
        const response = await fetch('admin.php?action=get_lives_changed', {
            method: 'GET',
            headers: { 'Content-Type': 'application/json' }
        });
        const livesChanged = await response.json();
        const tbody = document.querySelector('#lives-changed-table tbody');
        tbody.innerHTML = '';
        livesChanged.forEach(record => {
            const row = tbody.insertRow();
            row.innerHTML = `
                <td>${record.id}</td>
                <td>${record.program_name || 'N/A'}</td>
                <td>${record.project_title || 'N/A'}</td>
                <td>${record.count}</td>
                <td>${record.description ? record.description.substring(0, 50) + '...' : ''}</td>
                <td>${record.recorded_at}</td>
                <td>
                    <button class="btn btn-primary btn-sm" onclick='openModal("edit-lives-changed-modal", ${JSON.stringify(record)})'>
                        <i class="fas fa-edit"></i>
                    </button>
                    <button class="btn btn-danger btn-sm" onclick="deleteLivesChanged(${record.id})">
                        <i class="fas fa-trash"></i>
                    </button>
                </td>
            `;
        });
        populateDropdowns('add');
    } catch (error) {
        showAlert('Error loading lives changed records!', 'error');
    }
}

async function deleteLivesChanged(id) {
    if (confirm('Are you sure you want to delete this lives changed record?')) {
        try {
            const response = await fetch('admin.php?action=delete_lives_changed', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ id })
            });
            const result = await response.json();
            if (result.success) {
                loadLivesChanged();
                loadDashboardData();
                showAlert('Lives Changed record deleted successfully!', 'success');
            } else {
                showAlert('Error deleting lives changed record!', 'error');
            }
        } catch (error) {
            showAlert('Error deleting lives changed record!', 'error');
        }
    }
}

// Impact Stats
document.getElementById('add-impact-stats-form').addEventListener('submit', async function(e) {
    e.preventDefault();
    const formData = new FormData(this);
    const impactStat = {
        lives_changed: parseInt(formData.get('lives_changed')),
        success_rate: parseFloat(formData.get('success_rate')),
        schools_supported: parseInt(formData.get('schools_supported')),
        volunteers: parseInt(formData.get('volunteers'))
    };
    try {
        const response = await fetch('admin.php?action=add_impact_stat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(impactStat)
        });
        const result = await response.json();
        if (result.success) {
            this.reset();
            loadImpactStats();
            showAlert('Impact Stat added successfully!', 'success');
        } else {
            showAlert('Error adding impact stat!', 'error');
        }
    } catch (error) {
        showAlert('Error adding impact stat!', 'error');
    }
});

document.getElementById('edit-impact-stats-form').addEventListener('submit', async function(e) {
    e.preventDefault();
    const formData = new FormData(this);
    const impactStat = {
        id: formData.get('id'),
        lives_changed: parseInt(formData.get('lives_changed')),
        success_rate: parseFloat(formData.get('success_rate')),
        schools_supported: parseInt(formData.get('schools_supported')),
        volunteers: parseInt(formData.get('volunteers'))
    };
    try {
        const response = await fetch('admin.php?action=update_impact_stat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(impactStat)
        });
        const result = await response.json();
        if (result.success) {
            closeModal('edit-impact-stats-modal');
            loadImpactStats();
            showAlert('Impact Stat updated successfully!', 'success');
        } else {
            showAlert('Error updating impact stat!', 'error');
        }
    } catch (error) {
        showAlert('Error updating impact stat!', 'error');
    }
});

async function loadImpactStats() {
    try {
        const response = await fetch('admin.php?action=get_impact_stats', {
            method: 'GET',
            headers: { 'Content-Type': 'application/json' }
        });
        const impactStats = await response.json();
        const tbody = document.querySelector('#impact-stats-table tbody');
        tbody.innerHTML = '';
        impactStats.forEach(stat => {
            const row = tbody.insertRow();
            row.innerHTML = `
                <td>${stat.id}</td>
                <td>${stat.lives_changed}</td>
                <td>${stat.success_rate}%</td>
                <td>${stat.schools_supported}</td>
                <td>${stat.volunteers}</td>
                <td>${stat.updated_at}</td>
                <td>
                    <button class="btn btn-primary btn-sm" onclick='openModal("edit-impact-stats-modal", ${JSON.stringify(stat)})'>
                        <i class="fas fa-edit"></i>
                    </button>
                    <button class="btn btn-danger btn-sm" onclick="deleteImpactStat(${stat.id})">
                        <i class="fas fa-trash"></i>
                    </button>
                </td>
            `;
        });
    } catch (error) {
        showAlert('Error loading impact stats!', 'error');
    }
}

async function deleteImpactStat(id) {
    if (confirm('Are you sure you want to delete this impact stat?')) {
        try {
            const response = await fetch('admin.php?action=delete_impact_stat', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ id })
            });
            const result = await response.json();
            if (result.success) {
                loadImpactStats();
                showAlert('Impact Stat deleted successfully!', 'success');
            } else {
                showAlert('Error deleting impact stat!', 'error');
            }
        } catch (error) {
            showAlert('Error deleting impact stat!', 'error');
        }
    }
}

// Inquiries
document.getElementById('add-inquiry-form').addEventListener('submit', async function(e) {
    e.preventDefault();
    const formData = new FormData(this);
    const inquiry = {
        name: formData.get('name'),
        email: formData.get('email'),
        subject: formData.get('subject'),
        message: formData.get('message'),
        date: formData.get('date')
    };
    try {
        const response = await fetch('admin.php?action=add_inquiry', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(inquiry)
        });
        const result = await response.json();
        if (result.success) {
            this.reset();
            loadInquiries();
            loadDashboardData();
            showAlert('Inquiry added successfully!', 'success');
        } else {
            showAlert('Error adding inquiry!', 'error');
        }
    } catch (error) {
        showAlert('Error adding inquiry!', 'error');
    }
});

document.getElementById('edit-inquiry-form').addEventListener('submit', async function(e) {
    e.preventDefault();
    const formData = new FormData(this);
    const inquiry = {
        id: formData.get('id'),
        name: formData.get('name'),
        email: formData.get('email'),
        subject: formData.get('subject'),
        message: formData.get('message'),
        date: formData.get('date'),
        status: formData.get('status')
    };
    try {
        const response = await fetch('admin.php?action=update_inquiry', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(inquiry)
        });
        const result = await response.json();
        if (result.success) {
            closeModal('edit-inquiry-modal');
            loadInquiries();
            showAlert('Inquiry updated successfully!', 'success');
        } else {
            showAlert('Error updating inquiry!', 'error');
        }
    } catch (error) {
        showAlert('Error updating inquiry!', 'error');
    }
});

async function loadInquiries() {
    try {
        const response = await fetch('admin.php?action=get_inquiries', {
            method: 'GET',
            headers: { 'Content-Type': 'application/json' }
        });
        const inquiries = await response.json();
        const tbody = document.querySelector('#inquiry-table tbody');
        tbody.innerHTML = '';
        inquiries.forEach(inquiry => {
            const statusBadge = inquiry.status === 'open'
                ? '<span style="background: var(--warning); padding: 4px 8px; border-radius: 12px; font-size: 12px;">OPEN</span>'
                : '<span style="background: var(--success); padding: 4px 8px; border-radius: 12px; font-size: 12px;">CLOSED</span>';
            const row = tbody.insertRow();
            row.innerHTML = `
                <td>${inquiry.id}</td>
                <td>${inquiry.name}</td>
                <td>${inquiry.email}</td>
                <td>${inquiry.subject}</td>
                <td>${inquiry.message ? inquiry.message.substring(0, 30) + '...' : ''}</td>
                <td>${inquiry.date}</td>
                <td>${statusBadge}</td>
                <td>
                    <button class="btn btn-primary btn-sm" onclick='openModal("edit-inquiry-modal", ${JSON.stringify(inquiry)})'>
                        <i class="fas fa-edit"></i>
                    </button>
                    <button class="btn btn-primary btn-sm" onclick="toggleInquiryStatus(${inquiry.id})">
                        <i class="fas fa-toggle-on"></i>
                    </button>
                    <button class="btn btn-danger btn-sm" onclick="deleteInquiry(${inquiry.id})">
                        <i class="fas fa-trash"></i>
                    </button>
                </td>
            `;
        });
    } catch (error) {
        showAlert('Error loading inquiries!', 'error');
    }
}

async function toggleInquiryStatus(id) {
    try {
        const response = await fetch('admin.php?action=toggle_inquiry', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ id })
        });
        const result = await response.json();
        if (result.success) {
            loadInquiries();
            loadDashboardData();
            showAlert('Inquiry status updated!', 'success');
        } else {
            showAlert('Error updating inquiry status!', 'error');
        }
    } catch (error) {
        showAlert('Error updating inquiry status!', 'error');
    }
}

async function deleteInquiry(id) {
    if (confirm('Are you sure you want to delete this inquiry?')) {
        try {
            const response = await fetch('admin.php?action=delete_inquiry', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ id })
            });
            const result = await response.json();
            if (result.success) {
                loadInquiries();
                loadDashboardData();
                showAlert('Inquiry deleted successfully!', 'success');
            } else {
                showAlert('Error deleting inquiry!', 'error');
            }
        } catch (error) {
            showAlert('Error deleting inquiry!', 'error');
        }
    }
}

// Alert system
function showAlert(message, type) {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type}`;
    alertDiv.innerHTML = `
        <i class="fas fa-${type === 'success' ? 'check-circle' : 'exclamation-circle'}"></i>
        ${message}
    `;
    document.body.insertBefore(alertDiv, document.body.firstChild);
    setTimeout(() => {
        alertDiv.remove();
    }, 3000);
}

// Smooth scrolling for navigation
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});

// Add interactive elements
document.querySelectorAll('.stat-card').forEach(card => {
    card.addEventListener('mouseenter', function() {
        this.style.transform = 'translateY(-8px) scale(1.02)';
    });
    card.addEventListener('mouseleave', function() {
        this.style.transform = 'translateY(0) scale(1)';
    });
});