from fastapi import APIRouter, Depends, HTTPException, status 
from fastapi.security import OAuth2PasswordRequestForm 
from sqlalchemy.orm import Session 
from datetime import timedelta 


from app.core.dependencies import get_session 
from app.core.seguridad import crear_token_acceso, verificar_password 
from app.services import usuario_service 
from app.models.schemas.usuarios import UsuarioOut, UsuarioCreate 

router = APIRouter( 
    prefix="/auth", 
    tags=["Autenticación"] 
) 

@router.post("/registrar", response_model=UsuarioOut, status_code=status.HTTP_201_CREATED) 
def registrar_usuario(usuario_entrada: UsuarioCreate, session: Session = Depends(get_session)): 
    usuario_db = usuario_service.obtener_usuario_por_email(session, email=usuario_entrada.email) 
    if usuario_db: 
        raise HTTPException( 
            status_code=400, 
            detail="El correo electrónico ya está registrado." 
        ) 
    return usuario_service.crear_usuario(session, usuario_entrada) 

@router.post("/login") 
def login( 
    form_data: OAuth2PasswordRequestForm = Depends(), 
    session: Session = Depends(get_session) 
): 
     
    usuario = usuario_service.obtener_usuario_por_email(session, email=form_data.username) 
     
    
    if not usuario or not verificar_password(form_data.password, usuario.hashed_password): 
        raise HTTPException( 
            status_code=status.HTTP_401_UNAUTHORIZED, 
            detail="Credenciales incorrectas", 
            headers={"WWW-Authenticate": "Bearer"}, 
        ) 
        
    
   
    token_acceso = crear_token_acceso(data={"sub": usuario.email}) 
    return { 
        "access_token": token_acceso, 
        "token_type": "bearer" 
    }