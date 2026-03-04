<?php

namespace App\Config;

class Settings
{
    public static function get(string $key, $default = null)
    {
        return $_ENV[$key] ?? getenv($key) ?: $default;
    }
    
    public static function getSecretKey(): string
    {
        return self::get('SECRET_KEY', 'your-secret-key-here-change-in-production');
    }
    
    public static function getAlgorithm(): string
    {
        return self::get('ALGORITHM', 'HS256');
    }
    
    public static function getAccessTokenExpireMinutes(): int
    {
        return (int) self::get('ACCESS_TOKEN_EXPIRE_MINUTES', 30);
    }
    
    public static function getAllowedOrigins(): array
    {
        $origins = self::get('ALLOWED_ORIGINS', 'http://localhost:3000,http://localhost:8000,http://127.0.0.1:5500');
        return array_map('trim', explode(',', $origins));
    }
    
    public static function getAppName(): string
    {
        return self::get('APP_NAME', 'Prestige Events');
    }
    
    public static function getAppVersion(): string
    {
        return self::get('APP_VERSION', '1.0.0');
    }
    
    public static function isDebug(): bool
    {
        return self::get('DEBUG', 'false') === 'true' || self::get('DEBUG', 'false') === '1';
    }
}
