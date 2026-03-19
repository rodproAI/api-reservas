from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware # <-- IMPORTANTE PARA EL FRONTEND
from database import engine, Base
from routers import reservas, auth
from handler import registrar_excepciones_handler

# Crea las tablas
Base.metadata.create_all(bind=engine)

app = FastAPI(title="API Reservas (Actividades 7, 8, 9)")

# --- CONFIGURACIÓN DE CORS ---
# Permite que React (puerto 5173) hable con FastAPI (puerto 8000)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"], 
    allow_credentials=True,
    allow_methods=["*"], 
    allow_headers=["*"], 
)

# Conectamos las rutas
app.include_router(auth.router)
app.include_router(reservas.router)

# Registramos excepciones
registrar_excepciones_handler(app)