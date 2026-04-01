from database import AsyncSessionLocal
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from .security import decode_access_token
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from models.user import User

oauth2_schema = OAuth2PasswordBearer(tokenUrl="/auth/login")

async def get_db():
    async with AsyncSessionLocal() as db:
        yield db


async def get_current_user(token: str = Depends(oauth2_schema), db: AsyncSession = Depends(get_db)):
    payload = decode_access_token(token=token)
    if not payload:
        raise HTTPException(status_code=401, detail="Not token update")
    user_id = payload.get("user_id")
    from models import User
    query = await db.execute(select(User).where(User.id == user_id))
    user = query.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=401, detail="User didnt found")
    return user

async def get_current_owner(current_user: User = Depends(get_current_user)):
    if current_user.role != "owner":
        raise HTTPException(status_code=403, detail="Access denied — owner only")
    return current_user