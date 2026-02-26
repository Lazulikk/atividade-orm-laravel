from pydantic import BaseModel
from typing import Optional

class ProfileBase(BaseModel):
    perfil_nome: str
    class Config:
        from_attributes = True

class UserCreate(BaseModel):
    name: str
    email: str
    password: str
    id_profile: int

class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    id_profile: Optional[int] = None