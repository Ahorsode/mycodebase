<?php
header('Content-Type: application/json');
include 'config.php';

$action = isset($_GET['action']) ? $_GET['action'] : '';

if ($action === 'list') {
    $stmt = $pdo->query("
        SELECT staff_id, first_name, last_name, role, email, phone
        FROM staff
    ");
    $staff = $stmt->fetchAll(PDO::FETCH_ASSOC);
    echo json_encode($staff);
} else {
    echo json_encode(['success' => false, 'message' => 'Invalid action']);
}
?>