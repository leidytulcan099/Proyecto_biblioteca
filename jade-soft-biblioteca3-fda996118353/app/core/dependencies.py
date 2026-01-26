from fastapi import Depends, HTTPException, status 
from fastapi.security import OAuth2PasswordBearer 
import jwt  
from sqlalchemy.orm import Session 

from app.core.config import settings 
from app.core.database import SessionLocal 
from app.services import usuario_service  


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login") 

def get_session(): 
    db = SessionLocal() 
    try: 
        yield db 
    finally: 
        db.close() 

def get_current_user(token: str = Depends(oauth2_scheme), session: Session = Depends(get_session)): 
    """ 
    Valida el token JWT. Si es inválido, lanza una excepción 401. 
    """ 
    credentials_exception = HTTPException( 
        status_code=status.HTTP_401_UNAUTHORIZED, 
        detail="No se pudo validar el token", 
        headers={"WWW-Authenticate": "Bearer"}, 
    ) 
     
    try: 
        
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM]) 
        email: str = payload.get("sub") 
         
        if email is None: 
            raise credentials_exception 
             
    except Exception: 
        raise credentials_exception 
         
    
    user = usuario_service.obtener_usuario_por_email(session, email=email) 
    if user is None: 
        raise credentials_exception 
         
    return user