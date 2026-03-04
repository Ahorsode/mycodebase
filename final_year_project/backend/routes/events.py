"""Event routes - Using controllers"""
from fastapi import APIRouter, Depends, status, Query, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, and_, or_
from typing import List, Optional
from datetime import date

from config.database import get_db
from models.user import User, UserRole
from models.event import Event, ApprovalStatus
from schemas.event import EventCreate, EventUpdate, EventResponse, EventApproval, EventListResponse
from utils.dependencies import get_current_active_user, require_organizer, require_admin
from controllers.event_controller import EventController

router = APIRouter(tags=["Events"])


@router.post("/", response_model=EventResponse, status_code=status.HTTP_201_CREATED)
async def create_event(
    event_data: EventCreate,
    current_user: User = Depends(require_organizer),
    db: AsyncSession = Depends(get_db)
):
    """Create a new event (Organizer/Admin only)"""
    return await EventController.create_event(event_data, current_user.user_id, db)


@router.get("/", response_model=EventListResponse)
async def get_events(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    status: Optional[ApprovalStatus] = Query(None),
    location: Optional[str] = Query(None),
    category_id: Optional[int] = Query(None),
    search: Optional[str] = Query(None),
    date_from: Optional[date] = Query(None),
    date_to: Optional[date] = Query(None),
    db: AsyncSession = Depends(get_db)
):
    """Get paginated list of events with filters"""
    return await EventController.get_events_paginated(
        db=db,
        page=page,
        page_size=page_size,
        status=status,
        location=location,
        category_id=category_id,
        search=search,
        date_from=date_from,
        date_to=date_to
    )


@router.get("/{event_id}", response_model=EventResponse)
async def get_event(event_id: int, db: AsyncSession = Depends(get_db)):
    """Get a single event by ID"""
    return await EventController.get_event_by_id(event_id, db)


@router.put("/{event_id}", response_model=EventResponse)
async def update_event(
    event_id: int,
    event_data: EventUpdate,
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db)
):
    """Update an event (Owner or Admin only)"""
    return await EventController.update_event(event_id, event_data, current_user, db)


@router.delete("/{event_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_event(
    event_id: int,
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db)
):
    """Delete an event (Owner or Admin only)"""
    await EventController.delete_event(event_id, current_user, db)
    return None


@router.patch("/{event_id}/approve", response_model=EventResponse)
async def approve_event(
    event_id: int,
    approval_data: EventApproval,
    current_user: User = Depends(require_admin),
    db: AsyncSession = Depends(get_db)
):
    """Approve or reject an event (Admin only)"""
    return await EventController.approve_event(event_id, approval_data.approval_status, db)


@router.get("/organizer/my-events", response_model=List[EventResponse])
async def get_my_events(
    current_user: User = Depends(require_organizer),
    db: AsyncSession = Depends(get_db)
):
    """Get all events created by the current organizer"""
    return await EventController.get_organizer_events(current_user.user_id, db)
