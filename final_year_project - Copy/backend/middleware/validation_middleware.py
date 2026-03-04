"""Validation middleware"""
from fastapi import Request, HTTPException, status
from typing import Callable
import re


class ValidationMiddleware:
    """Middleware for request validation"""
    
    @staticmethod
    def validate_email(email: str) -> bool:
        """Validate email format"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    @staticmethod
    def validate_phone(phone: str) -> bool:
        """Validate Ghana phone number format"""
        # Ghana phone: +233XXXXXXXXX or 0XXXXXXXXX
        pattern = r'^(\+233|0)[2-5][0-9]{8}$'
        return re.match(pattern, phone) is not None
    
    @staticmethod
    def validate_password_strength(password: str) -> tuple[bool, str]:
        """Validate password strength"""
        
        if len(password) < 8:
            return False, "Password must be at least 8 characters long"
        
        if not any(char.isdigit() for char in password):
            return False, "Password must contain at least one digit"
        
        if not any(char.isupper() for char in password):
            return False, "Password must contain at least one uppercase letter"
        
        if not any(char.islower() for char in password):
            return False, "Password must contain at least one lowercase letter"
        
        return True, "Password is strong"
    
    @staticmethod
    async def validate_request_size(request: Request, max_size: int = 10 * 1024 * 1024):
        """Validate request body size (default 10MB)"""
        
        content_length = request.headers.get("content-length")
        
        if content_length and int(content_length) > max_size:
            raise HTTPException(
                status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
                detail=f"Request body too large. Maximum size: {max_size} bytes"
            )
