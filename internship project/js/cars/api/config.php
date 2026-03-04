<?php
// Database configuration
define('DB_HOST', 'localhost');
define('DB_NAME', 'car_booking');
define('DB_USER', 'root');
define('DB_PASS', '');

// Establish database connection
function getDBConnection() {
    static $conn = null;
    if ($conn === null) {
        $conn = new mysqli(DB_HOST, DB_USER, DB_PASS, DB_NAME);
        if ($conn->connect_error) {
            die("Connection failed: " . $conn->connect_error);
        }
        $conn->set_charset("utf8");
    }
    return $conn;
}
?>