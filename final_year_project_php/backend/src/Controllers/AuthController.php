<?php

namespace App\Controllers;

use App\Models\User;
use App\Utils\Security;
use App\Config\Settings;

class AuthController
{
    /**
     * Register a new user
     */
    public static function register(): void
    {
        $data = json_decode(file_get_contents('php://input'), true);
        
        if (!$data || !isset($data['username'], $data['email'], $data['password'])) {
            http_response_code(400);
            echo json_encode(['error' => 'Missing required fields']);
            return;
        }
        
        $userModel = new User();
        
        // Check if username exists
        if ($userModel->findByUsername($data['username'])) {
            http_response_code(400);
            echo json_encode(['error' => 'Username already registered']);
            return;
        }
        
        // Check if email exists
        if ($userModel->findByEmail($data['email'])) {
            http_response_code(400);
            echo json_encode(['error' => 'Email already registered']);
            return;
        }
        
        // Create user
        try {
            $userData = [
                'username' => $data['username'],
                'email' => $data['email'],
                'password_hash' => Security::hashPassword($data['password']),
                'role' => $data['role'] ?? 'attendee',
                'full_name' => $data['full_name'] ?? null,
                'phone' => $data['phone'] ?? null,
                'location' => $data['location'] ?? null,
                'profile_pic_url' => $data['profile_pic_url'] ?? null
            ];
            
            $user = $userModel->create($userData);
            
            http_response_code(201);
            echo json_encode(User::sanitize($user));
        } catch (\Exception $e) {
            http_response_code(500);
            echo json_encode(['error' => 'Failed to create user']);
        }
    }
    
    /**
     * Login user
     */
    public static function login(): void
    {
        $data = json_decode(file_get_contents('php://input'), true);
        
        if (!$data || !isset($data['email'], $data['password'])) {
            http_response_code(400);
            echo json_encode(['error' => 'Missing email or password']);
            return;
        }
        
        $userModel = new User();
        $user = $userModel->findByEmail($data['email']);
        
        if (!$user || !Security::verifyPassword($data['password'], $user['password_hash'])) {
            http_response_code(401);
            echo json_encode(['error' => 'Incorrect email or password']);
            return;
        }
        
        // Create JWT token
        $token = Security::createAccessToken([
            'sub' => (string) $user['user_id'],
            'email' => $user['email'],
            'role' => $user['role']
        ]);
        
        echo json_encode([
            'access_token' => $token,
            'token_type' => 'bearer',
            'user' => User::sanitize($user)
        ]);
    }
    
    /**
     * Get current user profile
     */
    public static function getProfile(): void
    {
        $currentUser = Security::requireAuth();
        
        $userModel = new User();
        $user = $userModel->findById((int) $currentUser->sub);
        
        if (!$user) {
            http_response_code(404);
            echo json_encode(['error' => 'User not found']);
            return;
        }
        
        echo json_encode(User::sanitize($user));
    }
}
