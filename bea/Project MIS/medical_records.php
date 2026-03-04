<?php
header('Content-Type: application/json');
include 'config.php';

$action = isset($_GET['action']) ? $_GET['action'] : '';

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
    echo json_encode($records);
} else {
    echo json_encode(['success' => false, 'message' => 'Invalid action']);
}
?>