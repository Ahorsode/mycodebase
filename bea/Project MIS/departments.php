<?php
header('Content-Type: application/json');
include 'config.php';

$action = isset($_GET['action']) ? $_GET['action'] : '';

if ($action === 'list') {
    $stmt = $pdo->query("
        SELECT d.department_id, d.department_name, 
               CONCAT(doc.first_name, ' ', doc.last_name) as head_doctor_name, 
               d.description
        FROM departments d
        LEFT JOIN doctors doc ON d.head_doctor_id = doc.doctor_id
    ");
    $departments = $stmt->fetchAll(PDO::FETCH_ASSOC);
    echo json_encode($departments);
} else {
    echo json_encode(['success' => false, 'message' => 'Invalid action']);
}
?>