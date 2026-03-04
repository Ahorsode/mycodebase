<?php
/**
 * Diagnostic Script - Registration & Event Loading
 */

echo "================================================================================\n";
echo "                    DIAGNOSTIC - REGISTRATION & EVENTS\n";
echo "================================================================================\n\n";

$BASE_URL = 'http://localhost:8000';

// Test 1: Check if backend is running
echo "Test 1: Checking Backend Server\n";
echo str_repeat("-", 80) . "\n";

$ch = curl_init("$BASE_URL/health");
curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
curl_setopt($ch, CURLOPT_TIMEOUT, 5);
$response = curl_exec($ch);
$httpCode = curl_getinfo($ch, CURLINFO_HTTP_CODE);
$error = curl_error($ch);
curl_close($ch);

if ($error) {
    echo "[FAIL] Backend server is NOT running\n";
    echo "Error: $error\n";
    echo "Solution: Run START_WITH_XAMPP.bat\n\n";
    exit(1);
} else if ($httpCode === 200) {
    echo "[PASS] Backend server is running\n";
    echo "Response: $response\n\n";
} else {
    echo "[FAIL] Backend returned HTTP $httpCode\n\n";
    exit(1);
}

// Test 2: Check database connection
echo "Test 2: Checking Database Connection\n";
echo str_repeat("-", 80) . "\n";

require_once __DIR__ . '/backend/vendor/autoload.php';

use App\Config\Database;
use Dotenv\Dotenv;

try {
    $dotenv = Dotenv::createImmutable(__DIR__ . '/backend');
    $dotenv->load();
    
    $db = Database::getConnection();
    echo "[PASS] Database connection successful\n\n";
} catch (Exception $e) {
    echo "[FAIL] Database connection failed\n";
    echo "Error: " . $e->getMessage() . "\n";
    echo "Solution: Check backend/.env and start MySQL in XAMPP\n\n";
    exit(1);
}

// Test 3: Check if users table exists
echo "Test 3: Checking Users Table\n";
echo str_repeat("-", 80) . "\n";

try {
    $stmt = $db->query("DESCRIBE users");
    $columns = $stmt->fetchAll(PDO::FETCH_COLUMN);
    echo "[PASS] Users table exists\n";
    echo "Columns: " . implode(', ', $columns) . "\n\n";
} catch (Exception $e) {
    echo "[FAIL] Users table does not exist\n";
    echo "Error: " . $e->getMessage() . "\n";
    echo "Solution: Import database/schema.sql in phpMyAdmin\n\n";
    exit(1);
}

// Test 4: Check if events table exists
echo "Test 4: Checking Events Table\n";
echo str_repeat("-", 80) . "\n";

try {
    $stmt = $db->query("DESCRIBE events");
    $columns = $stmt->fetchAll(PDO::FETCH_COLUMN);
    echo "[PASS] Events table exists\n";
    echo "Columns: " . implode(', ', $columns) . "\n\n";
} catch (Exception $e) {
    echo "[FAIL] Events table does not exist\n";
    echo "Error: " . $e->getMessage() . "\n";
    echo "Solution: Import database/schema.sql in phpMyAdmin\n\n";
    exit(1);
}

// Test 5: Check if there are any events
echo "Test 5: Checking for Events in Database\n";
echo str_repeat("-", 80) . "\n";

try {
    $stmt = $db->query("SELECT COUNT(*) as count FROM events");
    $result = $stmt->fetch();
    $count = $result['count'];
    
    if ($count > 0) {
        echo "[PASS] Found $count events in database\n";
        
        // Show first few events
        $stmt = $db->query("SELECT event_id, title, approval_status FROM events LIMIT 5");
        $events = $stmt->fetchAll();
        echo "\nSample events:\n";
        foreach ($events as $event) {
            echo "  - ID: {$event['event_id']}, Title: {$event['title']}, Status: {$event['approval_status']}\n";
        }
        echo "\n";
    } else {
        echo "[WARN] No events found in database\n";
        echo "Solution: Import database/seeds.sql for sample data\n\n";
    }
} catch (Exception $e) {
    echo "[FAIL] Error querying events\n";
    echo "Error: " . $e->getMessage() . "\n\n";
}

// Test 6: Test registration endpoint
echo "Test 6: Testing Registration Endpoint\n";
echo str_repeat("-", 80) . "\n";

$testUser = [
    'username' => 'testuser_' . time(),
    'email' => 'test_' . time() . '@example.com',
    'password' => 'Test1234',
    'full_name' => 'Test User',
    'role' => 'attendee'
];

$ch = curl_init("$BASE_URL/api/auth/register");
curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
curl_setopt($ch, CURLOPT_POST, true);
curl_setopt($ch, CURLOPT_POSTFIELDS, json_encode($testUser));
curl_setopt($ch, CURLOPT_HTTPHEADER, ['Content-Type: application/json']);
curl_setopt($ch, CURLOPT_TIMEOUT, 10);

