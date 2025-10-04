from ..models.main_model import MainModel


class TokenData(MainModel):
    id: int | None = None


class Token(MainModel):
    access_token: str
    token_type: str
