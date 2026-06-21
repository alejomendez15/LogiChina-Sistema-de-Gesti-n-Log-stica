from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime
from enum import Enum

class EstadoEnvio(str, Enum):
    pendiente = "pendiente"
    en_transito = "en_transito"
    en_aduana = "en_aduana"
    entregado = "entregado"

class EstadoTicket(str, Enum):
    abierto = "abierto"
    en_proceso = "en_proceso"
    cerrado = "cerrado"

# --- Usuario ---
class UsuarioCreate(BaseModel):
    nombre: str
    email: EmailStr
    password: str
    telefono: str
    calle: str
    ciudad: str
    pais: str

class UsuarioResponse(BaseModel):
    id: int
    nombre: str
    email: str
    fecha_registro: datetime
    class Config:
        from_attributes = True

# --- Auth ---
class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

# --- Casillero ---
class CasilleroResponse(BaseModel):
    id: int
    codigo: str
    activo: bool
    fecha_asignacion: datetime
    class Config:
        from_attributes = True

# --- Producto ---
class ProductoCreate(BaseModel):
    nombre: str
    peso: Optional[float] = None
    dimensiones: Optional[str] = None
    valor: Optional[float] = None

class ProductoResponse(BaseModel):
    id: int
    nombre: str
    peso: Optional[float]
    valor: Optional[float]
    class Config:
        from_attributes = True

# --- Envio ---
class EnvioResponse(BaseModel):
    id: int
    estado: EstadoEnvio
    fecha_envio: Optional[datetime]
    fecha_estimada: Optional[datetime]
    class Config:
        from_attributes = True

# --- Ticket ---
class TicketCreate(BaseModel):
    asunto: str
    mensaje: str

class TicketResponse(BaseModel):
    id: int
    asunto: str
    mensaje: str
    estado: EstadoTicket
    fecha: datetime
    class Config:
        from_attributes = True
