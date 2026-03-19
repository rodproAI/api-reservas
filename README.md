# API de Reservas de Salas (POS MVP)

Este proyecto es una aplicación Full-Stack para la gestión de reservas de salas, desarrollado como parte de las actividades prácticas del curso. Incluye un backend robusto con Python y un frontend reactivo.

## Características Principales
* **Backend:** Construido con FastAPI y Python.
* **Base de Datos:** SQLite implementado a través de SQLAlchemy (ORM).
* **Seguridad:** Autenticación de endpoints mediante JSON Web Tokens (JWT) y bcrypt.
* **Manejo de Errores:** Excepciones personalizadas para validaciones de formato, conflictos de horario e IDs duplicados.
* **Frontend:** Desarrollado en React utilizando Vite, con conexión a la API mediante Fetch y soporte de CORS.

## Requisitos Previos
* Python 3.10+
* Node.js y npm instalados

## Instrucciones de Instalación y Ejecución

### 1. Levantar el Backend
Abre una terminal en la raíz del proyecto, activa el entorno virtual y ejecuta:
```bash
.\.venv\Scripts\activate
pip install -r requirements.txt # (Asegúrate de tener instaladas las dependencias previas)
uvicorn main:app --reload