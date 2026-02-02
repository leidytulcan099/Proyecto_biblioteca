from fastapi import FastAPI
from app.routers import libro_router, auth
from fastapi.middleware.cors import CORSMiddleware  

app = FastAPI(
    title="API Biblioteca",
    description="Sistema de gestión de libros y autenticación de usuarios",
    version="1.0.0",
)


app.add_middleware( 
CORSMiddleware,  
allow_origins=["*"], 
allow_methods=["*"], 
allow_headers=["*"], 
) 


app.include_router(auth.router)
app.include_router(libro_router.router) 

@app.get("/")
def inicio():
    return {"mensaje": "Bienvenido a la API de la Biblioteca. Ve a /docs para ver la documentación."}

