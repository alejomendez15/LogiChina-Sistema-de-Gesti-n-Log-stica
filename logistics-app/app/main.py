from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse
from app.database import engine
from app.models import models
from app.routers import auth, casillero, tickets
from app.auth.jwt import decode_token
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.models import Usuario

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="LogiChina - Sistema de Logística")
app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")

app.include_router(auth.router)
app.include_router(casillero.router)
app.include_router(tickets.router)

@app.get("/")
async def root():
    return RedirectResponse(url="/auth/login")

@app.get("/dashboard")
async def dashboard(request: Request):
    token = request.cookies.get("access_token")
    if not token:
        return RedirectResponse(url="/auth/login")
    payload = decode_token(token)
    if not payload:
        return RedirectResponse(url="/auth/login")
    db = SessionLocal()
    usuario = db.query(Usuario).filter(Usuario.id == int(payload["sub"])).first()
    db.close()
    return templates.TemplateResponse("dashboard/index.html", {
        "request": request, "usuario": usuario
    })
