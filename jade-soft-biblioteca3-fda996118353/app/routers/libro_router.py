from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session 
# Importamos las dependencias correctas
from app.core.dependencies import get_session, get_current_user
from app.services import libro_service
from app.models.schemas.biblioteca import LibroCreate, LibroOut

router = APIRouter(prefix="/libros", tags=["Libros"])


@router.post("/", response_model=LibroOut, status_code=status.HTTP_201_CREATED)
def crear(
    libro: LibroCreate, 
    db: Session = Depends(get_session),
    current_user = Depends(get_current_user) 
):
    return libro_service.crear_libro(db, libro)


@router.get("/", response_model=list[LibroOut])
def listar(db: Session = Depends(get_session)):
    return libro_service.listar_libros(db)


@router.delete("/{id_libro}")
def eliminar(
    id_libro: int, 
    db: Session = Depends(get_session),
    current_user = Depends(get_current_user) 
):
    exito = libro_service.eliminar_libro(db, id_libro)
    if not exito:
        raise HTTPException(status_code=404, detail="Libro no encontrado")
    return {"detail": "Libro eliminado"}