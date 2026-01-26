from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.orm import Usuarios  
from app.models.schemas.usuarios import UsuarioCreate
from app.core.seguridad import obtener_hash

def obtener_usuario_por_email(session: Session, email: str):
    stmt = select(Usuarios).where(Usuarios.email == email)
    return session.execute(stmt).scalars().first()

def crear_usuario(session: Session, usuario_en: UsuarioCreate):
    clave_hasheada = obtener_hash(usuario_en.password)
    
    nuevo_usuario = Usuarios(
        email=usuario_en.email,
        hashed_password=clave_hasheada  
    )
    
    session.add(nuevo_usuario)
    session.commit()
    session.refresh(nuevo_usuario)
    return nuevo_usuario