<?php
header('Content-Type: application/json');
require 'config.php';

$input = json_decode(file_get_contents('php://input'), true);
$conn = getDBConnection();

try {
    if (!isset($input['vehicleId'], $input['userName'], $input['userEmail'], $input['bookingDate'])) {
        throw new Exception('Missing required fields');
    }

    // Check vehicle availability
    $stmt = $conn->prepare("SELECT available FROM vehicles WHERE id = ?");
    $stmt->bind_param("i", $input['vehicleId']);
    $stmt->execute();
    $result = $stmt->get_result();
    $vehicle = $result->fetch_assoc();
    
    if (!$vehicle || !$vehicle['available']) {
        throw new Exception('Vehicle not available');
    }

    // Check promo code
    $discount = 0;
    if (!empty($input['promoCode'])) {
        $stmt = $conn->prepare("SELECT discount FROM promotions WHERE code = ? AND valid_until >= CURDATE()");
        $stmt->bind_param("s", $input['promoCode']);
        $stmt->execute();
        $result = $stmt->get_result();
        $promo = $result->fetch_assoc();
        if ($promo) {
            $discount = $promo['discount'];
        }
    }

    // Simulate payment processing
    $paymentStatus = true;

    if (!$paymentStatus) {
        throw new Exception('Payment failed');
    }

    // Create booking
    $stmt = $conn->prepare("INSERT INTO bookings (vehicle_id, user_name, user_email, booking_date, promo_code, created_at) VALUES (?, ?, ?, ?, ?, NOW())");
    $stmt->bind_param("issss", $input['vehicleId'], $input['userName'], $input['userEmail'], $input['bookingDate'], $input['promoCode']);
    $stmt->execute();
    $ticketId = $conn->insert_id;

    // Update vehicle availability
    $stmt = $conn->prepare("UPDATE vehicles SET available = 0 WHERE id = ?");
    $stmt->bind_param("i", $input['vehicleId']);
    $stmt->execute();

    // Update user if exists or create new
    $stmt = $conn->prepare("INSERT INTO users (email, name, updated_at) VALUES (?, ?, NOW()) ON DUPLICATE KEY UPDATE name = ?, updated_at = NOW()");
    $stmt->bind_param("sss", $input['userEmail'], $input['userName'], $input['userName']);
    $stmt->execute();

    echo json_encode(['success' => true, 'ticketId' => $ticketId]);
} catch (Exception $e) {
    http_response_code(400);
    echo json_encode(['success' => false, 'message' => $e->getMessage()]);
}
?>