from fastapi import APIRouter, Depends, HTTPException, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.models import Usuario, Telefono, Direccion, Casillero
from app.auth.jwt import hash_password, verify_password, create_access_token
import random, string

router = APIRouter(prefix="/auth", tags=["auth"])
templates = Jinja2Templates(directory="app/templates")

def generar_codigo_casillero():
    letras = ''.join(random.choices(string.ascii_uppercase, k=3))
    numeros = ''.join(random.choices(string.digits, k=4))
    return f"BOX-{letras}{numeros}"

@router.get("/registro", response_class=HTMLResponse)
async def registro_page(request: Request):
    return templates.TemplateResponse("auth/registro.html", {"request": request})

@router.post("/registro")
async def registrar_usuario(
    request: Request,
    nombre: str = Form(...),
    email: str = Form(...),
    password: str = Form(...),
    telefono: str = Form(...),
    calle: str = Form(...),
    ciudad: str = Form(...),
    pais: str = Form(...),
    db: Session = Depends(get_db)
):
    # Verificar si el email ya existe
    if db.query(Usuario).filter(Usuario.email == email).first():
        return templates.TemplateResponse("auth/registro.html", {
            "request": request,
            "error": "Este correo ya está registrado."
        })

    # Crear usuario
    nuevo_usuario = Usuario(
        nombre=nombre,
        email=email,
        hashed_password=hash_password(password)
    )
    db.add(nuevo_usuario)
    db.flush()

    # Agregar teléfono y dirección
    db.add(Telefono(usuario_id=nuevo_usuario.id, numero=telefono))
    db.add(Direccion(usuario_id=nuevo_usuario.id, calle=calle, ciudad=ciudad, pais=pais))

    # Asignar casillero automáticamente
    codigo = generar_codigo_casillero()
    while db.query(Casillero).filter(Casillero.codigo == codigo).first():
        codigo = generar_codigo_casillero()
    db.add(Casillero(codigo=codigo, usuario_id=nuevo_usuario.id))

    db.commit()
    return RedirectResponse(url="/auth/login?registered=true", status_code=302)

@router.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    return templates.TemplateResponse("auth/login.html", {"request": request})

@router.post("/login")
async def login(
    request: Request,
    email: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):
    usuario = db.query(Usuario).filter(Usuario.email == email).first()
    if not usuario or not verify_password(password, usuario.hashed_password):
        return templates.TemplateResponse("auth/login.html", {
            "request": request,
            "error": "Correo o contraseña incorrectos."
        })

    token = create_access_token({"sub": str(usuario.id)})
    response = RedirectResponse(url="/dashboard", status_code=302)
    response.set_cookie(key="access_token", value=token, httponly=True)
    return response

@router.get("/logout")
async def logout():
    response = RedirectResponse(url="/auth/login", status_code=302)
    response.delete_cookie("access_token")
    return response
