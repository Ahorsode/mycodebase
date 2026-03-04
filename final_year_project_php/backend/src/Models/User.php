<?php

namespace App\Models;

use App\Config\Database;
use PDO;

class User
{
    private PDO $db;
    
    // User properties
    public ?int $user_id = null;
    public ?string $username = null;
    public ?string $email = null;
    public ?string $password_hash = null;
    public ?string $role = null;
    public ?string $full_name = null;
    public ?string $phone = null;
    public ?string $location = null;
    public ?string $profile_pic_url = null;
    public int $points = 0;
    public ?string $created_at = null;
    public ?string $updated_at = null;
    
    public function __construct()
    {
        $this->db = Database::getConnection();
    }
    
    /**
     * Find user by email
     */
    public function findByEmail(string $email): ?array
    {
        $stmt = $this->db->prepare("
            SELECT * FROM users WHERE email = :email LIMIT 1
        ");
        $stmt->execute(['email' => $email]);
        $result = $stmt->fetch();
        
        return $result ?: null;
    }
    
    /**
     * Find user by username
     */
    public function findByUsername(string $username): ?array
    {
        $stmt = $this->db->prepare("
            SELECT * FROM users WHERE username = :username LIMIT 1
        ");
        $stmt->execute(['username' => $username]);
        $result = $stmt->fetch();
        
        return $result ?: null;
    }
    
    /**
     * Find user by ID
     */
    public function findById(int $id): ?array
    {
        $stmt = $this->db->prepare("
            SELECT * FROM users WHERE user_id = :id LIMIT 1
        ");
        $stmt->execute(['id' => $id]);
        $result = $stmt->fetch();
        
        return $result ?: null;
    }
    
    /**
     * Create a new user
     */
    public function create(array $data): array
    {
        $stmt = $this->db->prepare("
            INSERT INTO users (
                username, email, password_hash, role, full_name, 
                phone, location, profile_pic_url
            ) VALUES (
                :username, :email, :password_hash, :role, :full_name,
                :phone, :location, :profile_pic_url
            )
        ");
        
        $stmt->execute([
            'username' => $data['username'],
            'email' => $data['email'],
            'password_hash' => $data['password_hash'],
            'role' => $data['role'] ?? 'attendee',
            'full_name' => $data['full_name'] ?? null,
            'phone' => $data['phone'] ?? null,
            'location' => $data['location'] ?? null,
            'profile_pic_url' => $data['profile_pic_url'] ?? null
        ]);
        
        $userId = $this->db->lastInsertId();
        return $this->findById($userId);
    }
    
    /**
     * Update user
     */
    public function update(int $id, array $data): ?array
    {
        $fields = [];
        $params = ['id' => $id];
        
        foreach ($data as $key => $value) {
            if (in_array($key, ['username', 'email', 'full_name', 'phone', 'location', 'profile_pic_url', 'role'])) {
                $fields[] = "$key = :$key";
                $params[$key] = $value;
            }
        }
        
        if (empty($fields)) {
            return $this->findById($id);
        }
        
        $sql = "UPDATE users SET " . implode(', ', $fields) . " WHERE user_id = :id";
        $stmt = $this->db->prepare($sql);
        $stmt->execute($params);
        
        return $this->findById($id);
    }
    
    /**
     * Delete user
     */
    public function delete(int $id): bool
    {
        $stmt = $this->db->prepare("DELETE FROM users WHERE user_id = :id");
        return $stmt->execute(['id' => $id]);
    }
    
    /**
     * Get all users with pagination
     */
    public function getAll(int $page = 1, int $pageSize = 10): array
    {
        $offset = ($page - 1) * $pageSize;
        
        $stmt = $this->db->prepare("
            SELECT * FROM users 
            ORDER BY created_at DESC 
            LIMIT :limit OFFSET :offset
        ");
        $stmt->bindValue(':limit', $pageSize, PDO::PARAM_INT);
        $stmt->bindValue(':offset', $offset, PDO::PARAM_INT);
        $stmt->execute();
        
        return $stmt->fetchAll();
    }
    
    /**
     * Remove sensitive data from user array
     */
    public static function sanitize(array $user): array
    {
        unset($user['password_hash']);
        return $user;
    }
}
