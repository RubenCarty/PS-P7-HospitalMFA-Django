from django.shortcuts import render
from accounts.decorators import require_role
from .models import AuditLog


@require_role('admin')
def lista_audit(request):
    """Vista de auditoría — solo para administradores."""
    logs = AuditLog.objects.select_related('usuario').order_by('-timestamp')[:500]
    integrity = AuditLog.verify_chain_integrity()

    # Filtros opcionales
    usuario_filter = request.GET.get('usuario')
    accion_filter  = request.GET.get('accion')
    if usuario_filter:
        logs = logs.filter(usuario__username__icontains=usuario_filter)
    if accion_filter:
        logs = logs.filter(accion=accion_filter)

    return render(request, 'audit_logs/lista.html', {
        'logs':       logs,
        'integrity':  integrity,
        'acciones':   AuditLog.ACCIONES,
    })


@require_role('admin')
def verificar_integridad(request):
    """Endpoint de verificación de la cadena SHA-256 del audit log."""
    result = AuditLog.verify_chain_integrity()
    return render(request, 'audit_logs/integridad.html', {'result': result})
