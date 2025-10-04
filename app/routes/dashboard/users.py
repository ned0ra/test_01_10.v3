# from app.models import UserModel
from app.auth import is_logged_in
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.data.db import get_db_session
from typing import List
from app.adm_models import GiveUserAccessModel
from app.crud.user import fetch_users
from app.adm_models.users import UsersListResponse, UserResponse
from fastapi import Query
from typing import Optional
from fastapi import HTTPException
from datetime import timedelta, datetime
from app.crud.user_access import (
    get_access_type_by_name, 
    find_active_access, 
    create_user_access, 
    update_access_dates,
    user_exists
)

api_router = APIRouter()


@api_router.get('/', response_model=UsersListResponse)
async def get_users(
    page: int = Query(0, ge=0, description="Номер страницы (начинается с 0)"),
    page_size: int = Query(50, ge=1, le=100, description="Размер страницы (1-100)"),
    username: Optional[str] = Query(None, description="Фильтр по username"),
    # _: bool = Depends(is_logged_in),
    session: AsyncSession = Depends(get_db_session)
) -> UsersListResponse:
    """
    Получить список всех пользователей из базы данных
    :param _:
    :return: список пользователей
    """
    # users = await fetch_users(session)
    # raise NotImplemented

    users, total_count = await fetch_users(
        session, 
        username=username,
        page=page,
        page_size=page_size
    )
    
    return UsersListResponse(
        users=users,
        total_count=total_count,
        page=page,
        page_size=page_size,
        total_pages=(total_count + page_size - 1) // page_size  
    )


@api_router.put('/{user_id}/access')
async def give_user_access(
    user_id: int,
    data: GiveUserAccessModel,
    _: bool = Depends(is_logged_in),
    session: AsyncSession = Depends(get_db_session)
):
    if not await user_exists(session, user_id):
        raise HTTPException(status_code=404, detail="no user")
    
    access_type = await get_access_type_by_name(session, data.access_name)
    if not access_type:
        raise HTTPException(
            status_code=400, 
            detail="not found"
        )
    
    existing_access = await find_active_access(session, user_id, access_type.id)
    
    current_date = datetime.now().date()
    
    if existing_access:
        new_date_to = existing_access.date_to + timedelta(days=data.duration)
        updated_access = await update_access_dates(session, existing_access.id, new_date_to)
        action = "extended"
        start_date = existing_access.date_to
    else:
        date_from = current_date
        date_to = current_date + timedelta(days=data.duration)
        created_access = await create_user_access(session, user_id, access_type.id, date_from, date_to)
        action = "created"
        start_date = current_date
    
    return {
        "success": True, 
        "action": action,
        "user_id": user_id,
        "access_type": data.access_name,
        "duration_days": data.duration,
        "start_date": start_date.isoformat(),
        "end_date": (start_date + timedelta(days=data.duration)).isoformat()
    }