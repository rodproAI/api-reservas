class ReservaException(Exception):
    """Excepción base para el módulo de reservas."""
    pass

# Excepción 1: Cuando el ID ya existe al intentar crear una reserva
class ReservaIdDuplicadoError(ReservaException):
    def __init__(self, reserva_id: int):
        self.message = f"Invalido: La reserva con ID {reserva_id} ya existe en el sistema."
        self.reserva_id = reserva_id

# Excepción 2: Cuando no se encuentra el ID para mostrar, actualizar o borrar
class ReservaNoEncontradaError(ReservaException):
    def __init__(self, reserva_id: int):
        self.message = f"Error 404: La reserva con ID {reserva_id} no existe."
        self.reserva_id = reserva_id

# Excepción 3: Validación personalizada cuando el nombre de usuario tiene números
class UsuarioInvalidoFormatoError(ReservaException):
    def __init__(self, usuario: str, message: str = None):
        self.usuario = usuario
        self.message = message or f"Invalido: El nombre de usuario '{usuario}' contiene números o caracteres prohibidos."

# Excepción 4: Validación personalizada cuando el formato de fecha es incorrecto (YYYY-MM-DD)
class FechaInvalidaFormatoError(ReservaException):
    def __init__(self, fecha_enviada: str):
        self.message = f"Invalido: La fecha enviada '{fecha_enviada}' no cumple con el formato YYYY-MM-DD o no es una fecha real."
        self.fecha_enviada = fecha_enviada

# Excepción 5: Validación personalizada cruzada (hora_fin debe ser mayor a hora_inicio)
class ConflictoHorarioReservaError(ReservaException):
    def __init__(self, sala: str, fecha: str, inicio: str, fin: str):
        self.message = f"Invalido: Conflicto de horario en {sala} el dia {fecha}. La hora de fin ({fin}) no puede ser antes o igual a la hora de inicio ({inicio})."