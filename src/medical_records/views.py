from django.shortcuts import render, get_object_or_404, redirect
from django.http import Http404
from django.contrib import messages
from .models import ExpedienteClinico
from .forms import ExpedienteForm
from accounts.decorators import require_role
from audit_logs.utils import log_action


@require_role('admin', 'medico', 'enfermero', 'paciente')
def lista_expedientes(request):
    """Lista expedientes según el rol — cada rol ve solo lo que le corresponde."""
    user = request.user
    if user.rol == 'admin':
        qs = ExpedienteClinico.objects.filter(activo=True)
    elif user.rol == 'medico':
        qs = ExpedienteClinico.objects.filter(medico=user, activo=True)
    elif user.rol == 'enfermero':
        qs = ExpedienteClinico.objects.filter(
            paciente__pabellon=user.pabellon, activo=True)
    else:  # paciente
        qs = ExpedienteClinico.objects.filter(paciente=user, activo=True)

    return render(request, 'medical_records/lista.html', {'expedientes': qs})


@require_role('admin', 'medico', 'enfermero', 'paciente')
def detalle_expediente(request, pk):
    """
    Detalle con IDOR prevention:
    user_can_access() verifica el objeto específico, no solo el rol.
    """
    expediente = get_object_or_404(ExpedienteClinico, pk=pk, activo=True)

    if not expediente.user_can_access(request.user):
        # Http404 en lugar de 403 — no revela si el expediente existe
        raise Http404

    log_action(
        usuario=request.user,
        accion='VIEW',
        objeto=f'ExpedienteClinico:{pk}',
        ip=_get_ip(request),
        detalle=f"Acceso al expediente de {expediente.paciente.get_full_name()}",
    )

    return render(request, 'medical_records/detalle.html', {
        'expediente':    expediente,
        'puede_editar':  expediente.user_can_edit(request.user),
    })


@require_role('admin', 'medico')
def crear_expediente(request):
    if request.method == 'POST':
        form = ExpedienteForm(request.POST)
        if form.is_valid():
            exp = form.save(commit=False)
            if request.user.rol == 'medico':
                exp.medico = request.user
            exp.save()
            log_action(
                usuario=request.user, accion='CREATE',
                objeto=f'ExpedienteClinico:{exp.pk}',
                ip=_get_ip(request),
                detalle=f"Creación expediente para {exp.paciente.get_full_name()}",
            )
            messages.success(request, 'Expediente creado correctamente.')
            return redirect('medical_records:detalle', pk=exp.pk)
    else:
        form = ExpedienteForm()
    return render(request, 'medical_records/form.html', {'form': form, 'accion': 'Crear'})


@require_role('admin', 'medico')
def editar_expediente(request, pk):
    expediente = get_object_or_404(ExpedienteClinico, pk=pk, activo=True)
    if not expediente.user_can_edit(request.user):
        raise Http404

    if request.method == 'POST':
        form = ExpedienteForm(request.POST, instance=expediente)
        if form.is_valid():
            form.save()
            log_action(
                usuario=request.user, accion='UPDATE',
                objeto=f'ExpedienteClinico:{pk}',
                ip=_get_ip(request),
                detalle="Actualización de campos PHI",
            )
            messages.success(request, 'Expediente actualizado.')
            return redirect('medical_records:detalle', pk=pk)
    else:
        form = ExpedienteForm(instance=expediente)
    return render(request, 'medical_records/form.html', {'form': form, 'accion': 'Editar'})


def _get_ip(request) -> str:
    forwarded = request.META.get('HTTP_X_FORWARDED_FOR')
    return forwarded.split(',')[0] if forwarded else request.META.get('REMOTE_ADDR', '')
