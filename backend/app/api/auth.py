"""
Auth API — OTP-based login for Atlas users.
"""
import secrets
import hashlib
from datetime import datetime, timedelta
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from pydantic import BaseModel
from typing import Optional

from app.core.database import get_db
from app.core.logging import get_logger
from app.models.user import AtlasUser, AtlasToken

router = APIRouter(prefix="/auth", tags=["auth"])
logger = get_logger(__name__)

OTP_EXPIRY_MINUTES = 10
TOKEN_EXPIRY_DAYS = 30


def _hash(value: str) -> str:
    return hashlib.sha256(value.encode()).hexdigest()


def _generate_otp() -> str:
    return str(secrets.randbelow(900000) + 100000)


def _generate_token() -> str:
    return secrets.token_urlsafe(48)


class OTPRequest(BaseModel):
    identifier: str
    identifier_type: str  # phone, email


class OTPVerify(BaseModel):
    identifier: str
    identifier_type: str
    code: str
    remember_me: bool = True


@router.post("/request-otp")
async def request_otp(request: OTPRequest, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(AtlasUser).where(AtlasUser.identifier == request.identifier)
    )
    user = result.scalar_one_or_none()

    otp = _generate_otp()
    otp_hash = _hash(otp)
    expires_at = datetime.utcnow() + timedelta(minutes=OTP_EXPIRY_MINUTES)

    if not user:
        user = AtlasUser(
            identifier=request.identifier,
            identifier_type=request.identifier_type,
            otp_hash=otp_hash,
            otp_expires_at=expires_at
        )
        db.add(user)
    else:
        user.otp_hash = otp_hash
        user.otp_expires_at = expires_at

    await db.commit()
    logger.info("otp_sent", identifier=request.identifier, identifier_type=request.identifier_type)

    from app.core.config import settings
    response: dict = {"message": "OTP sent"}
    if settings.app_env == "development":
        response["dev_otp"] = otp
    return response


@router.post("/verify-otp")
async def verify_otp(request: OTPVerify, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(AtlasUser).where(AtlasUser.identifier == request.identifier)
    )
    user = result.scalar_one_or_none()

    if not user or user.otp_hash != _hash(request.code):
        raise HTTPException(status_code=401, detail="Invalid or expired OTP")

    if user.otp_expires_at and datetime.utcnow() > user.otp_expires_at:
        raise HTTPException(status_code=401, detail="OTP has expired")

    user.otp_hash = None
    user.otp_expires_at = None

    token_str = _generate_token()
    expiry = timedelta(days=TOKEN_EXPIRY_DAYS if request.remember_me else 1)
    token = AtlasToken(
        user_id=user.id,
        token=token_str,
        expires_at=datetime.utcnow() + expiry
    )
    db.add(token)
    await db.commit()

    logger.info("user_authenticated", user_id=str(user.id))
    return {
        "user_id": str(user.id),
        "token": token_str,
        "identifier": user.identifier,
        "identifier_type": user.identifier_type,
        "name": user.name,
        "remember_me": request.remember_me
    }


@router.get("/me")
async def get_me(token: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(AtlasToken).where(AtlasToken.token == token).where(AtlasToken.is_active == True)
    )
    token_obj = result.scalar_one_or_none()

    if not token_obj or datetime.utcnow() > token_obj.expires_at:
        raise HTTPException(status_code=401, detail="Invalid or expired token")

    result = await db.execute(select(AtlasUser).where(AtlasUser.id == token_obj.user_id))
    user = result.scalar_one_or_none()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return {
        "user_id": str(user.id),
        "identifier": user.identifier,
        "identifier_type": user.identifier_type,
        "name": user.name
    }


@router.post("/logout")
async def logout(token: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(AtlasToken).where(AtlasToken.token == token))
    token_obj = result.scalar_one_or_none()
    if token_obj:
        token_obj.is_active = False
        await db.commit()
    return {"status": "ok"}


@router.patch("/update-name")
async def update_name(token: str, name: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(AtlasToken).where(AtlasToken.token == token).where(AtlasToken.is_active == True)
    )
    token_obj = result.scalar_one_or_none()
    if not token_obj:
        raise HTTPException(status_code=401, detail="Invalid token")

    result = await db.execute(select(AtlasUser).where(AtlasUser.id == token_obj.user_id))
    user = result.scalar_one_or_none()
    if user:
        user.name = name
        await db.commit()

    return {"status": "ok", "name": name}
