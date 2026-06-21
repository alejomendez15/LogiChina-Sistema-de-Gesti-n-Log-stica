from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Boolean, Text, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base
import enum

class EstadoEnvio(str, enum.Enum):
    pendiente = "pendiente"
    en_transito = "en_transito"
    en_aduana = "en_aduana"
    entregado = "entregado"

class EstadoTicket(str, enum.Enum):
    abierto = "abierto"
    en_proceso = "en_proceso"
    cerrado = "cerrado"

class Usuario(Base):
    __tablename__ = "usuarios"
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    activo = Column(Boolean, default=True)
    fecha_registro = Column(DateTime(timezone=True), server_default=func.now())

    telefonos = relationship("Telefono", back_populates="usuario")
    direcciones = relationship("Direccion", back_populates="usuario")
    casillero = relationship("Casillero", back_populates="usuario", uselist=False)
    tickets = relationship("Ticket", back_populates="usuario")

class Telefono(Base):
    __tablename__ = "telefonos"
    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"))
    numero = Column(String(20), nullable=False)
    tipo = Column(String(20), default="movil")
    usuario = relationship("Usuario", back_populates="telefonos")

class Direccion(Base):
    __tablename__ = "direcciones"
    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"))
    calle = Column(String(200), nullable=False)
    ciudad = Column(String(100), nullable=False)
    pais = Column(String(100), nullable=False)
    codigo_postal = Column(String(20))
    usuario = relationship("Usuario", back_populates="direcciones")

class Casillero(Base):
    __tablename__ = "casilleros"
    id = Column(Integer, primary_key=True, index=True)
    codigo = Column(String(20), unique=True, nullable=False)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), unique=True)
    activo = Column(Boolean, default=True)
    fecha_asignacion = Column(DateTime(timezone=True), server_default=func.now())
    usuario = relationship("Usuario", back_populates="casillero")
    productos = relationship("Producto", back_populates="casillero")

class Producto(Base):
    __tablename__ = "productos"
    id = Column(Integer, primary_key=True, index=True)
    casillero_id = Column(Integer, ForeignKey("casilleros.id"))
    nombre = Column(String(200), nullable=False)
    peso = Column(Float)
    dimensiones = Column(String(50))
    valor = Column(Float)
    casillero = relationship("Casillero", back_populates="productos")
    envio = relationship("Envio", back_populates="producto", uselist=False)

class Envio(Base):
    __tablename__ = "envios"
    id = Column(Integer, primary_key=True, index=True)
    producto_id = Column(Integer, ForeignKey("productos.id"))
    estado = Column(Enum(EstadoEnvio), default=EstadoEnvio.pendiente)
    fecha_envio = Column(DateTime(timezone=True))
    fecha_estimada = Column(DateTime(timezone=True))
    fecha_entrega = Column(DateTime(timezone=True))
    producto = relationship("Producto", back_populates="envio")
    logistica = relationship("Logistica", back_populates="envio")

class Logistica(Base):
    __tablename__ = "logistica"
    id = Column(Integer, primary_key=True, index=True)
    envio_id = Column(Integer, ForeignKey("envios.id"))
    ubicacion_actual = Column(String(200))
    descripcion = Column(Text)
    fecha = Column(DateTime(timezone=True), server_default=func.now())
    envio = relationship("Envio", back_populates="logistica")

class Ticket(Base):
    __tablename__ = "tickets"
    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"))
    asunto = Column(String(200), nullable=False)
    mensaje = Column(Text, nullable=False)
    estado = Column(Enum(EstadoTicket), default=EstadoTicket.abierto)
    fecha = Column(DateTime(timezone=True), server_default=func.now())
    usuario = relationship("Usuario", back_populates="tickets")
