from typing import Optional
import datetime
from sqlalchemy import String, TIMESTAMP, text, Date, ForeignKeyConstraint, Index
from sqlalchemy.dialects.mysql import INTEGER, TINYINT
from sqlalchemy.orm import Mapped, mapped_column, DeclarativeBase, relationship

class Base(DeclarativeBase):
    pass

class Autores(Base):
    __tablename__ = 'autores'
    id_autor: Mapped[int] = mapped_column(INTEGER(11), primary_key=True)
    nombre: Mapped[str] = mapped_column(String(150), nullable=False)
    nacionalidad: Mapped[Optional[str]] = mapped_column(String(100))
    created_at: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP, server_default=text('current_timestamp()'))
    libros: Mapped[list['Libros']] = relationship('Libros', back_populates='autores')

class Libros(Base):
    __tablename__ = 'libros'
    __table_args__ = (
        ForeignKeyConstraint(['id_autor'], ['autores.id_autor'], name='fk_libros_autor'),
        Index('fk_libros_autor', 'id_autor')
    )
    id_libro: Mapped[int] = mapped_column(INTEGER(11), primary_key=True)
    titulo: Mapped[str] = mapped_column(String(200), nullable=False)
    isbn = mapped_column(String(20), unique=True, nullable=True) 
    id_autor: Mapped[int] = mapped_column(INTEGER(11), nullable=False)
    fecha_publicacion: Mapped[Optional[datetime.date]] = mapped_column(Date)
    numero_paginas: Mapped[Optional[int]] = mapped_column(INTEGER(11))
    created_at: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP, server_default=text('current_timestamp()'))
    autores: Mapped['Autores'] = relationship('Autores', back_populates='libros')
    
class Usuarios(Base): 
    __tablename__ = 'usuarios' 
    id_usuario: Mapped[int] = mapped_column(INTEGER(11), primary_key=True, autoincrement=True) 
    email: Mapped[str] = mapped_column(String(150), nullable=False, unique=True) 
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False) 
    is_active: Mapped[Optional[int]] = mapped_column(TINYINT(1), server_default=text("'1'")) 
    created_at: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP, server_default=text('current_timestamp()'))
