from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django_otp.decorators import otp_required
from .models import CustomUser


@login_required(login_url='two_factor:login')
@otp_required(login_url='two_factor:login')
def dashboard(request):
    """
    Panel principal — cada rol ve su versión del dashboard.
    El rol se lee de la BD, nunca de la sesión.
    """
    user = request.user
    context = {
        'user':  user,
        'rol':   user.rol,
        'stats': _get_stats_for_role(user),
    }
    template = {
        'admin':     'dashboard/admin.html',
        'medico':    'dashboard/medico.html',
        'enfermero': 'dashboard/enfermero.html',
        'paciente':  'dashboard/paciente.html',
    }.get(user.rol, 'dashboard/index.html')

    return render(request, template, context)


def _get_stats_for_role(user) -> dict:
    from medical_records.models import ExpedienteClinico
    if user.rol == 'admin':
        return {
            'total_usuarios':    CustomUser.objects.count(),
            'total_expedientes': ExpedienteClinico.objects.count(),
            'sin_mfa':           CustomUser.objects.filter(mfa_enabled=False).count(),
        }
    if user.rol == 'medico':
        return {
            'mis_pacientes': ExpedienteClinico.objects.filter(
                medico=user, activo=True).count(),
        }
    if user.rol == 'paciente':
        return {
            'mis_expedientes': ExpedienteClinico.objects.filter(
                paciente=user, activo=True).count(),
        }
    return {}
