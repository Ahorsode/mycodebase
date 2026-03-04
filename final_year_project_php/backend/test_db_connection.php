<?php
/**
 * Database Connection Test Script
 * Run this to verify your database connection
 */

// Load environment variables
require_once __DIR__ . '/vendor/autoload.php';

use Dotenv\Dotenv;

$dotenv = Dotenv::createImmutable(__DIR__);
$dotenv->load();

echo "================================================================================\n";
echo "DATABASE CONNECTION TEST\n";
echo "================================================================================\n\n";

// Get database configuration
$host = $_ENV['DB_HOST'] ?? getenv('DB_HOST') ?: 'localhost';
$port = $_ENV['DB_PORT'] ?? getenv('DB_PORT') ?: '3306';
$dbname = $_ENV['DB_NAME'] ?? getenv('DB_NAME') ?: 'prestige_events';
$username = $_ENV['DB_USER'] ?? getenv('DB_USER') ?: 'root';
$password = $_ENV['DB_PASSWORD'] ?? getenv('DB_PASSWORD') ?: '';

echo "Configuration:\n";
echo "  Host: $host\n";
echo "  Port: $port\n";
echo "  Database: $dbname\n";
echo "  Username: $username\n";
echo "  Password: " . (empty($password) ? "[EMPTY]" : "[SET]") . "\n\n";

echo "Testing connection...\n\n";

try {
    // Test connection without database first
    $dsn = "mysql:host={$host};port={$port};charset=utf8mb4";
    $pdo = new PDO($dsn, $username, $password, [
        PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION
    ]);
    
    echo "✓ Successfully connected to MySQL server\n\n";
    
    // Check if database exists
    $stmt = $pdo->query("SHOW DATABASES LIKE '$dbname'");
    $dbExists = $stmt->fetch();
    
    if ($dbExists) {
        echo "✓ Database '$dbname' exists\n\n";
        
        // Connect to the specific database
        $dsn = "mysql:host={$host};port={$port};dbname={$dbname};charset=utf8mb4";
        $pdo = new PDO($dsn, $username, $password, [
            PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
            PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC
        ]);
        
        echo "✓ Successfully connected to database '$dbname'\n\n";
        
        // Check tables
        $stmt = $pdo->query("SHOW TABLES");
        $tables = $stmt->fetchAll(PDO::FETCH_COLUMN);
        
        if (count($tables) > 0) {
            echo "✓ Found " . count($tables) . " tables:\n";
            foreach ($tables as $table) {
                echo "  - $table\n";
            }
            echo "\n";
            
            // Check users table
            if (in_array('users', $tables)) {
                $stmt = $pdo->query("SELECT COUNT(*) as count FROM users");
                $result = $stmt->fetch();
                echo "✓ Users table has {$result['count']} records\n";
            }
            
            // Check events table
            if (in_array('events', $tables)) {
                $stmt = $pdo->query("SELECT COUNT(*) as count FROM events");
                $result = $stmt->fetch();
                echo "✓ Events table has {$result['count']} records\n";
            }
            
            echo "\n";
            echo "================================================================================\n";
            echo "✓ DATABASE CONNECTION SUCCESSFUL!\n";
            echo "================================================================================\n";
            
        } else {
            echo "⚠ WARNING: Database exists but has no tables\n\n";
            echo "To import the schema, run:\n";
            echo "  mysql -u $username -p $dbname < database/schema.sql\n\n";
            echo "================================================================================\n";
            echo "DATABASE CONNECTION OK (but schema not imported)\n";
            echo "================================================================================\n";
        }
        
    } else {
        echo "✗ Database '$dbname' does not exist\n\n";
        echo "To create the database, run:\n";
        echo "  mysql -u $username -p -e \"CREATE DATABASE $dbname CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;\"\n\n";
        echo "Then import the schema:\n";
        echo "  mysql -u $username -p $dbname < database/schema.sql\n\n";
        echo "================================================================================\n";
        echo "✗ DATABASE NOT FOUND\n";
        echo "================================================================================\n";
        exit(1);
    }
    
} catch (PDOException $e) {
    echo "✗ CONNECTION FAILED\n\n";
    echo "Error: " . $e->getMessage() . "\n\n";
    
    echo "Common solutions:\n";
    echo "1. Check MySQL is running:\n";
    echo "   net start | findstr MySQL\n\n";
    echo "2. Verify credentials in backend/.env:\n";
    echo "   DB_HOST=$host\n";
    echo "   DB_PORT=$port\n";
    echo "   DB_USER=$username\n";
    echo "   DB_PASSWORD=[your password]\n\n";
    echo "3. Test MySQL connection:\n";
    echo "   mysql -u $username -p\n\n";
    echo "4. Check if MySQL is listening on port $port:\n";
    echo "   netstat -an | findstr :$port\n\n";
    
    echo "================================================================================\n";
    echo "✗ DATABASE CONNECTION FAILED\n";
    echo "================================================================================\n";
    exit(1);
}
