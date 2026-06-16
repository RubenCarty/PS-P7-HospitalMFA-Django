from .models import AuditLog


def log_action(usuario, accion: str, objeto: str,
               ip: str = '', detalle: str = '', user_agent: str = '') -> AuditLog:
    """
    Registra una acción en el audit log inmutable.
    Llamar en cada vista que accede, crea, modifica o exporta datos clínicos.
    """
    return AuditLog.objects.create(
        usuario    = usuario,
        accion     = accion,
        objeto     = objeto,
        ip_address = ip or '0.0.0.0',
        user_agent = user_agent[:500] if user_agent else '',
        detalle    = detalle[:1000] if detalle else '',
    )
