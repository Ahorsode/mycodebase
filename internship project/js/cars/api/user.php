<?php
header('Content-Type: application/json');
require 'config.php';

$conn = getDBConnection();

try {
    $email = $_GET['email'] ?? '';
    if (!$email) {
        throw new Exception('Email required');
    }

    $stmt = $conn->prepare("SELECT name, email FROM users WHERE email = ?");
    $stmt->bind_param("s", $email);
    $stmt->execute();
    $result = $stmt->get_result();
    $user = $result->fetch_assoc();
    
    if (!$user) {
        throw new Exception('User not found');
    }

    $stmt = $conn->prepare("SELECT b.id, v.name as vehicle_name, b.booking_date 
                           FROM bookings b 
                           JOIN vehicles v ON b.vehicle_id = v.id 
                           WHERE b.user_email = ?");
    $stmt->bind_param("s", $email);
    $stmt->execute();
    $result = $stmt->get_result();
    $bookings = $result->fetch_all(MYSQLI_ASSOC);

    echo json_encode([
        'name' => $user['name'],
        'email' => $user['email'],
        'bookings' => $bookings
    ]);
} catch (Exception $e) {
    http_response_code(400);
    echo json_encode(['success' => false, 'message' => $e->getMessage()]);
}
?>