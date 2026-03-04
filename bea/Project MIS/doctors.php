<?php
header('Content-Type: application/json');
include 'config.php';

$action = isset($_GET['action']) ? $_GET['action'] : '';

if ($action === 'list') {
    $stmt = $pdo->query("
        SELECT d.doctor_id, d.first_name, d.last_name, d.specialty, 
               dep.department_name, d.email, d.phone
        FROM doctors d
        LEFT JOIN departments dep ON d.department_id = dep.department_id
    ");
    $doctors = $stmt->fetchAll(PDO::FETCH_ASSOC);
    echo json_encode($doctors);
} elseif ($action === 'add' && $_SERVER['REQUEST_METHOD'] === 'POST') {
    $input = json_decode(file_get_contents('php://input'), true);

    if (!isset($input['first_name'], $input['last_name'], $input['email'])) {
        echo json_encode(['success' => false, 'message' => 'Missing required fields']);
        exit;
    }

    try {
        $stmt = $pdo->prepare("
            INSERT INTO doctors (first_name, last_name, specialty, department_id, email, phone, hire_date)
            VALUES (:first_name, :last_name, :specialty, :department_id, :email, :phone, CURDATE())
        ");
        $stmt->execute([
            'first_name' => $input['first_name'],
            'last_name' => $input['last_name'],
            'specialty' => $input['specialty'] ?: null,
            'department_id' => $input['department_id'] ?: null,
            'email' => $input['email'],
            'phone' => $input['phone'] ?: null
        ]);
        echo json_encode(['success' => true]);
    } catch (PDOException $e) {
        echo json_encode(['success' => false, 'message' => $e->getMessage()]);
    }
} else {
    echo json_encode(['success' => false, 'message' => 'Invalid action']);
}
?>