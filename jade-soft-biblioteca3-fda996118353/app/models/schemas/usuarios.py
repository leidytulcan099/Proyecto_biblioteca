from pydantic import BaseModel, EmailStr 
from typing import Optional 
from datetime import datetime 
 
class UsuarioBase(BaseModel): 
    email: EmailStr 
 
class UsuarioCreate(UsuarioBase): 
    password: str 
 
class UsuarioOut(UsuarioBase): 
    id_usuario: int 
    is_active: bool 
    created_at: datetime 
 
    class Config: 
        from_attributes = True