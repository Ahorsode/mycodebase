<?php
/**
 * Community Chat & Polls Test Script
 * Tests chat messages and polls functionality
 */

echo "================================================================================\n";
echo "                COMMUNITY CHAT & POLLS - API TEST\n";
echo "================================================================================\n\n";

$BASE_URL = 'http://localhost:8000';
$TEST_EVENT_ID = 1; // Change this to an existing event ID
$TESTS_PASSED = 0;
$TESTS_FAILED = 0;

/**
 * Make HTTP request
 */
function makeRequest($url, $method = 'GET', $data = null, $token = null) {
    $ch = curl_init();
    
    curl_setopt($ch, CURLOPT_URL, $url);
    curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
    curl_setopt($ch, CURLOPT_CUSTOMREQUEST, $method);
    curl_setopt($ch, CURLOPT_TIMEOUT, 5);
    
    $headers = ['Content-Type: application/json'];
    
    if ($token) {
        $headers[] = "Authorization: Bearer $token";
    }
    
    if ($data) {
        curl_setopt($ch, CURLOPT_POSTFIELDS, json_encode($data));
    }
    
    curl_setopt($ch, CURLOPT_HTTPHEADER, $headers);
    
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
function runTest($name, $url, $method = 'GET', $data = null, $token = null, $expectedCode = 200) {
    global $BASE_URL, $TESTS_PASSED, $TESTS_FAILED;
    
    echo "Testing: $name\n";
    echo str_repeat("-", 80) . "\n";
    
    $fullUrl = $BASE_URL . $url;
    echo "URL: $method $fullUrl\n";
    
    $result = makeRequest($fullUrl, $method, $data, $token);
    
    if ($result['error']) {
        echo "[FAIL] Connection error: {$result['error']}\n";
        echo "       Make sure backend server is running on $BASE_URL\n\n";
        $TESTS_FAILED++;
        return false;
    }
    
    if ($result['code'] === $expectedCode) {
        echo "[PASS] HTTP {$result['code']}\n";
        
        $json = json_decode($result['body'], true);
        if ($json) {
            echo "Response: " . json_encode($json, JSON_PRETTY_PRINT) . "\n";
        } else {
            echo "Response: {$result['body']}\n";
        }
        
        echo "\n";
        $TESTS_PASSED++;
        return $json;
    } else {
        echo "[FAIL] Expected HTTP $expectedCode, got HTTP {$result['code']}\n";
        echo "Response: {$result['body']}\n\n";
        $TESTS_FAILED++;
        return false;
    }
}

echo "Starting Community Chat & Polls tests...\n\n";

// Test 1: Get messages for an event (no auth required for reading)
$messages = runTest(
    "Get Chat Messages for Event",
    "/api/events/$TEST_EVENT_ID/messages",
    "GET"
);

// Test 2: Get polls for an event
$polls = runTest(
    "Get Polls for Event",
    "/api/events/$TEST_EVENT_ID/polls",
    "GET"
);

// Test 3: Try to send message without auth (should fail)
runTest(
    "Send Message Without Auth (should fail)",
    "/api/events/$TEST_EVENT_ID/messages",
    "POST",
    ['message' => 'Test message'],
    null,
    401
);

// Test 4: Try to create poll without auth (should fail)
runTest(
    "Create Poll Without Auth (should fail)",
    "/api/events/$TEST_EVENT_ID/polls",
    "POST",
    [
        'question' => 'Test poll?',
        'options' => ['Option 1', 'Option 2']
    ],
    null,
    401
);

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
    echo "Community chat and polls API is working correctly.\n\n";
    
    echo "Next Steps:\n";
    echo "  1. Login to get an auth token\n";
    echo "  2. Test sending messages with auth\n";
    echo "  3. Test creating polls with auth\n";
    echo "  4. Test voting on polls\n";
    echo "  5. Open event-community.html in browser\n\n";
    
    exit(0);
} else {
    echo "✗ SOME TESTS FAILED\n";
    echo "Please check the errors above.\n\n";
    
    echo "Common issues:\n";
    echo "  - Backend server not running: Run START_WITH_XAMPP.bat\n";
    echo "  - MySQL not running: Start MySQL in XAMPP Control Panel\n";
    echo "  - Database tables missing: Import database\\schema.sql\n";
    echo "  - Event ID doesn't exist: Change TEST_EVENT_ID in this script\n\n";
    
    exit(1);
}
