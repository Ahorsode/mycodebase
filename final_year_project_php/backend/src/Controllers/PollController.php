<?php

namespace App\Controllers;

use App\Models\Poll;
use App\Utils\Security;

class PollController
{
    /**
     * Get all polls for an event
     */
    public static function getPolls(int $eventId): void
    {
        $pollModel = new Poll();
        $polls = $pollModel->getByEvent($eventId);
        
        echo json_encode(['polls' => $polls]);
    }
    
    /**
     * Create a poll (organizer/admin only)
     */
    public static function createPoll(int $eventId): void
    {
        $currentUser = Security::requireAuth();
        
        // TODO: Check if user is organizer of this event or admin
        
        $data = json_decode(file_get_contents('php://input'), true);
        
        if (!$data || !isset($data['question'], $data['options'])) {
            http_response_code(400);
            echo json_encode(['error' => 'Question and options are required']);
            return;
        }
        
        if (!is_array($data['options']) || count($data['options']) < 2) {
            http_response_code(400);
            echo json_encode(['error' => 'At least 2 options are required']);
            return;
        }
        
        try {
            $pollModel = new Poll();
            $poll = $pollModel->create([
                'event_id' => $eventId,
                'question' => $data['question'],
                'options' => json_encode($data['options']),
                'created_by' => (int) $currentUser->sub
            ]);
            
            http_response_code(201);
            echo json_encode($poll);
        } catch (\Exception $e) {
            http_response_code(500);
            echo json_encode(['error' => 'Failed to create poll']);
        }
    }
    
    /**
     * Vote on a poll
     */
    public static function vote(int $eventId, int $pollId): void
    {
        $currentUser = Security::requireAuth();
        
        $data = json_decode(file_get_contents('php://input'), true);
        
        if (!$data || !isset($data['option_index'])) {
            http_response_code(400);
            echo json_encode(['error' => 'Option index is required']);
            return;
        }
        
        try {
            $pollModel = new Poll();
            $result = $pollModel->vote($pollId, (int) $currentUser->sub, (int) $data['option_index']);
            
            echo json_encode($result);
        } catch (\Exception $e) {
            http_response_code(400);
            echo json_encode(['error' => $e->getMessage()]);
        }
    }
    
    /**
     * Close/reopen a poll (organizer/admin only)
     */
    public static function togglePoll(int $eventId, int $pollId): void
    {
        $currentUser = Security::requireAuth();
        
        // TODO: Check if user is organizer of this event or admin
        
        try {
            $pollModel = new Poll();
            $poll = $pollModel->toggle($pollId);
            
            echo json_encode($poll);
        } catch (\Exception $e) {
            http_response_code(500);
            echo json_encode(['error' => 'Failed to toggle poll']);
        }
    }
}
