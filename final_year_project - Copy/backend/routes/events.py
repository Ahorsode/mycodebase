"""Event routes - Using controllers"""
from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Optional
from datetime import date

from config.database import get_db
from models.user import User
from models.event import ApprovalStatus
from schemas.event import EventCreate, EventUpdate, EventResponse, EventApproval, EventListResponse
from utils.dependencies import get_current_active_user, require_organizer, require_admin
from controllers.event_controller import EventController

router = APIRouter(prefix="/api/events", tags=["Events"])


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
    
    # Build query
    query = select(Event)
    
    # Apply filters
    filters = []
    
    if status:
        filters.append(Event.approval_status == status)
    else:
        # By default, only show approved events to public
        filters.append(Event.approval_status == ApprovalStatus.APPROVED)
    
    if location:
        filters.append(Event.location.ilike(f"%{location}%"))
    
    if category_id:
        filters.append(Event.category_id == category_id)
    
    if search:
        filters.append(
            or_(
                Event.title.ilike(f"%{search}%"),
                Event.description.ilike(f"%{search}%"),
                Event.venue.ilike(f"%{search}%")
            )
        )
    
    if date_from:
        filters.append(Event.date >= date_from)
    
    if date_to:
        filters.append(Event.date <= date_to)
    
    if filters:
        query = query.where(and_(*filters))
    
    # Get total count
    count_query = select(func.count()).select_from(Event).where(and_(*filters)) if filters else select(func.count()).select_from(Event)
    total_result = await db.execute(count_query)
    total = total_result.scalar()
    
    # Apply pagination
    query = query.offset((page - 1) * page_size).limit(page_size)
    query = query.order_by(Event.date.asc(), Event.time.asc())
    
    # Execute query
    result = await db.execute(query)
    events = result.scalars().all()
    
    return {
        "total": total,
        "page": page,
        "page_size": page_size,
        "events": events
    }


@router.get("/{event_id}", response_model=EventResponse)
async def get_event(event_id: int, db: AsyncSession = Depends(get_db)):
    """Get a single event by ID"""
    
    result = await db.execute(select(Event).where(Event.event_id == event_id))
    event = result.scalar_one_or_none()
    
    if not event:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event not found"
        )
    
    return event


@router.put("/{event_id}", response_model=EventResponse)
async def update_event(
    event_id: int,
    event_data: EventUpdate,
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db)
):
    """Update an event (Owner or Admin only)"""
    
    result = await db.execute(select(Event).where(Event.event_id == event_id))
    event = result.scalar_one_or_none()
    
    if not event:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event not found"
        )
    
    # Check permissions
    if event.organizer_id != current_user.user_id and current_user.role != UserRole.ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this event"
        )
    
    # Update fields
    update_data = event_data.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(event, field, value)
    
    await db.commit()
    await db.refresh(event)
    
    return event


@router.delete("/{event_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_event(
    event_id: int,
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db)
):
    """Delete an event (Owner or Admin only)"""
    
    result = await db.execute(select(Event).where(Event.event_id == event_id))
    event = result.scalar_one_or_none()
    
    if not event:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event not found"
        )
    
    # Check permissions
    if event.organizer_id != current_user.user_id and current_user.role != UserRole.ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to delete this event"
        )
    
    await db.delete(event)
    await db.commit()
    
    return None


@router.patch("/{event_id}/approve", response_model=EventResponse)
async def approve_event(
    event_id: int,
    approval_data: EventApproval,
    current_user: User = Depends(require_admin),
    db: AsyncSession = Depends(get_db)
):
    """Approve or reject an event (Admin only)"""
    
    result = await db.execute(select(Event).where(Event.event_id == event_id))
    event = result.scalar_one_or_none()
    
    if not event:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event not found"
        )
    
    event.approval_status = approval_data.approval_status
    await db.commit()
    await db.refresh(event)
    
    return event


@router.get("/organizer/my-events", response_model=List[EventResponse])
async def get_my_events(
    current_user: User = Depends(require_organizer),
    db: AsyncSession = Depends(get_db)
):
    """Get all events created by the current organizer"""
    
    result = await db.execute(
        select(Event)
        .where(Event.organizer_id == current_user.user_id)
        .order_by(Event.created_at.desc())
    )
    events = result.scalars().all()
    
    return events
