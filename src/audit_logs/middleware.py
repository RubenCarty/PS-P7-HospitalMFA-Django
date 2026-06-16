from .utils import log_action

RUTAS_AUDITADAS = ['/expedientes/', '/api/v1/expedientes/', '/auditoria/']


class AuditMiddleware:
    """
    Middleware que registra automáticamente accesos a rutas sensibles.
    Solo audita usuarios autenticados con MFA verificado.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)

        if (request.user.is_authenticated
                and hasattr(request.user, 'is_verified')
                and request.user.is_verified()
                and any(request.path.startswith(r) for r in RUTAS_AUDITADAS)
                and request.method in ('GET', 'POST', 'PUT', 'PATCH', 'DELETE')):

            accion_map = {
                'GET':    'VIEW',
                'POST':   'CREATE',
                'PUT':    'UPDATE',
                'PATCH':  'UPDATE',
                'DELETE': 'DELETE',
            }

            if response.status_code == 403:
                accion = 'ACCESS_DENY'
            else:
                accion = accion_map.get(request.method, 'VIEW')

            log_action(
                usuario    = request.user,
                accion     = accion,
                objeto     = request.path,
                ip         = request.META.get('REMOTE_ADDR', ''),
                user_agent = request.META.get('HTTP_USER_AGENT', ''),
                detalle    = f"HTTP {response.status_code}",
            )

        return response
