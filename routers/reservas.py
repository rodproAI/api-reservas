from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field, field_validator, model_validator
from typing import Optional
from sqlalchemy.orm import Session
import re
from datetime import datetime

# Importamos lo que creamos en database.py y exception.py
from database import get_db, ReservaDB
from exception import (
    UsuarioInvalidoFormatoError, 
    FechaInvalidaFormatoError, 
    ConflictoHorarioReservaError, 
    ReservaIdDuplicadoError, 
    ReservaNoEncontradaError
)

# IMPORTANTE: Importamos la dependencia de seguridad para proteger las rutas
from security import get_current_user

router = APIRouter(
    prefix="/booking/rooms",
    tags=["Reservas"]
)

# --- Modelo de Validación de Datos (Pydantic) ---
class ReservaCreate(BaseModel):
    id: int              
    nombre_sala: str     
    usuario: str         
    fecha: str           
    hora_inicio: str = Field(pattern=r"^(0[0-9]|1[0-9]|2[0-3]):[0-5][0-9]$") 
    hora_fin: str = Field(pattern=r"^(0[0-9]|1[0-9]|2[0-3]):[0-5][0-9]$")
    proposito: Optional[str] = None

    @field_validator('usuario')
    def validar_usuario(cls, valor):
        if not re.match(r"^[A-Za-zÁÉÍÓÚáéíóúÑñ\s]+$", valor):
            raise UsuarioInvalidoFormatoError(usuario=valor)
        return valor

    @field_validator('fecha')
    def validar_fecha(cls, valor):
        try:
            datetime.strptime(valor, "%Y-%m-%d")
        except ValueError:
            raise FechaInvalidaFormatoError(fecha_enviada=valor)
        return valor
    
    @model_validator(mode='after')
    def validar_horas_coherentes(self):
        inicio = datetime.strptime(self.hora_inicio, "%H:%M")
        fin = datetime.strptime(self.hora_fin, "%H:%M")
        if fin <= inicio:
            raise ConflictoHorarioReservaError(sala=self.nombre_sala, fecha=self.fecha, inicio=self.hora_inicio, fin=self.hora_fin)
        return self

# ==========================================
# CRUD COMPLETO (Ahora protegido por JWT)
# ==========================================

# 1. READ (Leer todas)
@router.get("/")
def obtener_todas_las_reservas(db: Session = Depends(get_db), usuario_actual: dict = Depends(get_current_user)):
    """Obtiene todas las reservas desde la base de datos (GET). PROTEGIDO."""
    return db.query(ReservaDB).all()

# 2. READ (Leer una por ID)
@router.get("/{reserva_id}")
def obtener_reserva_por_id(reserva_id: int, db: Session = Depends(get_db), usuario_actual: dict = Depends(get_current_user)):
    """Obtiene una reserva específica por ID (GET). PROTEGIDO."""
    reserva = db.query(ReservaDB).filter(ReservaDB.id == reserva_id).first()
    
    if not reserva:
        raise ReservaNoEncontradaError(reserva_id=reserva_id)
    return reserva

# 3. CREATE (Crear)
@router.post("/")
def crear_reserva(reserva: ReservaCreate, db: Session = Depends(get_db), usuario_actual: dict = Depends(get_current_user)):
    """Crea una nueva reserva en la base de datos. PROTEGIDO."""
    reserva_existente = db.query(ReservaDB).filter(ReservaDB.id == reserva.id).first()
    if reserva_existente:
        raise ReservaIdDuplicadoError(reserva_id=reserva.id)
    
    nueva_reserva_db = ReservaDB(
        id=reserva.id,
        nombre_sala=reserva.nombre_sala,
        usuario=reserva.usuario,
        fecha=reserva.fecha,
        hora_inicio=reserva.hora_inicio,
        hora_fin=reserva.hora_fin,
        proposito=reserva.proposito
    )
    
    db.add(nueva_reserva_db)
    db.commit()
    db.refresh(nueva_reserva_db)
    return {"mensaje": "Reserva guardada exitosamente", "reserva": nueva_reserva_db}

# 4. UPDATE (Actualizar)
@router.put("/{reserva_id}")
def actualizar_reserva(reserva_id: int, reserva_actualizada: ReservaCreate, db: Session = Depends(get_db), usuario_actual: dict = Depends(get_current_user)):
    """Actualiza los datos de una reserva existente (PUT). PROTEGIDO."""
    reserva = db.query(ReservaDB).filter(ReservaDB.id == reserva_id).first()
    
    if not reserva:
        raise ReservaNoEncontradaError(reserva_id=reserva_id)
    
    # Actualizamos los campos
    reserva.nombre_sala = reserva_actualizada.nombre_sala
    reserva.usuario = reserva_actualizada.usuario
    reserva.fecha = reserva_actualizada.fecha
    reserva.hora_inicio = reserva_actualizada.hora_inicio
    reserva.hora_fin = reserva_actualizada.hora_fin
    reserva.proposito = reserva_actualizada.proposito
    
    db.commit()
    db.refresh(reserva)
    return {"mensaje": f"Reserva {reserva_id} actualizada", "reserva": reserva}

# 5. DELETE (Eliminar)
@router.delete("/{reserva_id}")
def eliminar_reserva(reserva_id: int, db: Session = Depends(get_db), usuario_actual: dict = Depends(get_current_user)):
    """Elimina una reserva de la base de datos (DELETE). PROTEGIDO."""
    reserva = db.query(ReservaDB).filter(ReservaDB.id == reserva_id).first()
    
    if not reserva:
        raise ReservaNoEncontradaError(reserva_id=reserva_id)
        
    db.delete(reserva)
    db.commit()
    return {"mensaje": f"Reserva con ID {reserva_id} eliminada correctamente"}