$response = curl_exec($ch);
$httpCode = curl_getinfo($ch, CURLINFO_HTTP_CODE);
$error = curl_error($ch);
curl_close($ch);

if ($error) {
    echo "[FAIL] Registration request failed\n";
    echo "Error: $error\n\n";
} else if ($httpCode === 201) {
    echo "[PASS] Registration successful (HTTP 201)\n";
    echo "Response: $response\n\n";
    
    // Clean up test user
    try {
        $stmt = $db->prepare("DELETE FROM users WHERE email = :email");
        $stmt->execute(['email' => $testUser['email']]);
        echo "Test user cleaned up\n\n";
    } catch (Exception $e) {
        echo "Note: Could not clean up test user\n\n";
    }
} else {
    echo "[FAIL] Registration failed (HTTP $httpCode)\n";
    echo "Response: $response\n";
    echo "\nPossible issues:\n";
    echo "  - Check if backend/src/Controllers/AuthController.php exists\n";
    echo "  - Check if backend/src/Models/User.php exists\n";
    echo "  - Check backend server logs for errors\n\n";
}

// Test 7: Test events endpoint
echo "Test 7: Testing Events API Endpoint\n";
echo str_repeat("-", 80) . "\n";

$ch = curl_init("$BASE_URL/api/events");
curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
curl_setopt($ch, CURLOPT_TIMEOUT, 10);

$response = curl_exec($ch);
$httpCode = curl_getinfo($ch, CURLINFO_HTTP_CODE);
$error = curl_error($ch);
curl_close($ch);

if ($error) {
    echo "[FAIL] Events request failed\n";
    echo "Error: $error\n\n";
} else if ($httpCode === 200) {
    echo "[PASS] Events API working (HTTP 200)\n";
    $data = json_decode($response, true);
    if (isset($data['events'])) {
        $eventCount = count($data['events']);
        echo "Found $eventCount events\n";
        echo "Total in DB: " . ($data['total'] ?? 'unknown') . "\n";
        
        if ($eventCount > 0) {
            echo "\nFirst event:\n";
            $firstEvent = $data['events'][0];
            echo "  - ID: " . ($firstEvent['event_id'] ?? 'N/A') . "\n";
            echo "  - Title: " . ($firstEvent['title'] ?? 'N/A') . "\n";
            echo "  - Status: " . ($firstEvent['approval_status'] ?? 'N/A') . "\n";
        }
    }
    echo "\n";
} else {
    echo "[FAIL] Events API failed (HTTP $httpCode)\n";
    echo "Response: $response\n\n";
}

// Test 8: Test frontend can reach backend (CORS)
echo "Test 8: Checking CORS Configuration\n";
echo str_repeat("-", 80) . "\n";

$ch = curl_init("$BASE_URL/api/events");
curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
curl_setopt($ch, CURLOPT_HEADER, true);
curl_setopt($ch, CURLOPT_NOBODY, false);
curl_setopt($ch, CURLOPT_HTTPHEADER, ['Origin: http://localhost:5500']);

$response = curl_exec($ch);
curl_close($ch);

if (strpos($response, 'Access-Control-Allow-Origin') !== false) {
    echo "[PASS] CORS headers are present\n";
    echo "Frontend can communicate with backend\n\n";
} else {
    echo "[WARN] CORS headers might be missing\n";
    echo "This could cause issues when accessing from browser\n\n";
}

// Summary
echo "================================================================================\n";
echo "                           DIAGNOSTIC SUMMARY\n";
echo "================================================================================\n\n";

echo "If all tests passed:\n";
echo "  ✓ Backend is running correctly\n";
echo "  ✓ Database is connected\n";
echo "  ✓ Tables exist\n";
echo "  ✓ Registration endpoint works\n";
echo "  ✓ Events API works\n\n";

echo "If registration still fails in browser:\n";
echo "  1. Open browser console (F12)\n";
echo "  2. Go to Network tab\n";
echo "  3. Try to register\n";
echo "  4. Check the request/response details\n";
echo "  5. Look for error messages\n\n";

echo "If events don't load in browser:\n";
echo "  1. Open browser console (F12)\n";
echo "  2. Check for JavaScript errors\n";
echo "  3. Check Network tab for failed requests\n";
echo "  4. Verify API_CONFIG.BASE_URL in frontend/public/api.js\n";
echo "  5. Make sure you're using Live Server (not file://)\n\n";

echo "Common Solutions:\n";
echo "  - Clear browser cache (Ctrl+Shift+Delete)\n";
echo "  - Use Live Server extension in VS Code\n";
echo "  - Check backend/.env has correct DB credentials\n";
echo "  - Restart backend server\n";
echo "  - Import database/seeds.sql for sample events\n\n";
