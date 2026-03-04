<?php

namespace App\Utils;

use Firebase\JWT\JWT;
use Firebase\JWT\Key;
use App\Config\Settings;

class Security
{
    /**
     * Hash a password using bcrypt
     */
    public static function hashPassword(string $password): string
    {
        return password_hash($password, PASSWORD_BCRYPT);
    }
    
    /**
     * Verify a password against a hash
     */
    public static function verifyPassword(string $password, string $hash): bool
    {
        return password_verify($password, $hash);
    }
    
    /**
     * Create a JWT access token
     */
    public static function createAccessToken(array $data, ?int $expiresMinutes = null): string
    {
        $expiresMinutes = $expiresMinutes ?? Settings::getAccessTokenExpireMinutes();
        
        $payload = array_merge($data, [
            'iat' => time(),
            'exp' => time() + ($expiresMinutes * 60)
        ]);
        
        return JWT::encode($payload, Settings::getSecretKey(), Settings::getAlgorithm());
    }
    
    /**
     * Decode and verify a JWT token
     */
    public static function decodeToken(string $token): object
    {
        try {
            return JWT::decode($token, new Key(Settings::getSecretKey(), Settings::getAlgorithm()));
        } catch (\Exception $e) {
            throw new \RuntimeException('Invalid or expired token', 401);
        }
    }
    
    /**
     * Get the current user from the Authorization header
     */
    public static function getCurrentUser(): ?object
    {
        $headers = getallheaders();
        $authHeader = $headers['Authorization'] ?? $headers['authorization'] ?? null;
        
        if (!$authHeader || !preg_match('/Bearer\s+(.*)$/i', $authHeader, $matches)) {
            return null;
        }
        
        try {
            return self::decodeToken($matches[1]);
        } catch (\Exception $e) {
            return null;
        }
    }
    
    /**
     * Require authentication - throws exception if not authenticated
     */
    public static function requireAuth(): object
    {
        $user = self::getCurrentUser();
        
        if (!$user) {
            http_response_code(401);
            echo json_encode(['error' => 'Authentication required']);
            exit;
        }
        
        return $user;
    }
    
    /**
     * Require specific role
     */
    public static function requireRole(string $role): object
    {
        $user = self::requireAuth();
        
        if ($user->role !== $role) {
            http_response_code(403);
            echo json_encode(['error' => 'Insufficient permissions']);
            exit;
        }
        
        return $user;
    }
}
