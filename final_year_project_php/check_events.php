<?php
require __DIR__ . '/backend/vendor/autoload.php';

use App\Config\Database;
use Dotenv\Dotenv;

$dotenv = Dotenv::createImmutable(__DIR__ . '/backend');
$dotenv->load();

try {
    $db = Database::getConnection();
    
    // Check if events table exists
    $stmt = $db->query("SHOW TABLES LIKE 'events'");
    if ($stmt->rowCount() === 0) {
        echo "ERROR: Events table does not exist!\n";
        echo "Solution: Import database/schema.sql in phpMyAdmin\n";
        exit(1);
    }
    
    // Count events
    $stmt = $db->query("SELECT COUNT(*) as count FROM events");
    $result = $stmt->fetch();
    $count = $result['count'];
    
    echo "Events table exists: YES\n";
    echo "Events count: $count\n\n";
    
    if ($count === 0) {
        echo "WARNING: No events in database!\n";
        echo "Solution: Import database/seeds.sql for sample data\n\n";
        echo "Or create events manually through the app.\n";
    } else {
        echo "Sample events:\n";
        $stmt = $db->query("SELECT event_id, title, approval_status FROM events LIMIT 3");
        while ($event = $stmt->fetch()) {
            echo "  - ID: {$event['event_id']}, Title: {$event['title']}, Status: {$event['approval_status']}\n";
        }
    }
    
} catch (Exception $e) {
    echo "ERROR: " . $e->getMessage() . "\n";
    exit(1);
}
