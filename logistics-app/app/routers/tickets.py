from fastapi import APIRouter, Depends, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.models import Ticket, Usuario
from app.auth.jwt import decode_token

router = APIRouter(prefix="/tickets", tags=["tickets"])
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
async def tickets_page(request: Request, db: Session = Depends(get_db)):
    usuario = get_current_user(request, db)
    if not usuario:
        return RedirectResponse(url="/auth/login")
    tickets = db.query(Ticket).filter(Ticket.usuario_id == usuario.id).all()
    return templates.TemplateResponse("tickets/index.html", {
        "request": request, "usuario": usuario, "tickets": tickets
    })

@router.post("/crear")
async def crear_ticket(
    request: Request,
    asunto: str = Form(...),
    mensaje: str = Form(...),
    db: Session = Depends(get_db)
):
    usuario = get_current_user(request, db)
    if not usuario:
        return RedirectResponse(url="/auth/login")
    ticket = Ticket(usuario_id=usuario.id, asunto=asunto, mensaje=mensaje)
    db.add(ticket)
    db.commit()
    return RedirectResponse(url="/tickets/", status_code=302)
