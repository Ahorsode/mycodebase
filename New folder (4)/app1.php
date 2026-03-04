<?php
// Enable CORS for client-side requests
header('Access-Control-Allow-Origin: *');
header('Access-Control-Allow-Methods: GET, POST, OPTIONS');
header('Access-Control-Allow-Headers: Content-Type');

// Database configuration
try {

    $host = 'localhost';
    $dbname = 'hospital_management_system_MIS';
    $username = 'root'; // Update with your MySQL username
    $password = ''; // Update with your MySQL password
    $port = '3306'; // Update with your MySQL port if different

    $pdo = new PDO("mysql:host=$host;dbname=$dbname;charset=utf8mb4", $username, $password,);
    $pdo->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
    $pdo->setAttribute(PDO::ATTR_EMULATE_PREPARES, false);
} catch (PDOException $e) {
    error_log('Database connection failed: ' . $e->getMessage());
    http_response_code(500);
    echo json_encode(['success' => false, 'message' => 'Database connection failed']);
    exit;
}

// Handle preflight OPTIONS request for CORS
if ($_SERVER['REQUEST_METHOD'] === 'OPTIONS') {
    http_response_code(200);
    exit;
}

// Process API requests
if (isset($_GET['resource']) && isset($_GET['action'])) {
    header('Content-Type: application/json');

    $resource = $_GET['resource'] ?? '';
    $action = $_GET['action'] ?? '';

    try {
        switch ($resource) {
            case 'admissions':
                if ($action === 'list') {
                    $stmt = $pdo->query("
                        SELECT a.admission_id,
                               CONCAT(p.first_name, ' ', p.last_name) as patient_name,
                               r.room_number,
                               CONCAT(d.first_name, ' ', d.last_name) as doctor_name,
                               a.admission_date,
                               a.discharge_date
                        FROM admissions a
                        JOIN patients p ON a.patient_id = p.patient_id
                        JOIN rooms r ON a.room_id = r.room_id
                        JOIN doctors d ON a.doctor_id = d.doctor_id
                    ");
                    $admissions = $stmt->fetchAll(PDO::FETCH_ASSOC);
                    echo json_encode(['success' => true, 'data' => $admissions]);
                } elseif ($action === 'countActive') {
                    $stmt = $pdo->query("SELECT COUNT(*) as active_admissions FROM admissions WHERE discharge_date IS NULL");
                    $result = $stmt->fetch(PDO::FETCH_ASSOC);
                    echo json_encode(['success' => true, 'data' => $result]);
                } else {
                    echo json_encode(['success' => false, 'message' => 'Invalid action']);
                }
                break;

            case 'appointments':
                if ($action === 'list') {
                    $stmt = $pdo->query("
                        SELECT a.appointment_id,
                               CONCAT(p.first_name, ' ', p.last_name) as patient_name,
                               CONCAT(d.first_name, ' ', d.last_name) as doctor_name,
                               dep.department_name,
                               a.appointment_date,
                               a.status,
                               a.reason
                        FROM appointments a
                        JOIN patients p ON a.patient_id = p.patient_id
                        JOIN doctors d ON a.doctor_id = d.doctor_id
                        JOIN departments dep ON a.department_id = dep.department_id
                    ");
                    $appointments = $stmt->fetchAll(PDO::FETCH_ASSOC);
                    echo json_encode(['success' => true, 'data' => $appointments]);
                } elseif ($action === 'countToday') {
                    $today = date('Y-m-d');
                    $stmt = $pdo->prepare("
                        SELECT COUNT(*) as appointments_today
                        FROM appointments
                        WHERE DATE(appointment_date) = ?
                    ");
                    $stmt->execute([$today]);
                    $result = $stmt->fetch(PDO::FETCH_ASSOC);
                    echo json_encode(['success' => true, 'data' => $result]);
                } else {
                    echo json_encode(['success' => false, 'message' => 'Invalid action']);
                }
                break;

            case 'billing':
                if ($action === 'list') {
                    $stmt = $pdo->query("
                        SELECT b.bill_id,
                               CONCAT(p.first_name, ' ', p.last_name) as patient_name,
                               b.total_amount,
                               b.payment_status,
                               b.bill_date
                        FROM billing b
                        JOIN patients p ON b.patient_id = p.patient_id
                    ");
                    $bills = $stmt->fetchAll(PDO::FETCH_ASSOC);
                    echo json_encode(['success' => true, 'data' => $bills]);
                } else {
                    echo json_encode(['success' => false, 'message' => 'Invalid action']);
                }
                break;

            case 'departments':
                if ($action === 'list') {
                    $stmt = $pdo->query("
                        SELECT d.department_id, d.department_name,
                               CONCAT(doc.first_name, ' ', doc.last_name) as head_doctor_name,
                               d.description
                        FROM departments d
                        LEFT JOIN doctors doc ON d.head_doctor_id = doc.doctor_id
                    ");
                    $departments = $stmt->fetchAll(PDO::FETCH_ASSOC);
                    echo json_encode(['success' => true, 'data' => $departments]);
                } else {
                    echo json_encode(['success' => false, 'message' => 'Invalid action']);
                }
                break;

            case 'doctors':
                if ($action === 'list') {
                    $stmt = $pdo->query("
                        SELECT d.doctor_id, d.first_name, d.last_name, d.specialty,
                               dep.department_name, d.email, d.phone
                        FROM doctors d
                        LEFT JOIN departments dep ON d.department_id = dep.department_id
                    ");
                    $doctors = $stmt->fetchAll(PDO::FETCH_ASSOC);
                    echo json_encode(['success' => true, 'data' => $doctors]);
                } elseif ($action === 'add' && $_SERVER['REQUEST_METHOD'] === 'POST') {
                    $input = json_decode(file_get_contents('php://input'), true);

                    if (!isset($input['first_name'], $input['last_name'], $input['email'])) {
                        echo json_encode(['success' => false, 'message' => 'Missing required fields']);
                        exit;
                    }

                    $stmt = $pdo->prepare("
                        INSERT INTO doctors (first_name, last_name, specialty, department_id, email, phone, hire_date)
                        VALUES (:first_name, :last_name, :specialty, :department_id, :email, :phone, CURDATE())
                    ");
                    $stmt->execute([
                        'first_name' => $input['first_name'],
                        'last_name' => $input['last_name'],
                        'specialty' => $input['specialty'] ?: null,
                        'department_id' => !empty($input['department_id']) ? $input['department_id'] : null,
                        'email' => $input['email'],
                        'phone' => $input['phone'] ?: null
                    ]);
                    echo json_encode(['success' => true, 'message' => 'Doctor added successfully']);
                } else {
                    echo json_encode(['success' => false, 'message' => 'Invalid action or method']);
                }
                break;

            case 'inventory':
                if ($action === 'list') {
                    $stmt = $pdo->query("
                        SELECT item_id, item_name, item_type, quantity, unit_price, expiry_date
                        FROM inventory
                    ");
                    $items = $stmt->fetchAll(PDO::FETCH_ASSOC);
                    echo json_encode(['success' => true, 'data' => $items]);
                } elseif ($action === 'countLow') {
                    $stmt = $pdo->query("SELECT COUNT(*) as low_inventory FROM inventory WHERE quantity < 10");
                    $result = $stmt->fetch(PDO::FETCH_ASSOC);
                    echo json_encode(['success' => true, 'data' => $result]);
                } else {
                    echo json_encode(['success' => false, 'message' => 'Invalid action']);
                }
                break;

            case 'medical_records':
                if ($action === 'list') {
                    $stmt = $pdo->query("
                        SELECT mr.record_id,
                               CONCAT(p.first_name, ' ', p.last_name) as patient_name,
                               CONCAT(d.first_name, ' ', d.last_name) as doctor_name,
                               mr.visit_date,
                               mr.diagnosis
                        FROM medical_records mr
                        JOIN patients p ON mr.patient_id = p.patient_id
                        JOIN doctors d ON mr.doctor_id = d.doctor_id
                    ");
                    $records = $stmt->fetchAll(PDO::FETCH_ASSOC);
                    echo json_encode(['success' => true, 'data' => $records]);
                } else {
                    echo json_encode(['success' => false, 'message' => 'Invalid action']);
                }
                break;

            case 'patients':
                if ($action === 'list') {
                    $stmt = $pdo->query("
                        SELECT patient_id, first_name, last_name, date_of_birth, gender, email, phone, address, blood_group, emergency_contact
                        FROM patients
                    ");
                    $patients = $stmt->fetchAll(PDO::FETCH_ASSOC);
                    echo json_encode(['success' => true, 'data' => $patients]);
                } elseif ($action === 'count') {
                    $stmt = $pdo->query("SELECT COUNT(*) as total_patients FROM patients");
                    $result = $stmt->fetch(PDO::FETCH_ASSOC);
                    echo json_encode(['success' => true, 'data' => $result]);
                } elseif ($action === 'add' && $_SERVER['REQUEST_METHOD'] === 'POST') {
                    $input = json_decode(file_get_contents('php://input'), true);

                    if (!isset($input['first_name'], $input['date_of_birth'], $input['gender'])) {
                        echo json_encode(['success' => false, 'message' => 'Missing required fields']);
                        exit;
                    }

                    $stmt = $pdo->prepare("
                        INSERT INTO patients (first_name, last_name, date_of_birth, gender, email, phone, address, blood_group, emergency_contact)
                        VALUES (:first_name, :last_name, :date_of_birth, :gender, :email, :phone, :address, :blood_group, :emergency_contact)
                    ");
                    $stmt->execute([
                        'first_name' => $input['first_name'],
                        'last_name' => $input['last_name'] ?: null,
                        'date_of_birth' => $input['date_of_birth'],
                        'gender' => $input['gender'],
                        'email' => $input['email'] ?: null,
                        'phone' => $input['phone'] ?: null,
                        'address' => $input['address'] ?: null,
                        'blood_group' => $input['blood_group'] ?: null,
                        'emergency_contact' => $input['emergency_contact'] ?: null
                    ]);
                    echo json_encode(['success' => true, 'message' => 'Patient added successfully']);
                } else {
                    echo json_encode(['success' => false, 'message' => 'Invalid action or method']);
                }
                break;

            case 'rooms':
                if ($action === 'list') {
                    $stmt = $pdo->query("
                        SELECT r.room_id, r.room_number, r.room_type,
                               d.department_name, r.status
                        FROM rooms r
                        LEFT JOIN departments d ON r.department_id = d.department_id
                    ");
                    $rooms = $stmt->fetchAll(PDO::FETCH_ASSOC);
                    echo json_encode(['success' => true, 'data' => $rooms]);
                } elseif ($action === 'countAvailable') {
                    $stmt = $pdo->query("SELECT COUNT(*) as available_rooms FROM rooms WHERE status = 'Available'");
                    $result = $stmt->fetch(PDO::FETCH_ASSOC);
                    echo json_encode(['success' => true, 'data' => $result]);
                } else {
                    echo json_encode(['success' => false, 'message' => 'Invalid action']);
                }
                break;

            case 'staff':
                if ($action === 'list') {
                    $stmt = $pdo->query("
                        SELECT staff_id, first_name, last_name, role, email, phone
                        FROM staff
                    ");
                    $staff = $stmt->fetchAll(PDO::FETCH_ASSOC);
                    echo json_encode(['success' => true, 'data' => $staff]);
                } else {
                    echo json_encode(['success' => false, 'message' => 'Invalid action']);
                }
                break;

            default:
                echo json_encode(['success' => false, 'message' => 'Invalid resource']);
                break;
        }
    } catch (PDOException $e) {
        error_log('Database error: ' . $e->getMessage());
        http_response_code(500);
        echo json_encode(['success' => false, 'message' => 'Database error: ' . $e->getMessage()]);
    }
} else {
    // Serve the index.html file
    include 'index.html';
}
