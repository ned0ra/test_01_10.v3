from sqlalchemy import select, and_
from sqlalchemy.ext.asyncio import AsyncSession
from app.models import UserAccess, AccessType
from datetime import datetime, timedelta
from typing import Optional

# тип доступа
async def get_access_type_by_name(session: AsyncSession, access_name: str) -> Optional[AccessType]:
    stmt = select(AccessType).where(AccessType.name == access_name)
    result = await session.execute(stmt)
    return result.scalar_one_or_none()

# поиск доступа
async def find_active_access(session: AsyncSession, user_id: int, access_type_id: int) -> Optional[UserAccess]:
    current_date = datetime.now().date()
    stmt = select(UserAccess).where(
        and_(
            UserAccess.user_id == user_id,
            UserAccess.access_type_id == access_type_id,
            UserAccess.activated == True,
            UserAccess.date_to >= current_date
        )
    )
    result = await session.execute(stmt)
    return result.scalar_one_or_none()

# новый юзер
async def create_user_access(
    session: AsyncSession, 
    user_id: int, 
    access_type_id: int, 
    date_from: datetime, 
    date_to: datetime
) -> UserAccess:
    user_access = UserAccess(
        user_id=user_id,
        access_type_id=access_type_id,
        date_from=date_from,
        date_to=date_to,
        activated=True
    )
    session.add(user_access)
    await session.commit()
    await session.refresh(user_access)
    return user_access

# обновление даты
async def update_access_dates(session: AsyncSession, access_id: int, new_date_to: datetime) -> UserAccess:
    stmt = select(UserAccess).where(UserAccess.id == access_id)
    result = await session.execute(stmt)
    user_access = result.scalar_one()
    
    user_access.date_to = new_date_to
    await session.commit()
    await session.refresh(user_access)
    return user_access

# существует ли пользователь
async def user_exists(session: AsyncSession, user_id: int) -> bool:
    from app.models import User
    stmt = select(User).where(User.id == user_id)
    result = await session.execute(stmt)
    return result.scalar_one_or_none() is not None