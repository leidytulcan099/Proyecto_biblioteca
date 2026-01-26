from pydantic import BaseModel
from typing import Optional
class LibroBase(BaseModel):
    titulo: str
    autor_id: int
    genero: Optional[str] = None


class LibroCreate(LibroBase):
    pass


class LibroOut(LibroBase):
    id_libro: int

    class Config:
        from_attributes = True