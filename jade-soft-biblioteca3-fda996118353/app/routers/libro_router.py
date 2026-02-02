from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
from pydantic import BaseModel

# Importamos las dependencias correctas
from app.core.dependencies import get_session, get_current_user
from app.services import libro_service
from app.models.schemas.biblioteca import LibroCreate, LibroOut

router = APIRouter(prefix="/libros", tags=["Libros"])

# Esquema para actualizar libro (todos los campos opcionales)
class LibroUpdate(BaseModel):
    titulo: Optional[str] = None
    autor_id: Optional[int] = None
    genero: Optional[str] = None

@router.post("/", response_model=LibroOut, status_code=status.HTTP_201_CREATED)
def crear(
    libro: LibroCreate,
    db: Session = Depends(get_session),
    current_user = Depends(get_current_user)
):
    return libro_service.crear_libro(db, libro)

@router.get("/", response_model=List[LibroOut])
def listar(db: Session = Depends(get_session)):
    return libro_service.listar_libros(db)

@router.put("/{id_libro}", response_model=LibroOut)
def actualizar(
    id_libro: int,
    libro: LibroUpdate,
    db: Session = Depends(get_session),
    current_user = Depends(get_current_user)
):
    libro_actualizado = libro_service.actualizar_libro(db, id_libro, libro)
    if not libro_actualizado:
        raise HTTPException(status_code=404, detail="Libro no encontrado")
    return libro_actualizado

@router.delete("/{id_libro}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar(
    id_libro: int,
    db: Session = Depends(get_session),
    current_user = Depends(get_current_user)
):
    exito = libro_service.eliminar_libro(db, id_libro)
    if not exito:
        raise HTTPException(status_code=404, detail="Libro no encontrado")
    return {"detail": "Libro eliminado"}
