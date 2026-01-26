from sqlalchemy.orm import Session
from app.models.orm import Libros 

def crear_libro(db: Session, libro: any):
    nuevo_libro = Libros(  
        titulo=libro.titulo,
        id_autor=libro.autor_id, 
    )
    db.add(nuevo_libro)
    db.commit()
    db.refresh(nuevo_libro)
    return nuevo_libro

def listar_libros(db: Session):
    return db.query(Libros).all()
