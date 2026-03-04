<?php

require_once __DIR__ . '/../vendor/autoload.php';

use App\Router;
use App\Controllers\AuthController;
use App\Controllers\EventController;
use App\Controllers\ChatController;
use App\Controllers\PollController;
use App\Config\Settings;
use Dotenv\Dotenv;

// Load environment variables
$dotenv = Dotenv::createImmutable(__DIR__ . '/..');
$dotenv->load();

// Set headers for CORS
header('Content-Type: application/json');

// Get the origin from the request
$origin = $_SERVER['HTTP_ORIGIN'] ?? '';
$allowedOrigins = Settings::getAllowedOrigins();

// Allow file:// protocol for local development
if (strpos($origin, 'file://') === 0 || in_array($origin, $allowedOrigins)) {
    header('Access-Control-Allow-Origin: ' . ($origin ?: '*'));
} else {
    header('Access-Control-Allow-Origin: *');
}

header('Access-Control-Allow-Methods: GET, POST, PUT, PATCH, DELETE, OPTIONS');
header('Access-Control-Allow-Headers: Content-Type, Authorization');
header('Access-Control-Allow-Credentials: true');

// Handle preflight requests
if ($_SERVER['REQUEST_METHOD'] === 'OPTIONS') {
    http_response_code(200);
    exit;
}

// Error handling
set_error_handler(function ($errno, $errstr, $errfile, $errline) {
    if (Settings::isDebug()) {
        error_log("Error: $errstr in $errfile on line $errline");
    }
});

set_exception_handler(function ($exception) {
    http_response_code(500);
    if (Settings::isDebug()) {
        echo json_encode([
            'error' => $exception->getMessage(),
            'file' => $exception->getFile(),
            'line' => $exception->getLine()
        ]);
    } else {
        echo json_encode(['error' => 'Internal server error']);
    }
});

// Create router
$router = new Router();

// Root endpoint
$router->get('/', function () {
    echo json_encode([
        'message' => 'Welcome to Prestige Events API',
        'version' => Settings::getAppVersion(),
        'status' => 'running'
    ]);
});

// Health check
$router->get('/health', function () {
    echo json_encode([
        'status' => 'healthy',
        'database' => 'connected'
    ]);
});

// Auth routes
$router->post('/api/auth/register', [AuthController::class, 'register']);
$router->post('/api/auth/login', [AuthController::class, 'login']);
$router->post('/api/auth/login/json', [AuthController::class, 'login']);
$router->get('/api/auth/profile', [AuthController::class, 'getProfile']);

// Event routes
$router->get('/api/events', [EventController::class, 'getAll']);
$router->get('/api/events/{id}', [EventController::class, 'getById']);
$router->post('/api/events', [EventController::class, 'create']);
$router->put('/api/events/{id}', [EventController::class, 'update']);
$router->delete('/api/events/{id}', [EventController::class, 'delete']);
$router->patch('/api/events/{id}/approve', [EventController::class, 'approve']);
$router->get('/api/events/organizer/my-events', [EventController::class, 'getMyEvents']);

// Chat routes
$router->get('/api/events/{id}/messages', [ChatController::class, 'getMessages']);
$router->post('/api/events/{id}/messages', [ChatController::class, 'sendMessage']);
$router->post('/api/events/{id}/messages/{messageId}/pin', [ChatController::class, 'pinMessage']);
$router->post('/api/events/{id}/messages/{messageId}/unpin', [ChatController::class, 'unpinMessage']);
$router->delete('/api/events/{id}/messages/{messageId}', [ChatController::class, 'deleteMessage']);

// Poll routes
$router->get('/api/events/{id}/polls', [PollController::class, 'getPolls']);
$router->post('/api/events/{id}/polls', [PollController::class, 'createPoll']);
$router->post('/api/events/{id}/polls/{pollId}/vote', [PollController::class, 'vote']);
$router->patch('/api/events/{id}/polls/{pollId}/toggle', [PollController::class, 'togglePoll']);

// Dispatch the request
$router->dispatch();
