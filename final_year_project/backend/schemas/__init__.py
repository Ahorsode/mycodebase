"""Schemas package"""
from .user import UserCreate, UserLogin, UserUpdate, UserResponse, Token, TokenData
from .event import EventCreate, EventUpdate, EventResponse, EventApproval, EventListResponse
from .chat import ChatMessageCreate, ChatMessageUpdate, ChatMessagePin, ChatMessageResponse
from .poll import PollCreate, PollUpdate, PollVote, PollResponseSchema, PollDetailResponse
from .ticket import TicketCreate, TicketUpdate, TicketResponse
from .registration import RegistrationCreate, RegistrationUpdate, CheckInRequest, RegistrationResponse
from .payment import PaymentCreate, PaymentUpdate, PaymentResponse
from .community_access import CommunityAccessCreate, CommunityAccessResponse

__all__ = [
    # User schemas
    "UserCreate",
    "UserLogin",
    "UserUpdate",
    "UserResponse",
    "Token",
    "TokenData",
    # Event schemas
    "EventCreate",
    "EventUpdate",
    "EventResponse",
    "EventApproval",
    "EventListResponse",
    # Chat schemas
    "ChatMessageCreate",
    "ChatMessageUpdate",
    "ChatMessagePin",
    "ChatMessageResponse",
    # Poll schemas
    "PollCreate",
    "PollUpdate",
    "PollVote",
    "PollResponseSchema",
    "PollDetailResponse",
    # Ticket schemas
    "TicketCreate",
    "TicketUpdate",
    "TicketResponse",
    # Registration schemas
    "RegistrationCreate",
    "RegistrationUpdate",
    "CheckInRequest",
    "RegistrationResponse",
    # Payment schemas
    "PaymentCreate",
    "PaymentUpdate",
    "PaymentResponse",
    # Community access schemas
    "CommunityAccessCreate",
    "CommunityAccessResponse",
]
