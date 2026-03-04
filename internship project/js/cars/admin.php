<?php
// Database connection
$host = 'localhost';
$dbname = 'ephphatha';
$username = 'root';
$password = ''; // Update if you set a password

try {
    $pdo = new PDO("mysql:host=$host;dbname=$dbname;charset=utf8mb4", $username, $password);
    $pdo->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
} catch (PDOException $e) {
    die(json_encode(['error' => 'Connection failed: ' . $e->getMessage()]));
}

// Handle API requests
if ($_SERVER['REQUEST_METHOD'] === 'POST' && isset($_GET['action'])) {
    header('Content-Type: application/json');

    switch ($_GET['action']) {
        // Dashboard
        case 'get_dashboard':
            $data = [
                'total_donations' => $pdo->query("SELECT COUNT(*) FROM donation")->fetchColumn(),
                'active_volunteers' => $pdo->query("SELECT COUNT(*) FROM volunteers WHERE status = 'active'")->fetchColumn(),
                'open_inquiries' => $pdo->query("SELECT COUNT(*) FROM inquiries WHERE status = 'open'")->fetchColumn(),
                'active_programs' => $pdo->query("SELECT COUNT(*) FROM programs")->fetchColumn(),
                'schools_supported' => $pdo->query("SELECT COUNT(*) FROM schools_supported")->fetchColumn(),
                'active_projects' => $pdo->query("SELECT COUNT(*) FROM projects WHERE status = 'upcoming'")->fetchColumn(),
                'lives_changed' => $pdo->query("SELECT SUM(count) FROM lives_changed")->fetchColumn() ?: 0
            ];
            echo json_encode($data);
            break;

        // Programs
        case 'add_program':
            $data = json_decode(file_get_contents('php://input'), true);
            $stmt = $pdo->prepare("INSERT INTO programs (name, description, image_url, updated_at) VALUES (?, ?, ?, NOW())");
            $stmt->execute([$data['name'], $data['description'], $data['image_url']]);
            echo json_encode(['success' => true]);
            break;
        case 'get_programs':
            $stmt = $pdo->query("SELECT id, name, description, image_url, DATE_FORMAT(updated_at, '%Y-%m-%d') AS updated_at FROM programs ORDER BY updated_at DESC");
            echo json_encode($stmt->fetchAll(PDO::FETCH_ASSOC));
            break;
        case 'update_program':
            $data = json_decode(file_get_contents('php://input'), true);
            $stmt = $pdo->prepare("UPDATE programs SET name = ?, description = ?, image_url = ?, updated_at = NOW() WHERE id = ?");
            $stmt->execute([$data['name'], $data['description'], $data['image_url'], $data['id']]);
            echo json_encode(['success' => true]);
            break;
        case 'delete_program':
            $data = json_decode(file_get_contents('php://input'), true);
            $stmt = $pdo->prepare("DELETE FROM programs WHERE id = ?");
            $stmt->execute([$data['id']]);
            echo json_encode(['success' => true]);
            break;

        // Schools Supported
        case 'add_school':
            $data = json_decode(file_get_contents('php://input'), true);
            $stmt = $pdo->prepare("INSERT INTO schools_supported (school_name, location, supported_since, support_details, student_count) VALUES (?, ?, ?, ?, ?)");
            $stmt->execute([$data['school_name'], $data['location'], $data['supported_since'], $data['support_details'], $data['student_count']]);
            echo json_encode(['success' => true]);
            break;
        case 'get_schools':
            $stmt = $pdo->query("SELECT id, school_name, location, DATE_FORMAT(supported_since, '%Y-%m-%d') AS supported_since, support_details, student_count FROM schools_supported ORDER BY supported_since DESC");
            echo json_encode($stmt->fetchAll(PDO::FETCH_ASSOC));
            break;
        case 'update_school':
            $data = json_decode(file_get_contents('php://input'), true);
            $stmt = $pdo->prepare("UPDATE schools_supported SET school_name = ?, location = ?, supported_since = ?, support_details = ?, student_count = ? WHERE id = ?");
            $stmt->execute([$data['school_name'], $data['location'], $data['supported_since'], $data['support_details'], $data['student_count'], $data['id']]);
            echo json_encode(['success' => true]);
            break;
        case 'delete_school':
            $data = json_decode(file_get_contents('php://input'), true);
            $stmt = $pdo->prepare("DELETE FROM schools_supported WHERE id = ?");
            $stmt->execute([$data['id']]);
            echo json_encode(['success' => true]);
            break;

        // Donations
        case 'add_donation':
            $data = json_decode(file_get_contents('php://input'), true);
            $stmt = $pdo->prepare("INSERT INTO donation (amount, designation, donor_name, donor_email, created_at) VALUES (?, ?, ?, ?, NOW())");
            $stmt->execute([$data['amount'], $data['designation'], $data['donor_name'], $data['donor_email']]);
            echo json_encode(['success' => true]);
            break;
        case 'get_donations':
            $stmt = $pdo->query("SELECT id, donor_name, donor_email, amount, designation, DATE_FORMAT(created_at, '%Y-%m-%d') AS created_at FROM donation ORDER BY created_at DESC");
            echo json_encode($stmt->fetchAll(PDO::FETCH_ASSOC));
            break;
        case 'update_donation':
            $data = json_decode(file_get_contents('php://input'), true);
            $stmt = $pdo->prepare("UPDATE donation SET amount = ?, designation = ?, donor_name = ?, donor_email = ? WHERE id = ?");
            $stmt->execute([$data['amount'], $data['designation'], $data['donor_name'], $data['donor_email'], $data['id']]);
            echo json_encode(['success' => true]);
            break;
        case 'delete_donation':
            $data = json_decode(file_get_contents('php://input'), true);
            $stmt = $pdo->prepare("DELETE FROM donation WHERE id = ?");
            $stmt->execute([$data['id']]);
            echo json_encode(['success' => true]);
            break;

        // Volunteers
        case 'add_volunteer':
            $data = json_decode(file_get_contents('php://input'), true);
            $stmt = $pdo->prepare("INSERT INTO volunteers (name, email, phone, joined_at, status) VALUES (?, ?, ?, NOW(), 'active')");
            $stmt->execute([$data['name'], $data['email'], $data['phone']]);
            echo json_encode(['success' => true]);
            break;
        case 'get_volunteers':
            $stmt = $pdo->query("SELECT id, name, email, phone, status, DATE_FORMAT(joined_at, '%Y-%m-%d') AS joined_at FROM volunteers WHERE status = 'active' ORDER BY joined_at DESC");
            echo json_encode($stmt->fetchAll(PDO::FETCH_ASSOC));
            break;
        case 'update_volunteer':
            $data = json_decode(file_get_contents('php://input'), true);
            $stmt = $pdo->prepare("UPDATE volunteers SET name = ?, email = ?, phone = ?, status = ? WHERE id = ?");
            $stmt->execute([$data['name'], $data['email'], $data['phone'], $data['status'], $data['id']]);
            echo json_encode(['success' => true]);
            break;
        case 'delete_volunteer':
            $data = json_decode(file_get_contents('php://input'), true);
            $stmt = $pdo->prepare("UPDATE volunteers SET status = 'inactive' WHERE id = ?");
            $stmt->execute([$data['id']]);
            echo json_encode(['success' => true]);
            break;

        // Projects
        case 'add_project':
            $data = json_decode(file_get_contents('php://input'), true);
            $stmt = $pdo->prepare("INSERT INTO projects (title, description, image_url, status, start_date, end_date, created_at, updated_at) VALUES (?, ?, ?, ?, ?, ?, NOW(), NOW())");
            $stmt->execute([$data['title'], $data['description'], $data['image_url'], $data['status'], $data['start_date'], $data['end_date']]);
            echo json_encode(['success' => true]);
            break;
        case 'get_projects':
            $stmt = $pdo->query("SELECT id, title, description, image_url, status, DATE_FORMAT(start_date, '%Y-%m-%d') AS start_date, DATE_FORMAT(end_date, '%Y-%m-%d') AS end_date, DATE_FORMAT(created_at, '%Y-%m-%d') AS created_at FROM projects ORDER BY created_at DESC");
            echo json_encode($stmt->fetchAll(PDO::FETCH_ASSOC));
            break;
        case 'update_project':
            $data = json_decode(file_get_contents('php://input'), true);
            $stmt = $pdo->prepare("UPDATE projects SET title = ?, description = ?, image_url = ?, status = ?, start_date = ?, end_date = ?, updated_at = NOW() WHERE id = ?");
            $stmt->execute([$data['title'], $data['description'], $data['image_url'], $data['status'], $data['start_date'], $data['end_date'], $data['id']]);
            echo json_encode(['success' => true]);
            break;
        case 'delete_project':
            $data = json_decode(file_get_contents('php://input'), true);
            $stmt = $pdo->prepare("DELETE FROM projects WHERE id = ?");
            $stmt->execute([$data['id']]);
            echo json_encode(['success' => true]);
            break;

        // Lives Changed
        case 'add_lives_changed':
            $data = json_decode(file_get_contents('php://input'), true);
            $stmt = $pdo->prepare("INSERT INTO lives_changed (program_id, project_id, count, description, recorded_at) VALUES (?, ?, ?, ?, NOW())");
            $stmt->execute([$data['program_id'], $data['project_id'], $data['count'], $data['description']]);
            echo json_encode(['success' => true]);
            break;
        case 'get_lives_changed':
            $stmt = $pdo->query("SELECT lc.id, lc.program_id, p.name AS program_name, lc.project_id, pr.title AS project_title, lc.count, lc.description, DATE_FORMAT(lc.recorded_at, '%Y-%m-%d') AS recorded_at FROM lives_changed lc LEFT JOIN programs p ON lc.program_id = p.id LEFT JOIN projects pr ON lc.project_id = pr.id ORDER BY lc.recorded_at DESC");
            echo json_encode($stmt->fetchAll(PDO::FETCH_ASSOC));
            break;
        case 'update_lives_changed':
            $data = json_decode(file_get_contents('php://input'), true);
            $stmt = $pdo->prepare("UPDATE lives_changed SET program_id = ?, project_id = ?, count = ?, description = ?, recorded_at = NOW() WHERE id = ?");
            $stmt->execute([$data['program_id'], $data['project_id'], $data['count'], $data['description'], $data['id']]);
            echo json_encode(['success' => true]);
            break;
        case 'delete_lives_changed':
            $data = json_decode(file_get_contents('php://input'), true);
            $stmt = $pdo->prepare("DELETE FROM lives_changed WHERE id = ?");
            $stmt->execute([$data['id']]);
            echo json_encode(['success' => true]);
            break;
        case 'get_programs_for_dropdown':
            $stmt = $pdo->query("SELECT id, name FROM programs");
            echo json_encode($stmt->fetchAll(PDO::FETCH_ASSOC));
            break;
        case 'get_projects_for_dropdown':
            $stmt = $pdo->query("SELECT id, title FROM projects");
            echo json_encode($stmt->fetchAll(PDO::FETCH_ASSOC));
            break;

        // Impact Stats
        case 'add_impact_stat':
            $data = json_decode(file_get_contents('php://input'), true);
            $stmt = $pdo->prepare("INSERT INTO impact_stats (lives_changed, success_rate, schools_supported, volunteers, updated_at) VALUES (?, ?, ?, ?, NOW())");
            $stmt->execute([$data['lives_changed'], $data['success_rate'], $data['schools_supported'], $data['volunteers']]);
            echo json_encode(['success' => true]);
            break;
        case 'get_impact_stats':
            $stmt = $pdo->query("SELECT id, lives_changed, success_rate, schools_supported, volunteers, DATE_FORMAT(updated_at, '%Y-%m-%d') AS updated_at FROM impact_stats ORDER BY updated_at DESC");
            echo json_encode($stmt->fetchAll(PDO::FETCH_ASSOC));
            break;
        case 'update_impact_stat':
            $data = json_decode(file_get_contents('php://input'), true);
            $stmt = $pdo->prepare("UPDATE impact_stats SET lives_changed = ?, success_rate = ?, schools_supported = ?, volunteers = ?, updated_at = NOW() WHERE id = ?");
            $stmt->execute([$data['lives_changed'], $data['success_rate'], $data['schools_supported'], $data['volunteers'], $data['id']]);
            echo json_encode(['success' => true]);
            break;
        case 'delete_impact_stat':
            $data = json_decode(file_get_contents('php://input'), true);
            $stmt = $pdo->prepare("DELETE FROM impact_stats WHERE id = ?");
            $stmt->execute([$data['id']]);
            echo json_encode(['success' => true]);
            break;

        // Inquiries
        case 'add_inquiry':
            $data = json_decode(file_get_contents('php://input'), true);
            $stmt = $pdo->prepare("INSERT INTO inquiries (name, email, subject, message, date, status, created_at) VALUES (?, ?, ?, ?, ?, 'open', NOW())");
            $stmt->execute([$data['name'], $data['email'], $data['subject'], $data['message'], $data['date']]);
            echo json_encode(['success' => true]);
            break;
        case 'get_inquiries':
            $stmt = $pdo->query("SELECT id, name, email, subject, message, DATE_FORMAT(date, '%Y-%m-%d') AS date, status FROM inquiries ORDER BY date DESC");
            echo json_encode($stmt->fetchAll(PDO::FETCH_ASSOC));
            break;
        case 'update_inquiry':
            $data = json_decode(file_get_contents('php://input'), true);
            $stmt = $pdo->prepare("UPDATE inquiries SET name = ?, email = ?, subject = ?, message = ?, date = ?, status = ? WHERE id = ?");
            $stmt->execute([$data['name'], $data['email'], $data['subject'], $data['message'], $data['date'], $data['status'], $data['id']]);
            echo json_encode(['success' => true]);
            break;
        case 'toggle_inquiry':
            $data = json_decode(file_get_contents('php://input'), true);
            $stmt = $pdo->prepare("UPDATE inquiries SET status = IF(status = 'open', 'closed', 'open') WHERE id = ?");
            $stmt->execute([$data['id']]);
            echo json_encode(['success' => true]);
            break;
        case 'delete_inquiry':
            $data = json_decode(file_get_contents('php://input'), true);
            $stmt = $pdo->prepare("DELETE FROM inquiries WHERE id = ?");
            $stmt->execute([$data['id']]);
            echo json_encode(['success' => true]);
            break;

        default:
            echo json_encode(['error' => 'Invalid action']);
            break;
    }
    exit;
}
?>

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Ephphatha Initiative - Admin Dashboard</title>
    <link href="https://cdn.jsdelivr.net/npm/@fortawesome/fontawesome-free/css/all.min.css" rel="stylesheet">
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Poppins:wght@600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="styles.css">
</head>
<body>
    <header class="admin-header">
        <div class="logo-section">
            <div class="logo-icon" style="padding:0;">
                <img src="assets/images/logo.jpg" alt="Ephphatha" style="width:40px; height:40px; object-fit:cover; border-radius:10px;">
            </div>
            <div class="logo-text">Ephphatha Initiative</div>
        </div>
        <div class="user-section">
            <span>Welcome, Admin</span>
            <div class="user-avatar">AD</div>
        </div>
    </header>


    <div class="admin-layout">
        <aside class="sidebar glass-container">
            <div class="nav-item"><a href="#" class="nav-link active" data-section="dashboard-section"><i class="fas fa-home nav-icon"></i> Dashboard</a></div>
            <div class="nav-item"><a href="#" class="nav-link" data-section="program-section"><i class="fas fa-project-diagram nav-icon"></i> Programs</a></div>
            <div class="nav-item"><a href="#" class="nav-link" data-section="school-section"><i class="fas fa-school nav-icon"></i> Schools Supported</a></div>
            <div class="nav-item"><a href="#" class="nav-link" data-section="donation-section"><i class="fas fa-donate nav-icon"></i> Donations</a></div>
            <div class="nav-item"><a href="#" class="nav-link" data-section="volunteer-section"><i class="fas fa-users nav-icon"></i> Volunteers</a></div>
            <div class="nav-item"><a href="#" class="nav-link" data-section="project-section"><i class="fas fa-tasks nav-icon"></i> Projects</a></div>
            <div class="nav-item"><a href="#" class="nav-link" data-section="lives-changed-section"><i class="fas fa-heart nav-icon"></i> Lives Changed</a></div>
            <div class="nav-item"><a href="#" class="nav-link" data-section="impact-stats-section"><i class="fas fa-chart-bar nav-icon"></i> Impact Stats</a></div>
            <div class="nav-item"><a href="#" class="nav-link" data-section="inquiry-section"><i class="fas fa-envelope nav-icon"></i> Inquiries</a></div>
        </aside>

        <main class="main-content">
            <section id="dashboard-section" class="tab-content active">
                <div class="content-header glass-container">
                    <h2 class="content-title">Dashboard Overview</h2>
                    <p class="content-subtitle">Monitor your organization's key metrics and activities</p>
                </div>
                <div class="stats-grid">
                    <div class="stat-card glass-container">
                        <div class="stat-icon" style="background: var(--primary);"><i class="fas fa-donate"></i></div>
                        <div class="stat-number" id="total-donations">0</div>
                        <div class="stat-label">Total Donations</div>
                    </div>
                    <div class="stat-card glass-container">
                        <div class="stat-icon" style="background: var(--success);"><i class="fas fa-users"></i></div>
                        <div class="stat-number" id="active-volunteers">0</div>
                        <div class="stat-label">Active Volunteers</div>
                    </div>
                    <div class="stat-card glass-container">
                        <div class="stat-icon" style="background: var(--warning);"><i class="fas fa-envelope-open"></i></div>
                        <div class="stat-number" id="open-inquiries">0</div>
                        <div class="stat-label">Open Inquiries</div>
                    </div>
                    <div class="stat-card glass-container">
                        <div class="stat-icon" style="background: var(--accent);"><i class="fas fa-project-diagram"></i></div>
                        <div class="stat-number" id="active-programs">0</div>
                        <div class="stat-label">Active Programs</div>
                    </div>
                    <div class="stat-card glass-container">
                        <div class="stat-icon" style="background: var(--secondary);"><i class="fas fa-school"></i></div>
                        <div class="stat-number" id="schools-supported">0</div>
                        <div class="stat-label">Schools Supported</div>
                    </div>
                    <div class="stat-card glass-container">
                        <div class="stat-icon" style="background: var(--danger);"><i class="fas fa-tasks"></i></div>
                        <div class="stat-number" id="active-projects">0</div>
                        <div class="stat-label">Active Projects</div>
                    </div>
                    <div class="stat-card glass-container">
                        <div class="stat-icon" style="background: var(--primary);"><i class="fas fa-heart"></i></div>
                        <div class="stat-number" id="lives-changed">0</div>
                        <div class="stat-label">Lives Changed</div>
                    </div>
                </div>
            </section>

            <section id="program-section" class="tab-content">
                <div class="content-header glass-container">
                    <h2 class="content-title">Program Management</h2>
                    <p class="content-subtitle">Create and manage organizational programs</p>
                </div>
                <div class="data-section glass-container">
                    <h3 class="section-title">Add New Program</h3>
                    <form id="add-program-form" class="modern-form">
                        <div class="form-grid">
                            <div class="form-group">
                                <input type="text" name="name" class="form-control" placeholder="Program Name" required>
                            </div>
                            <div class="form-group">
                                <textarea name="description" class="form-control" placeholder="Description" rows="4"></textarea>
                            </div>
                            <div class="form-group">
                                <input type="text" name="image_url" class="form-control" placeholder="Image URL">
                            </div>
                        </div>
                        <button type="submit" class="btn btn-primary">Add Program</button>
                    </form>
                </div>
                <div class="data-section glass-container">
                    <h3 class="section-title">Current Programs</h3>
                    <table class="modern-table" id="program-table">
                        <thead>
                            <tr>
                                <th>ID</th>
                                <th>Name</th>
                                <th>Description</th>
                                <th>Image URL</th>
                                <th>Updated At</th>
                                <th>Actions</th>
                            </tr>
                        </thead>
                        <tbody></tbody>
                    </table>
                </div>
            </section>

            <section id="school-section" class="tab-content">
                <div class="content-header glass-container">
                    <h2 class="content-title">Schools Supported Management</h2>
                    <p class="content-subtitle">Manage supported schools</p>
                </div>
                <div class="data-section glass-container">
                    <h3 class="section-title">Add New School</h3>
                    <form id="add-school-form" class="modern-form">
                        <div class="form-grid">
                            <div class="form-group">
                                <input type="text" name="school_name" class="form-control" placeholder="School Name" required>
                            </div>
                            <div class="form-group">
                                <input type="text" name="location" class="form-control" placeholder="Location">
                            </div>
                            <div class="form-group">
                                <input type="date" name="supported_since" class="form-control" placeholder="Supported Since">
                            </div>
                            <div class="form-group">
                                <textarea name="support_details" class="form-control" placeholder="Support Details" rows="4"></textarea>
                            </div>
                            <div class="form-group">
                                <input type="number" name="student_count" class="form-control" placeholder="Student Count">
                            </div>
                        </div>
                        <button type="submit" class="btn btn-primary">Add School</button>
                    </form>
                </div>
                <div class="data-section glass-container">
                    <h3 class="section-title">Supported Schools</h3>
                    <table class="modern-table" id="school-table">
                        <thead>
                            <tr>
                                <th>ID</th>
                                <th>School Name</th>
                                <th>Location</th>
                                <th>Supported Since</th>
                                <th>Support Details</th>
                                <th>Student Count</th>
                                <th>Actions</th>
                            </tr>
                        </thead>
                        <tbody></tbody>
                    </table>
                </div>
            </section>

            <section id="donation-section" class="tab-content">
                <div class="content-header glass-container">
                    <h2 class="content-title">Donation Management</h2>
                    <p class="content-subtitle">Track and manage donation records</p>
                </div>
                <div class="data-section glass-container">
                    <h3 class="section-title">Add New Donation</h3>
                    <form id="add-donation-form" class="modern-form">
                        <div class="form-grid">
                            <div class="form-group">
                                <input type="text" name="donor_name" class="form-control" placeholder="Donor Name" required>
                            </div>
                            <div class="form-group">
                                <input type="email" name="donor_email" class="form-control" placeholder="Donor Email" required>
                            </div>
                            <div class="form-group">
                                <input type="number" name="amount" class="form-control" placeholder="Amount" step="0.01" required>
                            </div>
                            <div class="form-group">
                                <input type="text" name="designation" class="form-control" placeholder="Designation">
                            </div>
                        </div>
                        <button type="submit" class="btn btn-primary">Add Donation</button>
                    </form>
                </div>
                <div class="data-section glass-container">
                    <h3 class="section-title">Recent Donations</h3>
                    <table class="modern-table" id="donation-table">
                        <thead>
                            <tr>
                                <th>ID</th>
                                <th>Donor Name</th>
                                <th>Email</th>
                                <th>Amount</th>
                                <th>Designation</th>
                                <th>Date</th>
                                <th>Actions</th>
                            </tr>
                        </thead>
                        <tbody></tbody>
                    </table>
                </div>
            </section>

            <section id="volunteer-section" class="tab-content">
                <div class="content-header glass-container">
                    <h2 class="content-title">Volunteer Management</h2>
                    <p class="content-subtitle">Manage volunteer information and assignments</p>
                </div>
                <div class="data-section glass-container">
                    <h3 class="section-title">Add New Volunteer</h3>
                    <form id="add-volunteer-form" class="modern-form">
                        <div class="form-grid">
                            <div class="form-group">
                                <input type="text" name="name" class="form-control" placeholder="Volunteer Name" required>
                            </div>
                            <div class="form-group">
                                <input type="email" name="email" class="form-control" placeholder="Email" required>
                            </div>
                            <div class="form-group">
                                <input type="tel" name="phone" class="form-control" placeholder="Phone">
                            </div>
                        </div>
                        <button type="submit" class="btn btn-primary">Add Volunteer</button>
                    </form>
                </div>
                <div class="data-section glass-container">
                    <h3 class="section-title">Active Volunteers</h3>
                    <table class="modern-table" id="volunteer-table">
                        <thead>
                            <tr>
                                <th>ID</th>
                                <th>Name</th>
                                <th>Email</th>
                                <th>Phone</th>
                                <th>Status</th>
                                <th>Joined At</th>
                                <th>Actions</th>
                            </tr>
                        </thead>
                        <tbody></tbody>
                    </table>
                </div>
            </section>

            <section id="project-section" class="tab-content">
                <div class="content-header glass-container">
                    <h2 class="content-title">Project Management</h2>
                    <p class="content-subtitle">Manage organizational projects</p>
                </div>
                <div class="data-section glass-container">
                    <h3 class="section-title">Add New Project</h3>
                    <form id="add-project-form" class="modern-form">
                        <div class="form-grid">
                            <div class="form-group">
                                <input type="text" name="title" class="form-control" placeholder="Project Title" required>
                            </div>
                            <div class="form-group">
                                <textarea name="description" class="form-control" placeholder="Description" rows="4"></textarea>
                            </div>
                            <div class="form-group">
                                <input type="text" name="image_url" class="form-control" placeholder="Image URL">
                            </div>
                            <div class="form-group">
                                <select name="status" class="form-control" required>
                                    <option value="upcoming">Upcoming</option>
                                    <option value="achieved">Achieved</option>
                                </select>
                            </div>
                            <div class="form-group">
                                <input type="date" name="start_date" class="form-control" placeholder="Start Date">
                            </div>
                            <div class="form-group">
                                <input type="date" name="end_date" class="form-control" placeholder="End Date">
                            </div>
                        </div>
                        <button type="submit" class="btn btn-primary">Add Project</button>
                    </form>
                </div>
                <div class="data-section glass-container">
                    <h3 class="section-title">Current Projects</h3>
                    <table class="modern-table" id="project-table">
                        <thead>
                            <tr>
                                <th>ID</th>
                                <th>Title</th>
                                <th>Description</th>
                                <th>Image URL</th>
                                <th>Status</th>
                                <th>Start Date</th>
                                <th>End Date</th>
                                <th>Actions</th>
                            </tr>
                        </thead>
                        <tbody></tbody>
                    </table>
                </div>
            </section>

            <section id="lives-changed-section" class="tab-content">
                <div class="content-header glass-container">
                    <h2 class="content-title">Lives Changed Management</h2>
                    <p class="content-subtitle">Track lives changed by programs and projects</p>
                </div>
                <div class="data-section glass-container">
                    <h3 class="section-title">Add New Lives Changed Record</h3>
                    <form id="add-lives-changed-form" class="modern-form">
                        <div class="form-grid">
                            <div class="form-group">
                                <select name="program_id" class="form-control" id="lives-changed-program-id" required></select>
                            </div>
                            <div class="form-group">
                                <select name="project_id" class="form-control" id="lives-changed-project-id" required></select>
                            </div>
                            <div class="form-group">
                                <input type="number" name="count" class="form-control" placeholder="Count" required>
                            </div>
                            <div class="form-group">
                                <textarea name="description" class="form-control" placeholder="Description" rows="4"></textarea>
                            </div>
                        </div>
                        <button type="submit" class="btn btn-primary">Add Record</button>
                    </form>
                </div>
                <div class="data-section glass-container">
                    <h3 class="section-title">Lives Changed Records</h3>
                    <table class="modern-table" id="lives-changed-table">
                        <thead>
                            <tr>
                                <th>ID</th>
                                <th>Program</th>
                                <th>Project</th>
                                <th>Count</th>
                                <th>Description</th>
                                <th>Recorded At</th>
                                <th>Actions</th>
                            </tr>
                        </thead>
                        <tbody></tbody>
                    </table>
                </div>
            </section>

            <section id="impact-stats-section" class="tab-content">
                <div class="content-header glass-container">
                    <h2 class="content-title">Impact Stats Management</h2>
                    <p class="content-subtitle">Manage overall impact statistics</p>
                </div>
                <div class="data-section glass-container">
                    <h3 class="section-title">Add New Impact Stat</h3>
                    <form id="add-impact-stats-form" class="modern-form">
                        <div class="form-grid">
                            <div class="form-group">
                                <input type="number" name="lives_changed" class="form-control" placeholder="Lives Changed" required>
                            </div>
                            <div class="form-group">
                                <input type="number" name="success_rate" class="form-control" placeholder="Success Rate (%)" required>
                            </div>
                            <div class="form-group">
                                <input type="number" name="schools_supported" class="form-control" placeholder="Schools Supported" required>
                            </div>
                            <div class="form-group">
                                <input type="number" name="volunteers" class="form-control" placeholder="Volunteers" required>
                            </div>
                        </div>
                        <button type="submit" class="btn btn-primary">Add Stat</button>
                    </form>
                </div>
                <div class="data-section glass-container">
                    <h3 class="section-title">Impact Statistics</h3>
                    <table class="modern-table" id="impact-stats-table">
                        <thead>
                            <tr>
                                <th>ID</th>
                                <th>Lives Changed</th>
                                <th>Success Rate (%)</th>
                                <th>Schools Supported</th>
                                <th>Volunteers</th>
                                <th>Updated At</th>
                                <th>Actions</th>
                            </tr>
                        </thead>
                        <tbody></tbody>
                    </table>
                </div>
            </section>

            <section id="inquiry-section" class="tab-content">
                <div class="content-header glass-container">
                    <h2 class="content-title">Inquiry Management</h2>
                    <p class="content-subtitle">View and respond to user inquiries</p>
                </div>
                <div class="data-section glass-container">
                    <h3 class="section-title">Add New Inquiry</h3>
                    <form id="add-inquiry-form" class="modern-form">
                        <div class="form-grid">
                            <div class="form-group">
                                <input type="text" name="name" class="form-control" placeholder="Name" required>
                            </div>
                            <div class="form-group">
                                <input type="email" name="email" class="form-control" placeholder="Email" required>
                            </div>
                            <div class="form-group">
                                <input type="text" name="subject" class="form-control" placeholder="Subject" required>
                            </div>
                            <div class="form-group">
                                <textarea name="message" class="form-control" placeholder="Message" rows="4" required></textarea>
                            </div>
                            <div class="form-group">
                                <input type="date" name="date" class="form-control" placeholder="Date" required>
                            </div>
                        </div>
                        <button type="submit" class="btn btn-primary">Add Inquiry</button>
                    </form>
                </div>
                <div class="data-section glass-container">
                    <h3 class="section-title">Recent Inquiries</h3>
                    <table class="modern-table" id="inquiry-table">
                        <thead>
                            <tr>
                                <th>ID</th>
                                <th>Name</th>
                                <th>Email</th>
                                <th>Subject</th>
                                <th>Message</th>
                                <th>Date</th>
                                <th>Status</th>
                                <th>Actions</th>
                            </tr>
                        </thead>
                        <tbody></tbody>
                    </table>
                </div>
            </section>
        </main>
    </div>

    <!-- Modals for Editing -->
    <div id="edit-program-modal" class="modal" style="display: none; position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(0,0,0,0.5); justify-content: center; align-items: center;">
        <div class="modal-content glass-container" style="padding: 20px; max-width: 600px; width: 90%;">
            <h3>Edit Program</h3>
            <form id="edit-program-form" class="modern-form">
                <input type="hidden" name="id">
                <div class="form-grid">
                    <div class="form-group">
                        <input type="text" name="name" class="form-control" placeholder="Program Name" required>
                    </div>
                    <div class="form-group">
                        <textarea name="description" class="form-control" placeholder="Description" rows="4"></textarea>
                    </div>
                    <div class="form-group">
                        <input type="text" name="image_url" class="form-control" placeholder="Image URL">
                    </div>
                </div>
                <button type="submit" class="btn btn-primary">Update Program</button>
                <button type="button" class="btn btn-danger" onclick="closeModal('edit-program-modal')">Cancel</button>
            </form>
        </div>
    </div>

    <div id="edit-school-modal" class="modal" style="display: none; position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(0,0,0,0.5); justify-content: center; align-items: center;">
        <div class="modal-content glass-container" style="padding: 20px; max-width: 600px; width: 90%;">
            <h3>Edit School</h3>
            <form id="edit-school-form" class="modern-form">
                <input type="hidden" name="id">
                <div class="form-grid">
                    <div class="form-group">
                        <input type="text" name="school_name" class="form-control" placeholder="School Name" required>
                    </div>
                    <div class="form-group">
                        <input type="text" name="location" class="form-control" placeholder="Location">
                    </div>
                    <div class="form-group">
                        <input type="date" name="supported_since" class="form-control" placeholder="Supported Since">
                    </div>
                    <div class="form-group">
                        <textarea name="support_details" class="form-control" placeholder="Support Details" rows="4"></textarea>
                    </div>
                    <div class="form-group">
                        <input type="number" name="student_count" class="form-control" placeholder="Student Count">
                    </div>
                </div>
                <button type="submit" class="btn btn-primary">Update School</button>
                <button type="button" class="btn btn-danger" onclick="closeModal('edit-school-modal')">Cancel</button>
            </form>
        </div>
    </div>

    <div id="edit-donation-modal" class="modal" style="display: none; position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(0,0,0,0.5); justify-content: center; align-items: center;">
        <div class="modal-content glass-container" style="padding: 20px; max-width: 600px; width: 90%;">
            <h3>Edit Donation</h3>
            <form id="edit-donation-form" class="modern-form">
                <input type="hidden" name="id">
                <div class="form-grid">
                    <div class="form-group">
                        <input type="text" name="donor_name" class="form-control" placeholder="Donor Name" required>
                    </div>
                    <div class="form-group">
                        <input type="email" name="donor_email" class="form-control" placeholder="Donor Email" required>
                    </div>
                    <div class="form-group">
                        <input type="number" name="amount" class="form-control" placeholder="Amount" step="0.01" required>
                    </div>
                    <div class="form-group">
                        <input type="text" name="designation" class="form-control" placeholder="Designation">
                    </div>
                </div>
                <button type="submit" class="btn btn-primary">Update Donation</button>
                <button type="button" class="btn btn-danger" onclick="closeModal('edit-donation-modal')">Cancel</button>
            </form>
        </div>
    </div>

    <div id="edit-volunteer-modal" class="modal" style="display: none; position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(0,0,0,0.5); justify-content: center; align-items: center;">
        <div class="modal-content glass-container" style="padding: 20px; max-width: 600px; width: 90%;">
            <h3>Edit Volunteer</h3>
            <form id="edit-volunteer-form" class="modern-form">
                <input type="hidden" name="id">
                <div class="form-grid">
                    <div class="form-group">
                        <input type="text" name="name" class="form-control" placeholder="Volunteer Name" required>
                    </div>
                    <div class="form-group">
                        <input type="email" name="email" class="form-control" placeholder="Email" required>
                    </div>
                    <div class="form-group">
                        <input type="tel" name="phone" class="form-control" placeholder="Phone">
                    </div>
                    <div class="form-group">
                        <select name="status" class="form-control" required>
                            <option value="active">Active</option>
                            <option value="inactive">Inactive</option>
                        </select>
                    </div>
                </div>
                <button type="submit" class="btn btn-primary">Update Volunteer</button>
                <button type="button" class="btn btn-danger" onclick="closeModal('edit-volunteer-modal')">Cancel</button>
            </form>
        </div>
    </div>

    <div id="edit-project-modal" class="modal" style="display: none; position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(0,0,0,0.5); justify-content: center; align-items: center;">
        <div class="modal-content glass-container" style="padding: 20px; max-width: 600px; width: 90%;">
            <h3>Edit Project</h3>
            <form id="edit-project-form" class="modern-form">
                <input type="hidden" name="id">
                <div class="form-grid">
                    <div class="form-group">
                        <input type="text" name="title" class="form-control" placeholder="Project Title" required>
                    </div>
                    <div class="form-group">
                        <textarea name="description" class="form-control" placeholder="Description" rows="4"></textarea>
                    </div>
                    <div class="form-group">
                        <input type="text" name="image_url" class="form-control" placeholder="Image URL">
                    </div>
                    <div class="form-group">
                        <select name="status" class="form-control" required>
                            <option value="upcoming">Upcoming</option>
                            <option value="achieved">Achieved</option>
                        </select>
                    </div>
                    <div class="form-group">
                        <input type="date" name="start_date" class="form-control" placeholder="Start Date">
                    </div>
                    <div class="form-group">
                        <input type="date" name="end_date" class="form-control" placeholder="End Date">
                    </div>
                </div>
                <button type="submit" class="btn btn-primary">Update Project</button>
                <button type="button" class="btn btn-danger" onclick="closeModal('edit-project-modal')">Cancel</button>
            </form>
        </div>
    </div>

    <div id="edit-lives-changed-modal" class="modal" style="display: none; position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(0,0,0,0.5); justify-content: center; align-items: center;">
        <div class="modal-content glass-container" style="padding: 20px; max-width: 600px; width: 90%;">
            <h3>Edit Lives Changed</h3>
            <form id="edit-lives-changed-form" class="modern-form">
                <input type="hidden" name="id">
                <div class="form-grid">
                    <div class="form-group">
                        <select name="program_id" class="form-control" id="edit-lives-changed-program-id" required></select>
                    </div>
                    <div class="form-group">
                        <select name="project_id" class="form-control" id="edit-lives-changed-project-id" required></select>
                    </div>
                    <div class="form-group">
                        <input type="number" name="count" class="form-control" placeholder="Count" required>
                    </div>
                    <div class="form-group">
                        <textarea name="description" class="form-control" placeholder="Description" rows="4"></textarea>
                    </div>
                </div>
                <button type="submit" class="btn btn-primary">Update Record</button>
                <button type="button" class="btn btn-danger" onclick="closeModal('edit-lives-changed-modal')">Cancel</button>
            </form>
        </div>
    </div>

    <div id="edit-impact-stats-modal" class="modal" style="display: none; position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(0,0,0,0.5); justify-content: center; align-items: center;">
        <div class="modal-content glass-container" style="padding: 20px; max-width: 600px; width: 90%;">
            <h3>Edit Impact Stat</h3>
            <form id="edit-impact-stats-form" class="modern-form">
                <input type="hidden" name="id">
                <div class="form-grid">
                    <div class="form-group">
                        <input type="number" name="lives_changed" class="form-control" placeholder="Lives Changed" required>
                    </div>
                    <div class="form-group">
                        <input type="number" name="success_rate" class="form-control" placeholder="Success Rate (%)" required>
                    </div>
                    <div class="form-group">
                        <input type="number" name="schools_supported" class="form-control" placeholder="Schools Supported" required>
                    </div>
                    <div class="form-group">
                        <input type="number" name="volunteers" class="form-control" placeholder="Volunteers" required>
                    </div>
                </div>
                <button type="submit" class="btn btn-primary">Update Stat</button>
                <button type="button" class="btn btn-danger" onclick="closeModal('edit-impact-stats-modal')">Cancel</button>
            </form>
        </div>
    </div>

    <div id="edit-inquiry-modal" class="modal" style="display: none; position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(0,0,0,0.5); justify-content: center; align-items: center;">
        <div class="modal-content glass-container" style="padding: 20px; max-width: 600px; width: 90%;">
            <h3>Edit Inquiry</h3>
            <form id="edit-inquiry-form" class="modern-form">
                <input type="hidden" name="id">
                <div class="form-grid">
                    <div class="form-group">
                        <input type="text" name="name" class="form-control" placeholder="Name" required>
                    </div>
                    <div class="form-group">
                        <input type="email" name="email" class="form-control" placeholder="Email" required>
                    </div>
                    <div class="form-group">
                        <input type="text" name="subject" class="form-control" placeholder="Subject" required>
                    </div>
                    <div class="form-group">
                        <textarea name="message" class="form-control" placeholder="Message" rows="4" required></textarea>
                    </div>
                    <div class="form-group">
                        <input type="date" name="date" class="form-control" placeholder="Date" required>
                    </div>
                    <div class="form-group">
                        <select name="status" class="form-control" required>
                            <option value="open">Open</option>
                            <option value="closed">Closed</option>
                        </select>
                    </div>
                </div>
                <button type="submit" class="btn btn-primary">Update Inquiry</button>
                <button type="button" class="btn btn-danger" onclick="closeModal('edit-inquiry-modal')">Cancel</button>
            </form>
        </div>
    </div>

    <script src="script.js"></script>
</body>
</html>