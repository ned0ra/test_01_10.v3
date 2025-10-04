from pydantic import BaseModel, ConfigDict


class MainModel(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
