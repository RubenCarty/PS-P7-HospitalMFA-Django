from functools import wraps
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.shortcuts import redirect
from django_otp.decorators import otp_required


def require_role(*roles):
    """
    Decorador de seguridad de 3 capas:
    1. login_required       → usuario autenticado
    2. otp_required         → usuario ha pasado el 2do factor MFA
    3. rol verificado en BD → rol leído de request.user.rol (servidor), nunca de cookie/sesión
    """
    def decorator(view_func):
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            # Capa 1: autenticación
            if not request.user.is_authenticated:
                return redirect('two_factor:login')
            # Capa 2: MFA verificado
            if not request.user.is_verified():
                return redirect('two_factor:login')
            # Capa 3: rol (leído de BD, nunca de sesión)
            if request.user.rol not in roles:
                return HttpResponseForbidden(
                    "<h1>403 — Acceso Denegado</h1>"
                    "<p>Tu rol no tiene permiso para esta acción.</p>"
                    "<a href='/dashboard/'>← Volver al panel</a>"
                )
            return view_func(request, *args, **kwargs)
        return wrapper
    return decorator


def require_mfa(view_func):
    """Acceso restringido a cualquier rol, pero exige MFA completado."""
    @wraps(view_func)
    @login_required(login_url='two_factor:login')
    @otp_required(login_url='two_factor:login')
    def wrapper(request, *args, **kwargs):
        return view_func(request, *args, **kwargs)
    return wrapper
