<?php
header('Content-Type: application/json');
include 'config.php';

$action = isset($_GET['action']) ? $_GET['action'] : '';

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
    echo json_encode($admissions);
} elseif ($action === 'countActive') {
    $stmt = $pdo->query("SELECT COUNT(*) as active_admissions FROM admissions WHERE discharge_date IS NULL");
    $result = $stmt->fetch(PDO::FETCH_ASSOC);
    echo json_encode($result);
} else {
    echo json_encode(['success' => false, 'message' => 'Invalid action']);
}
?>