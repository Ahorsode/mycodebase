"""Event controller - Business logic for event operations"""
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, and_, or_
from fastapi import HTTPException, status
from typing import List, Optional, Dict
from datetime import date

from models.user import User, UserRole
from models.event import Event, ApprovalStatus
from schemas.event import EventCreate, EventUpdate


class EventController:
    """Controller for event operations"""
    
    @staticmethod
    async def create_event(event_data: EventCreate, organizer_id: int, db: AsyncSession) -> Event:
        """Create a new event"""
        
        new_event = Event(
            organizer_id=organizer_id,
            title=event_data.title,
            description=event_data.description,
            date=event_data.date,
            time=event_data.time,
            venue=event_data.venue,
            location=event_data.location,
            capacity=event_data.capacity,
            is_hybrid=event_data.is_hybrid,
            image=event_data.image,
            cultural_tags=event_data.cultural_tags,
            category_id=event_data.category_id,
            approval_status=ApprovalStatus.PENDING
        )
        
        db.add(new_event)
        await db.commit()
        await db.refresh(new_event)
        
        return new_event
    
    @staticmethod
    async def get_events_paginated(
        db: AsyncSession,
        page: int = 1,
        page_size: int = 10,
        status: Optional[ApprovalStatus] = None,
        location: Optional[str] = None,
        category_id: Optional[int] = None,
        search: Optional[str] = None,
        date_from: Optional[date] = None,
        date_to: Optional[date] = None
    ) -> Dict:
        """Get paginated list of events with filters"""
        
        # Build query
        query = select(Event)
        filters = []
        
        # Apply filters
        if status:
            filters.append(Event.approval_status == status)
        else:
            # Default: only show approved events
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
    
    @staticmethod
    async def get_event_by_id(event_id: int, db: AsyncSession) -> Event:
        """Get a single event by ID"""
        
        result = await db.execute(select(Event).where(Event.event_id == event_id))
        event = result.scalar_one_or_none()
        
        if not event:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Event not found"
            )
        
        return event
    
    @staticmethod
    async def update_event(
        event_id: int,
        event_data: EventUpdate,
        current_user: User,
        db: AsyncSession
    ) -> Event:
        """Update an event"""
        
        event = await EventController.get_event_by_id(event_id, db)
        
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
    
    @staticmethod
    async def delete_event(event_id: int, current_user: User, db: AsyncSession) -> None:
        """Delete an event"""
        
        event = await EventController.get_event_by_id(event_id, db)
        
        # Check permissions
        if event.organizer_id != current_user.user_id and current_user.role != UserRole.ADMIN:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to delete this event"
            )
        
        await db.delete(event)
        await db.commit()
    
    @staticmethod
    async def approve_event(event_id: int, approval_status: ApprovalStatus, db: AsyncSession) -> Event:
        """Approve or reject an event (Admin only)"""
        
        event = await EventController.get_event_by_id(event_id, db)
        event.approval_status = approval_status
        
        await db.commit()
        await db.refresh(event)
        
        return event
    
    @staticmethod
    async def get_organizer_events(organizer_id: int, db: AsyncSession) -> List[Event]:
        """Get all events created by an organizer"""
        
        result = await db.execute(
            select(Event)
            .where(Event.organizer_id == organizer_id)
            .order_by(Event.created_at.desc())
        )
        events = result.scalars().all()
        
        return events
