from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime, date
from app.models.models import SubscriptionType  

class UserOut(BaseModel):
    id: int
    email: str
    name: Optional[str] = None
    picture: Optional[str] = None
    google_id: Optional[str] = None
    is_active: bool = True
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True  # Updated from orm_mode for Pydantic v2


class UserCreate(BaseModel):
    email: EmailStr
    name: str
    google_id: str
    picture: Optional[str] = None


class Token(BaseModel):
    access_token: str
    token_type: str
    user: UserOut


class TokenData(BaseModel):
    email: Optional[str] = None
    user_id: Optional[int] = None


class SubscriptionreminderCreate(BaseModel):
    type: SubscriptionType
    subscription_name: str
    subscription_amount: float
    subscription_start_date: date
    subscription_end_date: date
    subscription_reminder_before_days: int
    is_active: bool = True
    is_whatsapp_reminder: bool = False
    is_email_reminder: bool = False

class SubscriptionreminderUpdate(BaseModel):
    type: Optional[SubscriptionType] = None
    subscription_name: Optional[str] = None
    subscription_amount: Optional[float] = None
    subscription_start_date: Optional[date] = None
    subscription_end_date: Optional[date] = None
    subscription_reminder_before_days: Optional[int] = None
    is_active: Optional[bool] = None
    is_whatsapp_reminder: Optional[bool] = None
    is_email_reminder: Optional[bool] = None

class SubscriptionreminderOut(BaseModel):
    id: int
    type: SubscriptionType
    user_id: int  # Just the user ID, not the full User object
    subscription_name: str
    subscription_amount: float
    subscription_start_date: date
    subscription_end_date: date
    subscription_reminder_before_days: int
    created_at: datetime
    is_active: bool
    is_whatsapp_reminder: bool
    is_email_reminder: bool

    class Config:
        from_attributes = True
