from fastapi import Request
from fastapi.responses import JSONResponse
# Importamos todas nuestras excepciones personalizadas
from exception import (
    ReservaIdDuplicadoError,
    ReservaNoEncontradaError,
    UsuarioInvalidoFormatoError,
    FechaInvalidaFormatoError,
    ConflictoHorarioReservaError
)

# Esta función registra todos los "escuchadores" de errores en la app principal
def registrar_excepciones_handler(app):

    # Manejador 1: Error 400 Bad Request (ID duplicado)
    @app.exception_handler(ReservaIdDuplicadoError)
    async def reserva_id_duplicado_handler(request: Request, exc: ReservaIdDuplicadoError):
        return JSONResponse(
            status_code=400,
            content={"error": "Validacion de ID", "detalle": exc.message}
        )

    # Manejador 2: Error 404 Not Found (ID no existe)
    @app.exception_handler(ReservaNoEncontradaError)
    async def reserva_no_encontrada_handler(request: Request, exc: ReservaNoEncontradaError):
        return JSONResponse(
            status_code=404,
            content={"error": "No encontrado", "detalle": exc.message}
        )

    # Manejador 3: Error 422 Unprocessable Entity (Nombre de usuario malo)
    @app.exception_handler(UsuarioInvalidoFormatoError)
    async def usuario_invalido_handler(request: Request, exc: UsuarioInvalidoFormatoError):
        return JSONResponse(
            status_code=422,
            content={"error": "Validacion de Usuario", "detalle": exc.message}
        )

    # Manejador 4: Error 422 Unprocessable Entity (Fecha mala)
    @app.exception_handler(FechaInvalidaFormatoError)
    async def fecha_invalida_handler(request: Request, exc: FechaInvalidaFormatoError):
        return JSONResponse(
            status_code=422,
            content={"error": "Validacion de Fecha", "detalle": exc.message}
        )

    # Manejador 5: Error 409 Conflict (Horario imposible)
    @app.exception_handler(ConflictoHorarioReservaError)
    async def conflicto_horario_handler(request: Request, exc: ConflictoHorarioReservaError):
        return JSONResponse(
            status_code=409,
            content={"error": "Conflicto de Horario", "detalle": exc.message}
        )