<?php
header('Content-Type: application/json');
include 'config.php';

$action = isset($_GET['action']) ? $_GET['action'] : '';

if ($action === 'list') {
    $stmt = $pdo->query("
        SELECT patient_id, first_name, last_name, date_of_birth, gender, email, phone, address, blood_group, emergency_contact
        FROM patients
    ");
    $patients = $stmt->fetchAll(PDO::FETCH_ASSOC);
    echo json_encode($patients);
} elseif ($action === 'count') {
    $stmt = $pdo->query("SELECT COUNT(*) as total_patients FROM patients");
    $result = $stmt->fetch(PDO::FETCH_ASSOC);
    echo json_encode($result);
} elseif ($action === 'add' && $_SERVER['REQUEST_METHOD'] === 'POST') {
    $input = json_decode(file_get_contents('php://input'), true);

    if (!isset($input['first_name'], $input['date_of_birth'], $input['gender'])) {
        echo json_encode(['success' => false, 'message' => 'Missing required fields']);
        exit;
    }

    try {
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
        echo json_encode(['success' => true]);
    } catch (PDOException $e) {
        echo json_encode(['success' => false, 'message' => $e->getMessage()]);
    }
} else {
    echo json_encode(['success' => false, 'message' => 'Invalid action']);
}
?>