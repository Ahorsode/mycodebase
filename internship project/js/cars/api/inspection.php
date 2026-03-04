<?php
header('Content-Type: application/json');
require 'config.php';

$input = json_decode(file_get_contents('php://input'), true);
$conn = getDBConnection();

try {
    if (!isset($input['vehicleId'], $input['damageReport'], $input['userEmail'])) {
        throw new Exception('Missing required fields');
    }

    $stmt = $conn->prepare("INSERT INTO inspections (vehicle_id, damage_report, user_email, created_at) VALUES (?, ?, ?, NOW())");
    $stmt->bind_param("iss", $input['vehicleId'], $input['damageReport'], $input['userEmail']);
    $stmt->execute();

    echo json_encode(['success' => true]);
} catch (Exception $e) {
    http_response_code(400);
    echo json_encode(['success' => false, 'message' => $e->getMessage()]);
}
?>