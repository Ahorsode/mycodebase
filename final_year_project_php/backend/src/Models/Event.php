<?php

namespace App\Models;

use App\Config\Database;
use PDO;

class Event
{
    private PDO $db;
    
    public function __construct()
    {
        $this->db = Database::getConnection();
    }
    
    /**
     * Find event by ID
     */
    public function findById(int $id): ?array
    {
        $stmt = $this->db->prepare("
            SELECT e.*, u.username as organizer_username, u.full_name as organizer_name
            FROM events e
            LEFT JOIN users u ON e.organizer_id = u.user_id
            WHERE e.event_id = :id
            LIMIT 1
        ");
        $stmt->execute(['id' => $id]);
        $result = $stmt->fetch();
        
        return $result ?: null;
    }
    
    /**
     * Get all events with filters and pagination
     */
    public function getAll(array $filters = [], int $page = 1, int $pageSize = 10): array
    {
        $offset = ($page - 1) * $pageSize;
        $where = ['1=1'];
        $params = [];
        
        if (!empty($filters['status'])) {
            $where[] = 'e.approval_status = :status';
            $params['status'] = $filters['status'];
        }
        
        if (!empty($filters['location'])) {
            $where[] = 'e.location LIKE :location';
            $params['location'] = '%' . $filters['location'] . '%';
        }
        
        if (!empty($filters['category_id'])) {
            $where[] = 'e.category_id = :category_id';
            $params['category_id'] = $filters['category_id'];
        }
        
        if (!empty($filters['search'])) {
            $where[] = '(e.title LIKE :search OR e.description LIKE :search)';
            $params['search'] = '%' . $filters['search'] . '%';
        }
        
        if (!empty($filters['date_from'])) {
            $where[] = 'e.date >= :date_from';
            $params['date_from'] = $filters['date_from'];
        }
        
        if (!empty($filters['date_to'])) {
            $where[] = 'e.date <= :date_to';
            $params['date_to'] = $filters['date_to'];
        }
        
        $whereClause = implode(' AND ', $where);
        
        // Get total count
        $countStmt = $this->db->prepare("SELECT COUNT(*) as total FROM events e WHERE $whereClause");
        $countStmt->execute($params);
        $total = $countStmt->fetch()['total'];
        
        // Get events
        $sql = "
            SELECT e.*, u.username as organizer_username, u.full_name as organizer_name
            FROM events e
            LEFT JOIN users u ON e.organizer_id = u.user_id
            WHERE $whereClause
            ORDER BY e.date DESC
            LIMIT :limit OFFSET :offset
        ";
        
        $stmt = $this->db->prepare($sql);
        foreach ($params as $key => $value) {
            $stmt->bindValue(":$key", $value);
        }
        $stmt->bindValue(':limit', $pageSize, PDO::PARAM_INT);
        $stmt->bindValue(':offset', $offset, PDO::PARAM_INT);
        $stmt->execute();
        
        return [
            'events' => $stmt->fetchAll(),
            'total' => $total,
            'page' => $page,
            'page_size' => $pageSize,
            'total_pages' => ceil($total / $pageSize)
        ];
    }
    
    /**
     * Get events by organizer
     */
    public function getByOrganizer(int $organizerId): array
    {
        $stmt = $this->db->prepare("
            SELECT e.*, u.username as organizer_username, u.full_name as organizer_name
            FROM events e
            LEFT JOIN users u ON e.organizer_id = u.user_id
            WHERE e.organizer_id = :organizer_id
            ORDER BY e.date DESC
        ");
        $stmt->execute(['organizer_id' => $organizerId]);
        
        return $stmt->fetchAll();
    }
    
    /**
     * Create a new event
     */
    public function create(array $data): array
    {
        $stmt = $this->db->prepare("
            INSERT INTO events (
                title, description, date, time, venue,
                cultural_tags, category_id, organizer_id,
                approval_status
            ) VALUES (
                :title, :description, :date, :time, :venue,
                :cultural_tags, :category_id, :organizer_id,
                :approval_status
            )
        ");
        
        $stmt->execute([
            'title' => $data['title'],
            'description' => $data['description'],
            'date' => $data['date'] ?? $data['event_date'] ?? null,
            'time' => $data['time'] ?? $data['event_time'] ?? null,
            'venue' => $data['venue'] ?? null,
            'cultural_tags' => $data['cultural_tags'] ?? null,
            'category_id' => $data['category_id'] ?? null,
            'organizer_id' => $data['organizer_id'],
            'approval_status' => $data['approval_status'] ?? 'pending'
        ]);
        
        $eventId = $this->db->lastInsertId();
        return $this->findById($eventId);
    }
    
    /**
     * Update an event
     */
    public function update(int $id, array $data): ?array
    {
        $fields = [];
        $params = ['id' => $id];
        
        $allowedFields = [
            'title', 'description', 'date', 'time', 'venue',
            'cultural_tags', 'category_id'
        ];
        
        foreach ($data as $key => $value) {
            if (in_array($key, $allowedFields)) {
                $fields[] = "$key = :$key";
                $params[$key] = $value;
            }
        }
        
        if (empty($fields)) {
            return $this->findById($id);
        }
        
        $sql = "UPDATE events SET " . implode(', ', $fields) . " WHERE event_id = :id";
        $stmt = $this->db->prepare($sql);
        $stmt->execute($params);
        
        return $this->findById($id);
    }
    
    /**
     * Update event approval status
     */
    public function updateApprovalStatus(int $id, string $status): ?array
    {
        $stmt = $this->db->prepare("
            UPDATE events SET approval_status = :status WHERE event_id = :id
        ");
        $stmt->execute(['id' => $id, 'status' => $status]);
        
        return $this->findById($id);
    }
    
    /**
     * Delete an event
     */
    public function delete(int $id): bool
    {
        $stmt = $this->db->prepare("DELETE FROM events WHERE event_id = :id");
        return $stmt->execute(['id' => $id]);
    }
}
