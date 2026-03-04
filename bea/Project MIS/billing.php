<?php
header('Content-Type: application/json');
include 'config.php';

$action = isset($_GET['action']) ? $_GET['action'] : '';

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
    echo json_encode($bills);
} else {
    echo json_encode(['success' => false, 'message' => 'Invalid action']);
}
?>