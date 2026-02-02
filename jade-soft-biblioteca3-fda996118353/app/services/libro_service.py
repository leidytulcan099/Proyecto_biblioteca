from sqlalchemy.orm import Session
from app.models.orm import Libros

def crear_libro(db: Session, libro: any):
    nuevo_libro = Libros(
        titulo=libro.titulo,
        id_autor=libro.autor_id,
        genero=getattr(libro, "genero", None)  # Asegúrate que libro tenga 'genero' si es parte del modelo
    )
    db.add(nuevo_libro)
    db.commit()
    db.refresh(nuevo_libro)
    return nuevo_libro

def listar_libros(db: Session):
    return db.query(Libros).all()

def actualizar_libro(db: Session, id_libro: int, libro_update: any):
    libro_db = db.query(Libros).filter(Libros.id_libro == id_libro).first()
    if not libro_db:
        return None

    datos = libro_update.dict(exclude_unset=True)
    for key, value in datos.items():
        if key == "autor_id":  # Si en modelo ORM es id_autor, lo mapeamos
            setattr(libro_db, "id_autor", value)
        else:
            setattr(libro_db, key, value)

    db.commit()
    db.refresh(libro_db)
    return libro_db

def eliminar_libro(db: Session, id_libro: int):
    libro_db = db.query(Libros).filter(Libros.id_libro == id_libro).first()
    if not libro_db:
        return False
    db.delete(libro_db)
    db.commit()
    return True

