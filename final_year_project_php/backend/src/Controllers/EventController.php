<?php

namespace App\Controllers;

use App\Models\Event;
use App\Utils\Security;

class EventController
{
    /**
     * Get all events with filters and pagination
     */
    public static function getAll(): void
    {
        $page = isset($_GET['page']) ? (int) $_GET['page'] : 1;
        $pageSize = isset($_GET['page_size']) ? (int) $_GET['page_size'] : 10;
        
        $filters = [
            'status' => $_GET['status'] ?? null,
            'location' => $_GET['location'] ?? null,
            'category_id' => $_GET['category_id'] ?? null,
            'search' => $_GET['search'] ?? null,
            'date_from' => $_GET['date_from'] ?? null,
            'date_to' => $_GET['date_to'] ?? null
        ];
        
        $eventModel = new Event();
        $result = $eventModel->getAll($filters, $page, $pageSize);
        
        echo json_encode($result);
    }
    
    /**
     * Get single event by ID
     */
    public static function getById(int $id): void
    {
        $eventModel = new Event();
        $event = $eventModel->findById($id);
        
        if (!$event) {
            http_response_code(404);
            echo json_encode(['error' => 'Event not found']);
            return;
        }
        
        echo json_encode($event);
    }
    
    /**
     * Create a new event
     */
    public static function create(): void
    {
        $currentUser = Security::requireAuth();
        
        // Check if user is organizer or admin
        if (!in_array($currentUser->role, ['organizer', 'admin'])) {
            http_response_code(403);
            echo json_encode(['error' => 'Only organizers and admins can create events']);
            return;
        }
        
        $data = json_decode(file_get_contents('php://input'), true);
        
        if (!$data || !isset($data['title'], $data['date'], $data['venue'])) {
            http_response_code(400);
            echo json_encode(['error' => 'Missing required fields: title, date, venue']);
            return;
        }
        
        try {
            $eventData = [
                'title' => $data['title'],
                'description' => $data['description'] ?? null,
                'date' => $data['date'] ?? $data['event_date'] ?? null,
                'time' => $data['time'] ?? $data['event_time'] ?? null,
                'venue' => $data['venue'] ?? $data['location'] ?? null,
                'cultural_tags' => $data['cultural_tags'] ?? null,
                'category_id' => $data['category_id'] ?? null,
                'organizer_id' => (int) $currentUser->sub,
                'approval_status' => 'pending'
            ];
            
            $eventModel = new Event();
            $event = $eventModel->create($eventData);
            
            http_response_code(201);
            echo json_encode($event);
        } catch (\Exception $e) {
            http_response_code(500);
            echo json_encode(['error' => 'Failed to create event']);
        }
    }
    
    /**
     * Update an event
     */
    public static function update(int $id): void
    {
        $currentUser = Security::requireAuth();
        
        $eventModel = new Event();
        $event = $eventModel->findById($id);
        
        if (!$event) {
            http_response_code(404);
            echo json_encode(['error' => 'Event not found']);
            return;
        }
        
        // Check if user owns the event or is admin
        if ($event['organizer_id'] != $currentUser->sub && $currentUser->role !== 'admin') {
            http_response_code(403);
            echo json_encode(['error' => 'You do not have permission to update this event']);
            return;
        }
        
        $data = json_decode(file_get_contents('php://input'), true);
        
        try {
            $updatedEvent = $eventModel->update($id, $data);
            echo json_encode($updatedEvent);
        } catch (\Exception $e) {
            http_response_code(500);
            echo json_encode(['error' => 'Failed to update event']);
        }
    }
    
    /**
     * Delete an event
     */
    public static function delete(int $id): void
    {
        $currentUser = Security::requireAuth();
        
        $eventModel = new Event();
        $event = $eventModel->findById($id);
        
        if (!$event) {
            http_response_code(404);
            echo json_encode(['error' => 'Event not found']);
            return;
        }
        
        // Check if user owns the event or is admin
        if ($event['organizer_id'] != $currentUser->sub && $currentUser->role !== 'admin') {
            http_response_code(403);
            echo json_encode(['error' => 'You do not have permission to delete this event']);
            return;
        }
        
        try {
            $eventModel->delete($id);
            http_response_code(204);
        } catch (\Exception $e) {
            http_response_code(500);
            echo json_encode(['error' => 'Failed to delete event']);
        }
    }
    
    /**
     * Approve or reject an event (Admin only)
     */
    public static function approve(int $id): void
    {
        $currentUser = Security::requireRole('admin');
        
        $data = json_decode(file_get_contents('php://input'), true);
        
        if (!$data || !isset($data['approval_status'])) {
            http_response_code(400);
            echo json_encode(['error' => 'Missing approval_status']);
            return;
        }
        
        $eventModel = new Event();
        $event = $eventModel->findById($id);
        
        if (!$event) {
            http_response_code(404);
            echo json_encode(['error' => 'Event not found']);
            return;
        }
        
        try {
            $updatedEvent = $eventModel->updateApprovalStatus($id, $data['approval_status']);
            echo json_encode($updatedEvent);
        } catch (\Exception $e) {
            http_response_code(500);
            echo json_encode(['error' => 'Failed to update approval status']);
        }
    }
    
    /**
     * Get events by current organizer
     */
    public static function getMyEvents(): void
    {
        $currentUser = Security::requireAuth();
        
        if (!in_array($currentUser->role, ['organizer', 'admin'])) {
            http_response_code(403);
            echo json_encode(['error' => 'Only organizers can access this endpoint']);
            return;
        }
        
        $eventModel = new Event();
        $events = $eventModel->getByOrganizer((int) $currentUser->sub);
        
        echo json_encode($events);
    }
}
