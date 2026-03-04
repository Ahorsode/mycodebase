<?php
header('Content-Type: application/json');
require 'config.php';

$conn = getDBConnection();

try {
    // Get vehicles
    $result = $conn->query("SELECT id, name FROM vehicles");
    $vehicles = $result->fetch_all(MYSQLI_ASSOC);
    
    // Simulate GPS data
    $gpsData = array_map(function ($vehicle) {
        return [
            'vehicle_id' => $vehicle['id'],
            'name' => $vehicle['name'],
            'latitude' => rand(-90, 90),
            'longitude' => rand(-180, 180),
            'status' => 'Active'
        ];
    }, $vehicles);
    
    echo json_encode($gpsData);
} catch (Exception $e) {
    http_response_code(500);
    echo json_encode(['success' => false, 'message' => $e->getMessage()]);
}
?>