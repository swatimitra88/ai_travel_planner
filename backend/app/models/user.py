"""
User and session models for the AI Travel Planner.
"""
from sqlalchemy import Column, String, Integer, Boolean, DateTime, Text, ForeignKey
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base
import uuid


class AtlasUser(Base):
    __tablename__ = "atlas_users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    identifier = Column(String(255), unique=True, nullable=False, index=True)
    identifier_type = Column(String(20), nullable=False)  # phone, email
    name = Column(String(255), nullable=True)
    otp_hash = Column(String(255), nullable=True)
    otp_expires_at = Column(DateTime, nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, server_default=func.now())

    sessions = relationship("AtlasSession", back_populates="user")


class AtlasToken(Base):
    __tablename__ = "atlas_tokens"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("atlas_users.id"), nullable=False)
    token = Column(String(512), unique=True, nullable=False, index=True)
    expires_at = Column(DateTime, nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, server_default=func.now())


class AtlasSession(Base):
    """Active chat sessions managed by Atlas."""
    __tablename__ = "atlas_sessions"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    session_key = Column(String(255), unique=True, nullable=False, index=True)
    user_id = Column(UUID(as_uuid=True), ForeignKey("atlas_users.id"), nullable=True)
    messages = Column(JSONB, default=list)
    user_context = Column(JSONB, default=dict)
    trip_stage = Column(String(50), default="EXPLORING")
    shortlisted_destination_ids = Column(JSONB, default=list)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    is_active = Column(Boolean, default=True)

    user = relationship("AtlasUser", back_populates="sessions")
    messages_list = relationship("AtlasMessage", back_populates="session",
                                 order_by="AtlasMessage.created_at", cascade="all, delete-orphan")


class AtlasMessage(Base):
    """Individual messages within an Atlas session."""
    __tablename__ = "atlas_messages"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    session_id = Column(UUID(as_uuid=True), ForeignKey("atlas_sessions.id"), nullable=False)
    role = Column(String(20), nullable=False)
    content = Column(Text, nullable=False)
    msg_metadata = Column("metadata", JSONB, default=dict)
    created_at = Column(DateTime, server_default=func.now())

    session = relationship("AtlasSession", back_populates="messages_list")
