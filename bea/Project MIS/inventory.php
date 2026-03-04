<?php
header('Content-Type: application/json');
include 'config.php';

$action = isset($_GET['action']) ? $_GET['action'] : '';

if ($action === 'list') {
    $stmt = $pdo->query("
        SELECT item_id, item_name, item_type, quantity, unit_price, expiry_date
        FROM inventory
    ");
    $items = $stmt->fetchAll(PDO::FETCH_ASSOC);
    echo json_encode($items);
} elseif ($action === 'countLow') {
    $stmt = $pdo->query("SELECT COUNT(*) as low_inventory FROM inventory WHERE quantity < 10");
    $result = $stmt->fetch(PDO::FETCH_ASSOC);
    echo json_encode($result);
} else {
    echo json_encode(['success' => false, 'message' => 'Invalid action']);
}
?>