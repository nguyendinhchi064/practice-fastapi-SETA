from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict,  field_validator, model_validator

def tsfmt(dt: datetime) -> str:
    return dt.strftime("%Y-%m-%d %H:%M:%S")

class TodoCreate(BaseModel):
    model_config = ConfigDict(extra="ignore")
    title: str

    @field_validator("title")
    @classmethod
    def title_must_be_str(cls, v):
        if not isinstance(v, str):
            raise TypeError("title must be string")
        return v

class TodoUpdate(BaseModel):
    model_config = ConfigDict(extra="ignore")
    title: Optional[str] = None
    completed: Optional[bool] = None

    @field_validator("title")
    @classmethod
    def title_must_be_str_when_present(cls, v):
        if v is not None and not isinstance(v, str):
            raise TypeError("title must be string")
        return v

    @model_validator(mode="after")
    def at_least_one_field(self):
        if self.title is None and self.completed is None:
            raise ValueError("No fields provided")
        return self

class TodoOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: str
    title: str
    completed: bool
    created_at: str
    updated_at: str

