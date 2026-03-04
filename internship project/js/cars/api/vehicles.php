<?php
header('Content-Type: application/json');
require 'config.php';

$conn = getDBConnection();

try {
    $query = $_GET['query'] ?? '';
    $type = $_GET['type'] ?? '';

    $sql = "SELECT id, name, type, image, available FROM vehicles WHERE name LIKE ?";
    $params = ["%$query%"];
    
    if ($type) {
        $sql .= " AND type = ?";
        $params[] = $type;
    }

    $stmt = $conn->prepare($sql);
    $types = str_repeat('s', count($params));
    $stmt->bind_param($types, ...$params);
    $stmt->execute();
    $result = $stmt->get_result();
    $vehicles = $result->fetch_all(MYSQLI_ASSOC);

    echo json_encode($vehicles);
} catch (Exception $e) {
    http_response_code(500);
    echo json_encode(['success' => false, 'message' => $e->getMessage()]);
}
?>