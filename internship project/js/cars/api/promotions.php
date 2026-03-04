<?php
header('Content-Type: application/json');
require 'config.php';

$conn = getDBConnection();

try {
    $result = $conn->query("SELECT code, discount, valid_until FROM promotions WHERE valid_until >= CURDATE()");
    $promotions = $result->fetch_all(MYSQLI_ASSOC);
    echo json_encode($promotions);
} catch (Exception $e) {
    http_response_code(500);
    echo json_encode(['success' => false, 'message' => $e->getMessage()]);
}
?>