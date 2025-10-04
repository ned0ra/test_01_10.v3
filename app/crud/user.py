from app.models import User
from sqlalchemy import select
import sqlalchemy
from sqlalchemy.ext.asyncio import AsyncSession

from typing import Optional, List, Tuple


async def fetch_users(
    session: AsyncSession, 
    username: Optional[str] = None,
    page: int = 0,
    page_size: int = 50
) -> Tuple[List[User], int]:
    """
    Достать из базы данных пользователей удовлетворяющих фильтрам из **kwargs
    :param session: соединение с бд
    :param kwargs:
    :return:
    """
    # username: Optional[str] = kwargs.get('username', None)
    # page: int = kwargs.get('page', 0)  # нумерация страниц от 0

    # stmt = select(User)
    # if username:
    #     # Ниже необходимо реализовать логику поиска пользователя с ником LIKE %username% в таблице "users"
    #     stmt = stmt.where(User.username.like(f"%{username}%"))

    # # Необходимо реализовать пагинацию

    # res = (await session.execute(stmt)).scalars().all()
    # return res

    stmt = select(User)
    if username:
        stmt = stmt.where(User.username.like(f"%{username}%"))

    count_stmt = select(sqlalchemy.func.count(User.id))
    if username:
        count_stmt = count_stmt.where(User.username.like(f"%{username}%"))

    offset = page * page_size
    stmt = stmt.offset(offset).limit(page_size)

    users_result = await session.execute(stmt)
    count_result = await session.execute(count_stmt)

    users = users_result.scalars().all()
    total_count = count_result.scalar_one()

    return users, total_count


async def fetch_user_by_id(session: AsyncSession, user_id: int) -> Optional[User]:
    """
    Достать из базы данных пользователя с id
    :param session: подключение к бд
    :param user_id: id пользователя
    :return: пользователь либо None
    """
    stmt = select(User).where(user_id == User.id)
    res = (await session.execute(stmt)).scalars().first()
    return res
