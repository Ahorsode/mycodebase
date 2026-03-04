<?php

namespace App\Models;

use App\Config\Database;
use PDO;

class ChatMessage
{
    private PDO $db;
    
    public function __construct()
    {
        $this->db = Database::getConnection();
    }
    
    /**
     * Get all messages for an event
     */
    public function getByEvent(int $eventId): array
    {
        $stmt = $this->db->prepare("
            SELECT 
                cm.*,
                u.username as user_name,
                u.full_name,
                CASE 
                    WHEN e.organizer_id = cm.user_id THEN true
                    ELSE false
                END as is_organizer
            FROM chat_messages cm
            LEFT JOIN users u ON cm.user_id = u.user_id
            LEFT JOIN events e ON cm.event_id = e.event_id
            WHERE cm.event_id = :event_id 
                AND cm.is_deleted = 0
            ORDER BY cm.timestamp ASC
        ");
        
        $stmt->execute(['event_id' => $eventId]);
        return $stmt->fetchAll();
    }
    
    /**
     * Find message by ID
     */
    public function findById(int $messageId): ?array
    {
        $stmt = $this->db->prepare("
            SELECT * FROM chat_messages 
            WHERE message_id = :id AND is_deleted = 0
            LIMIT 1
        ");
        
        $stmt->execute(['id' => $messageId]);
        $result = $stmt->fetch();
        
        return $result ?: null;
    }
    
    /**
     * Create a new message
     */
    public function create(array $data): array
    {
        $stmt = $this->db->prepare("
            INSERT INTO chat_messages (event_id, user_id, message)
            VALUES (:event_id, :user_id, :message)
        ");
        
        $stmt->execute([
            'event_id' => $data['event_id'],
            'user_id' => $data['user_id'],
            'message' => $data['message']
        ]);
        
        $messageId = $this->db->lastInsertId();
        return $this->findById($messageId);
    }
    
    /**
     * Pin a message
     */
    public function pin(int $messageId): ?array
    {
        $stmt = $this->db->prepare("
            UPDATE chat_messages 
            SET is_pinned = 1 
            WHERE message_id = :id
        ");
        
        $stmt->execute(['id' => $messageId]);
        return $this->findById($messageId);
    }
    
    /**
     * Unpin a message
     */
    public function unpin(int $messageId): ?array
    {
        $stmt = $this->db->prepare("
            UPDATE chat_messages 
            SET is_pinned = 0 
            WHERE message_id = :id
        ");
        
        $stmt->execute(['id' => $messageId]);
        return $this->findById($messageId);
    }
    
    /**
     * Soft delete a message
     */
    public function delete(int $messageId, int $deletedBy): bool
    {
        $stmt = $this->db->prepare("
            UPDATE chat_messages 
            SET is_deleted = 1, deleted_by = :deleted_by, deleted_at = NOW()
            WHERE message_id = :id
        ");
        
        return $stmt->execute([
            'id' => $messageId,
            'deleted_by' => $deletedBy
        ]);
    }
}
