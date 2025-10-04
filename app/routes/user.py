from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from datetime import timedelta
from app.config import Settings, get_settings
from app.models import Token
from app.http_errors import auth_error
from app.auth import create_access_token

api_router = APIRouter()


@api_router.post('/login')
async def login(
        form_data: OAuth2PasswordRequestForm = Depends(),
        settings: Settings = Depends(get_settings)
):
    """
    Точка авторизации
    :param form_data: авторизационные данные
    :param settings:
    :return:
    """
    if (
        form_data.username.lower() != settings.adm_user.lower()
        or
        form_data.password.lower() != settings.adm_pass.lower()
    ):
        raise auth_error

    access_token_expires = timedelta(minutes=settings.access_token_expires_mins)
    user_obj = {
        'user': settings.adm_user,
        'pass': settings.adm_pass,
    }
    access_token = create_access_token(
        user_obj, settings.secret_key, settings.algo, access_token_expires
    )
    return Token(access_token=access_token, token_type="bearer")