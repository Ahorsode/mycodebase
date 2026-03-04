<?php

namespace App\Models;

use App\Config\Database;
use PDO;

class Poll
{
    private PDO $db;
    
    public function __construct()
    {
        $this->db = Database::getConnection();
    }
    
    /**
     * Get all polls for an event with vote counts
     */
    public function getByEvent(int $eventId, ?int $userId = null): array
    {
        $stmt = $this->db->prepare("
            SELECT 
                p.*,
                u.username as created_by_name,
                u.full_name as created_by_full_name,
                (SELECT COUNT(*) FROM poll_responses WHERE poll_id = p.poll_id) as total_votes,
                " . ($userId ? "(SELECT COUNT(*) FROM poll_responses WHERE poll_id = p.poll_id AND user_id = :user_id) as user_voted" : "0 as user_voted") . "
            FROM polls p
            LEFT JOIN users u ON p.created_by = u.user_id
            WHERE p.event_id = :event_id
            ORDER BY p.created_at DESC
        ");
        
        $params = ['event_id' => $eventId];
        if ($userId) {
            $params['user_id'] = $userId;
        }
        
        $stmt->execute($params);
        $polls = $stmt->fetchAll();
        
        // Process each poll to add vote statistics
        foreach ($polls as &$poll) {
            $poll['options'] = json_decode($poll['options'], true);
            $poll['vote_counts'] = $this->getVoteCounts($poll['poll_id']);
            
            // Calculate percentages
            $totalVotes = (int) $poll['total_votes'];
            $poll['options_with_stats'] = [];
            
            foreach ($poll['options'] as $index => $option) {
                $votes = $poll['vote_counts'][$index] ?? 0;
                $percentage = $totalVotes > 0 ? round(($votes / $totalVotes) * 100, 1) : 0;
                
                $poll['options_with_stats'][] = [
                    'text' => $option,
                    'votes' => $votes,
                    'percentage' => $percentage
                ];
            }
        }
        
        return $polls;
    }
    
    /**
     * Get vote counts for each option
     */
    private function getVoteCounts(int $pollId): array
    {
        $stmt = $this->db->prepare("
            SELECT selected_option, COUNT(*) as count
            FROM poll_responses
            WHERE poll_id = :poll_id
            GROUP BY selected_option
        ");
        
        $stmt->execute(['poll_id' => $pollId]);
        $results = $stmt->fetchAll();
        
        $counts = [];
        foreach ($results as $result) {
            $counts[$result['selected_option']] = (int) $result['count'];
        }
        
        return $counts;
    }
    
    /**
     * Find poll by ID
     */
    public function findById(int $pollId): ?array
    {
        $stmt = $this->db->prepare("
            SELECT * FROM polls WHERE poll_id = :id LIMIT 1
        ");
        
        $stmt->execute(['id' => $pollId]);
        $result = $stmt->fetch();
        
        return $result ?: null;
    }
    
    /**
     * Create a new poll
     */
    public function create(array $data): array
    {
        $stmt = $this->db->prepare("
            INSERT INTO polls (event_id, question, options, created_by)
            VALUES (:event_id, :question, :options, :created_by)
        ");
        
        $stmt->execute([
            'event_id' => $data['event_id'],
            'question' => $data['question'],
            'options' => $data['options'],
            'created_by' => $data['created_by']
        ]);
        
        $pollId = $this->db->lastInsertId();
        return $this->findById($pollId);
    }
    
    /**
     * Vote on a poll
     */
    public function vote(int $pollId, int $userId, int $optionIndex): array
    {
        // Check if poll exists and is active
        $poll = $this->findById($pollId);
        if (!$poll) {
            throw new \Exception('Poll not found');
        }
        
        if (!$poll['is_active']) {
            throw new \Exception('Poll is closed');
        }
        
        // Check if user already voted
        $stmt = $this->db->prepare("
            SELECT * FROM poll_responses 
            WHERE poll_id = :poll_id AND user_id = :user_id
        ");
        $stmt->execute(['poll_id' => $pollId, 'user_id' => $userId]);
        
        if ($stmt->fetch()) {
            throw new \Exception('You have already voted on this poll');
        }
        
        // Validate option index
        $options = json_decode($poll['options'], true);
        if ($optionIndex < 0 || $optionIndex >= count($options)) {
            throw new \Exception('Invalid option index');
        }
        
        // Record vote
        $stmt = $this->db->prepare("
            INSERT INTO poll_responses (poll_id, user_id, selected_option)
            VALUES (:poll_id, :user_id, :selected_option)
        ");
        
        $stmt->execute([
            'poll_id' => $pollId,
            'user_id' => $userId,
            'selected_option' => $optionIndex
        ]);
        
        return [
            'success' => true,
            'message' => 'Vote recorded successfully'
        ];
    }
    
    /**
     * Toggle poll active status
     */
    public function toggle(int $pollId): ?array
    {
        $stmt = $this->db->prepare("
            UPDATE polls 
            SET is_active = NOT is_active 
            WHERE poll_id = :id
        ");
        
        $stmt->execute(['id' => $pollId]);
        return $this->findById($pollId);
    }
}
