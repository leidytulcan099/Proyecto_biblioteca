from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.dependencies import get_db 
from app.services import autor_service
from app.schemas.biblioteca import AutorCreate, AutorOut

router = APIRouter(prefix="/autores", tags=["Autores"])

@router.post("/", response_model=AutorOut)
async def crear(autor: AutorCreate, db: AsyncSession = Depends(get_db)):
    return await autor_service.crear_autor(db, autor.nombre, autor.nacionalidad)

@router.get("/", response_model=list[AutorOut])
async def listar(db: AsyncSession = Depends(get_db)):
    return await autor_service.listar_autores(db)

@router.delete("/{id_autor}")
async def eliminar(id_autor: int, db: AsyncSession = Depends(get_db)):
    exito = await autor_service.eliminar_autor(db, id_autor)
    if not exito:
        raise HTTPException(status_code=404, detail="Autor no encontrado")
    return {"detail": "Autor eliminado correctamente"}