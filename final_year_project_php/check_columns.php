<?php
require __DIR__ . '/backend/vendor/autoload.php';

use App\Config\Database;
use Dotenv\Dotenv;

$dotenv = Dotenv::createImmutable(__DIR__ . '/backend');
$dotenv->load();

$db = Database::getConnection();
$stmt = $db->query('DESCRIBE events');

echo "Events table columns:\n";
echo str_repeat("-", 50) . "\n";
while ($row = $stmt->fetch()) {
    echo $row['Field'] . " (" . $row['Type'] . ")\n";
}
