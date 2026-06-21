# 📦 LogiChina — Sistema de Gestión Logística

Sistema web full stack para gestión de envíos de China a Colombia. Permite a los usuarios registrarse, obtener un casillero único, rastrear paquetes y comunicarse con asesores.

## 🚀 Tecnologías

- **Backend:** Python 3.11 + FastAPI + SQLAlchemy
- **Frontend:** HTML5 + CSS3 + Jinja2 Templates
- **Base de datos:** PostgreSQL
- **Autenticación:** JWT (JSON Web Tokens)
- **Infraestructura:** Docker + Docker Compose

## ✨ Funcionalidades

- ✅ Registro de usuario con validación de datos
- ✅ Asignación automática de casillero único al registrarse
- ✅ Autenticación segura con JWT
- ✅ Dashboard personalizado con estado de envíos
- ✅ Gestión de dirección de entrega
- ✅ Sistema de tickets para comunicación con asesores
- ✅ Interfaz responsive y amigable

## 🗂️ Estructura del proyecto

```
logistics-app/
├── app/
│   ├── main.py           # Punto de entrada FastAPI
│   ├── database.py       # Conexión PostgreSQL
│   ├── models/           # Modelos SQLAlchemy
│   ├── schemas/          # Validación Pydantic
│   ├── auth/             # Lógica JWT
│   ├── routers/          # Rutas de la API
│   ├── templates/        # Templates Jinja2
│   └── static/           # CSS y archivos estáticos
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```

## ⚙️ Instalación y uso

### Con Docker (recomendado)

```bash
git clone https://github.com/tu-usuario/logistics-app
cd logistics-app
docker-compose up --build
```

Abre http://localhost:8000

### Sin Docker

```bash
pip install -r requirements.txt

# Configura tu .env con los datos de tu PostgreSQL local
uvicorn app.main:app --reload
```

## 📊 Modelo de base de datos

| Tabla | Descripción |
|-------|-------------|
| usuarios | Datos del cliente |
| casilleros | Código único asignado al usuario |
| productos | Paquetes registrados |
| envios | Estado y fechas de cada envío |
| logistica | Historial de ubicaciones del envío |
| tickets | Consultas al asesor |
| telefonos | Teléfonos del usuario |
| direcciones | Direcciones de entrega |

## 🔐 Variables de entorno

```env
DATABASE_URL=postgresql://user:password@localhost:5432/logistics_db
SECRET_KEY=tu-clave-secreta-aqui
```

## 📬 Endpoints principales

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | /auth/registro | Página de registro |
| POST | /auth/registro | Crear cuenta |
| GET | /auth/login | Página de login |
| POST | /auth/login | Iniciar sesión |
| GET | /dashboard | Panel principal |
| GET | /casillero/ | Ver mi casillero |
| GET | /tickets/ | Ver consultas |
| POST | /tickets/crear | Crear consulta |
