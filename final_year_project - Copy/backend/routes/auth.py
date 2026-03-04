"""Authentication routes - Using controllers"""
from fastapi import APIRouter, Depends, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession

from config.database import get_db
from schemas.user import UserCreate, UserResponse, UserLogin, Token
from controllers.auth_controller import AuthController

router = APIRouter(prefix="/api/auth", tags=["Authentication"])


@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(user_data: UserCreate, db: AsyncSession = Depends(get_db)):
    """Register a new user"""
    return await AuthController.register_user(user_data, db)


@router.post("/login", response_model=Token)
async def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: AsyncSession = Depends(get_db)
):
    """Login user and return JWT token (OAuth2 form)"""
    user = await AuthController.authenticate_user(form_data.username, form_data.password, db)
    return AuthController.create_user_token(user)


@router.post("/login/json", response_model=Token)
async def login_json(user_login: UserLogin, db: AsyncSession = Depends(get_db)):
    """Login user with JSON body"""
    user = await AuthController.authenticate_user(user_login.email, user_login.password, db)
    return AuthController.create_user_token(user)
