<?php
header('Content-Type: application/json');
require 'config.php';

$conn = getDBConnection();

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $input = json_decode(file_get_contents('php://input'), true);
    try {
        if (!isset($input['vehicleId'], $input['rating'], $input['comment'], $input['userEmail'])) {
            throw new Exception('Missing required fields');
        }

        $stmt = $conn->prepare("INSERT INTO reviews (vehicle_id, rating, comment, user_email, created_at) VALUES (?, ?, ?, ?, NOW())");
        $stmt->bind_param("iiss", $input['vehicleId'], $input['rating'], $input['comment'], $input['userEmail']);
        $stmt->execute();

        echo json_encode(['success' => true]);
    } catch (Exception $e) {
        http_response_code(400);
        echo json_encode(['success' => false, 'message' => $e->getMessage()]);
    }
} else {
    try {
        $result = $conn->query("SELECT r.*, v.name as vehicle_name FROM reviews r JOIN vehicles v ON r.vehicle_id = v.id");
        $reviews = $result->fetch_all(MYSQLI_ASSOC);
        echo json_encode($reviews);
    } catch (Exception $e) {
        http_response_code(500);
        echo json_encode(['success' => false, 'message' => $e->getMessage()]);
    }
}
?>