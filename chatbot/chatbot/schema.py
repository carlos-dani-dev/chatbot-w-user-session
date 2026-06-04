from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional, List


# ========== User Schemas ==========
class UserCreate(BaseModel):
    email: EmailStr
    username: str
    password: str


class UserRead(BaseModel):
    id: int
    email: str
    username: str
    created_at: datetime

    class Config:
        from_attributes = True


class UserLogin(BaseModel):
    email: EmailStr
    password: str


# ========== Session Schemas ==========
class SessionCreate(BaseModel):
    title: str


class MessageCreateRequest(BaseModel):
    content: str


class MessageRead(BaseModel):
    id: int
    name: str
    role: str
    content: str
    created_at: datetime
    updated_at: datetime
    session_id: int

    class Config:
        from_attributes = True


class SessionRead(BaseModel):
    id: int
    user_id: int
    title: str
    created_at: datetime
    updated_at: datetime
    messages: List[MessageRead] = []

    class Config:
        from_attributes = True


class SessionWithHistory(BaseModel):
    id: int
    user_id: int
    title: str
    created_at: datetime
    updated_at: datetime
    messages: List[MessageRead] = []

    class Config:
        from_attributes = True


# ========== Message Schemas ==========
class MessageCreate(BaseModel):
    name: str
    role: str
    content: str
    session_id: int


# ========== Token / Auth Schemas ==========
class Token(BaseModel):
    access_token: str
    token_type: str
    user_id: int
    email: str


class TokenData(BaseModel):
    user_id: Optional[int] = None
    email: Optional[str] = None


# ========== Response Schemas ==========
class ChatbotResponse(BaseModel):
    session_id: int
    message_id: int
    reply: str
    role: str = "assistant"

    class Config:
        from_attributes = True
