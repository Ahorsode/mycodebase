<?php
/**
 * API Test Script
 * Tests all major API endpoints and functionality
 */

echo "================================================================================\n";
echo "                    PRESTIGE EVENTS - API TEST\n";
echo "================================================================================\n\n";

// Configuration
$BASE_URL = 'http://localhost:8000';
$TESTS_PASSED = 0;
$TESTS_FAILED = 0;

/**
 * Make HTTP request
 */
function makeRequest($url, $method = 'GET', $data = null, $headers = []) {
    $ch = curl_init();
    
    curl_setopt($ch, CURLOPT_URL, $url);
    curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
    curl_setopt($ch, CURLOPT_CUSTOMREQUEST, $method);
    curl_setopt($ch, CURLOPT_TIMEOUT, 5);
    
    if ($data) {
        curl_setopt($ch, CURLOPT_POSTFIELDS, json_encode($data));
        $headers[] = 'Content-Type: application/json';
    }
    
    if (!empty($headers)) {
        curl_setopt($ch, CURLOPT_HTTPHEADER, $headers);
    }
    
    $response = curl_exec($ch);
    $httpCode = curl_getinfo($ch, CURLINFO_HTTP_CODE);
    $error = curl_error($ch);
    
    curl_close($ch);
    
    return [
        'success' => !$error && $httpCode < 400,
        'code' => $httpCode,
        'body' => $response,
        'error' => $error
    ];
}

/**
 * Run a test
 */
function runTest($name, $url, $method = 'GET', $data = null, $expectedCode = 200) {
    global $BASE_URL, $TESTS_PASSED, $TESTS_FAILED;
    
    echo "Testing: $name\n";
    echo str_repeat("-", 80) . "\n";
    
    $fullUrl = $BASE_URL . $url;
    echo "URL: $method $fullUrl\n";
    
    $result = makeRequest($fullUrl, $method, $data);
    
    if ($result['error']) {
        echo "[FAIL] Connection error: {$result['error']}\n";
        echo "       Make sure backend server is running on $BASE_URL\n\n";
        $TESTS_FAILED++;
        return false;
    }
    
    if ($result['code'] === $expectedCode) {
        echo "[PASS] HTTP {$result['code']}\n";
        
        // Try to decode JSON response
        $json = json_decode($result['body'], true);
        if ($json) {
            echo "Response: " . json_encode($json, JSON_PRETTY_PRINT) . "\n";
        } else {
            echo "Response: {$result['body']}\n";
        }
        
        echo "\n";
        $TESTS_PASSED++;
        return true;
    } else {
        echo "[FAIL] Expected HTTP $expectedCode, got HTTP {$result['code']}\n";
        echo "Response: {$result['body']}\n\n";
        $TESTS_FAILED++;
        return false;
    }
}

// Start tests
echo "Starting API tests...\n\n";

// Test 1: Health check
runTest(
    "Health Check Endpoint",
    "/health",
    "GET"
);

// Test 2: Root endpoint
runTest(
    "Root API Endpoint",
    "/",
    "GET"
);

// Test 3: Get all events
runTest(
    "Get All Events",
    "/api/events",
    "GET"
);

// Test 4: Get events with filter (approved only)
runTest(
    "Get Approved Events",
    "/api/events?status=approved",
    "GET"
);

// Test 5: Get events with pagination
runTest(
    "Get Events with Pagination",
    "/api/events?page=1&page_size=5",
    "GET"
);

// Test 6: Search events
runTest(
    "Search Events",
    "/api/events?search=event",
    "GET"
);

// Test 7: Get single event (if exists)
echo "Testing: Get Single Event\n";
echo str_repeat("-", 80) . "\n";
$eventsResult = makeRequest($BASE_URL . "/api/events");
if ($eventsResult['success']) {
    $eventsData = json_decode($eventsResult['body'], true);
    if (!empty($eventsData['events'])) {
        $firstEventId = $eventsData['events'][0]['event_id'];
        runTest(
            "Get Event by ID",
            "/api/events/$firstEventId",
            "GET"
        );
    } else {
        echo "[SKIP] No events found in database\n";
        echo "       Import database\\seeds.sql for sample data\n\n";
    }
} else {
    echo "[SKIP] Could not fetch events list\n\n";
}

// Test 8: Register endpoint (should fail without data)
runTest(
    "Register Endpoint (without data - should fail)",
    "/api/auth/register",
    "POST",
    null,
    400
);

// Test 9: Login endpoint (should fail without data)
runTest(
    "Login Endpoint (without data - should fail)",
    "/api/auth/login",
    "POST",
    null,
    400
);

// Test 10: Test CORS headers
echo "Testing: CORS Headers\n";
echo str_repeat("-", 80) . "\n";
$ch = curl_init();
curl_setopt($ch, CURLOPT_URL, $BASE_URL . "/health");
curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
curl_setopt($ch, CURLOPT_HEADER, true);
curl_setopt($ch, CURLOPT_NOBODY, false);
$response = curl_exec($ch);
curl_close($ch);

if (strpos($response, 'Access-Control-Allow-Origin') !== false) {
    echo "[PASS] CORS headers present\n\n";
    $TESTS_PASSED++;
} else {
    echo "[FAIL] CORS headers missing\n\n";
    $TESTS_FAILED++;
}

// Summary
echo "================================================================================\n";
echo "                           TEST SUMMARY\n";
echo "================================================================================\n\n";

$total = $TESTS_PASSED + $TESTS_FAILED;
echo "Total Tests: $total\n";
echo "Passed:      $TESTS_PASSED\n";
echo "Failed:      $TESTS_FAILED\n";
echo "Success Rate: " . ($total > 0 ? round(($TESTS_PASSED / $total) * 100, 2) : 0) . "%\n\n";

if ($TESTS_FAILED === 0) {
    echo "✓ ALL TESTS PASSED!\n";
    echo "Your API is working correctly.\n\n";
    exit(0);
} else {
    echo "✗ SOME TESTS FAILED\n";
    echo "Please check the errors above.\n\n";
    
    echo "Common issues:\n";
    echo "  - Backend server not running: Run START_WITH_XAMPP.bat\n";
    echo "  - MySQL not running: Start MySQL in XAMPP Control Panel\n";
    echo "  - Database not created: Import database\\schema.sql\n";
    echo "  - No data: Import database\\seeds.sql\n\n";
    
    exit(1);
}
