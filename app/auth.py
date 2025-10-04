import jwt

from jwt.exceptions import InvalidTokenError
from fastapi import Depends
from typing import Union
from datetime import datetime, timezone, timedelta
from app.config import get_settings, Settings
from fastapi.security import OAuth2PasswordBearer

oauth2_scheme = OAuth2PasswordBearer(tokenUrl='/api/user/login')


async def is_logged_in(
        token: str = Depends(oauth2_scheme),
        settings: Settings = Depends(get_settings)
) -> bool:
    try:
        payload = jwt.decode(token, settings.secret_key, algorithms=[settings.algo])
        user: str = payload.get('user', None)
        passw: str = payload.get('passw', None)
        if user is None or passw is None:
            return False
    except InvalidTokenError:
        return False

    if user != settings.adm_user or passw != settings.adm_pass:
        return False

    return True


def create_access_token(data: dict, secret_key, algo, expires_delta: Union[timedelta, None] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, secret_key, algorithm=algo)
    return encoded_jwt
