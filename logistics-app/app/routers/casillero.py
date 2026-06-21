from fastapi import APIRouter, Depends, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.models import Usuario, Casillero
from app.auth.jwt import decode_token

router = APIRouter(prefix="/casillero", tags=["casillero"])
templates = Jinja2Templates(directory="app/templates")

def get_current_user(request: Request, db: Session):
    token = request.cookies.get("access_token")
    if not token:
        return None
    payload = decode_token(token)
    if not payload:
        return None
    return db.query(Usuario).filter(Usuario.id == int(payload["sub"])).first()

@router.get("/", response_class=HTMLResponse)
async def casillero_page(request: Request, db: Session = Depends(get_db)):
    usuario = get_current_user(request, db)
    if not usuario:
        return RedirectResponse(url="/auth/login")
    casillero = db.query(Casillero).filter(Casillero.usuario_id == usuario.id).first()
    return templates.TemplateResponse("casillero/index.html", {
        "request": request, "usuario": usuario, "casillero": casillero
    })
