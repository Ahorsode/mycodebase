<?php

namespace App\Controllers;

use App\Models\ChatMessage;
use App\Utils\Security;

class ChatController
{
    /**
     * Get all messages for an event
     */
    public static function getMessages(int $eventId): void
    {
        $chatModel = new ChatMessage();
        $messages = $chatModel->getByEvent($eventId);
        
        echo json_encode(['messages' => $messages]);
    }
    
    /**
     * Send a message
     */
    public static function sendMessage(int $eventId): void
    {
        $currentUser = Security::requireAuth();
        
        $data = json_decode(file_get_contents('php://input'), true);
        
        if (!$data || !isset($data['message'])) {
            http_response_code(400);
            echo json_encode(['error' => 'Message is required']);
            return;
        }
        
        try {
            $chatModel = new ChatMessage();
            $message = $chatModel->create([
                'event_id' => $eventId,
                'user_id' => (int) $currentUser->sub,
                'message' => $data['message']
            ]);
            
            http_response_code(201);
            echo json_encode($message);
        } catch (\Exception $e) {
            http_response_code(500);
            echo json_encode(['error' => 'Failed to send message']);
        }
    }
    
    /**
     * Pin a message (organizer/admin only)
     */
    public static function pinMessage(int $eventId, int $messageId): void
    {
        $currentUser = Security::requireAuth();
        
        // TODO: Check if user is organizer of this event or admin
        
        try {
            $chatModel = new ChatMessage();
            $message = $chatModel->pin($messageId);
            
            echo json_encode($message);
        } catch (\Exception $e) {
            http_response_code(500);
            echo json_encode(['error' => 'Failed to pin message']);
        }
    }
    
    /**
     * Unpin a message
     */
    public static function unpinMessage(int $eventId, int $messageId): void
    {
        $currentUser = Security::requireAuth();
        
        try {
            $chatModel = new ChatMessage();
            $message = $chatModel->unpin($messageId);
            
            echo json_encode($message);
        } catch (\Exception $e) {
            http_response_code(500);
            echo json_encode(['error' => 'Failed to unpin message']);
        }
    }
    
    /**
     * Delete a message
     */
    public static function deleteMessage(int $eventId, int $messageId): void
    {
        $currentUser = Security::requireAuth();
        
        $chatModel = new ChatMessage();
        $message = $chatModel->findById($messageId);
        
        if (!$message) {
            http_response_code(404);
            echo json_encode(['error' => 'Message not found']);
            return;
        }
        
        // Check if user owns the message or is admin
        if ($message['user_id'] != $currentUser->sub && $currentUser->role !== 'admin') {
            http_response_code(403);
            echo json_encode(['error' => 'You do not have permission to delete this message']);
            return;
        }
        
        try {
            $chatModel->delete($messageId, (int) $currentUser->sub);
            http_response_code(204);
        } catch (\Exception $e) {
            http_response_code(500);
            echo json_encode(['error' => 'Failed to delete message']);
        }
    }
}
