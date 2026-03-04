<?php
header('Content-Type: application/json');
include 'config.php';

$action = isset($_GET['action']) ? $_GET['action'] : '';

if ($action === 'list') {
    $stmt = $pdo->query("
        SELECT r.room_id, r.room_number, r.room_type, 
               d.department_name, r.status
        FROM rooms r
        LEFT JOIN departments d ON r.department_id = d.department_id
    ");
    $rooms = $stmt->fetchAll(PDO::FETCH_ASSOC);
    echo json_encode($rooms);
} elseif ($action === 'countAvailable') {
    $stmt = $pdo->query("SELECT COUNT(*) as available_rooms FROM rooms WHERE status = 'Available'");
    $result = $stmt->fetch(PDO::FETCH_ASSOC);
    echo json_encode($result);
} else {
    echo json_encode(['success' => false, 'message' => 'Invalid action']);
}
?>