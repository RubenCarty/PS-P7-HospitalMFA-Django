from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from medical_records.models import ExpedienteClinico
from audit_logs.models import AuditLog
from audit_logs.utils import log_action
from .serializers import ExpedienteSerializer, UserProfileSerializer, AuditLogSerializer
from .permissions import IsMedicoOrAdmin, IsAdminRole, CanAccessExpediente


class ExpedienteViewSet(viewsets.ModelViewSet):
    """
    CRUD de expedientes clínicos via API REST.
    Cada rol ve solo sus expedientes (filtrado en get_queryset).
    IDOR prevention en get_object via CanAccessExpediente.
    """
    serializer_class   = ExpedienteSerializer
    permission_classes = [IsAuthenticated, IsMedicoOrAdmin]

    def get_queryset(self):
        user = self.request.user
        if user.rol == 'admin':
            return ExpedienteClinico.objects.filter(activo=True)
        if user.rol == 'medico':
            return ExpedienteClinico.objects.filter(medico=user, activo=True)
        return ExpedienteClinico.objects.none()

    def get_permissions(self):
        if self.action in ('retrieve', 'update', 'partial_update'):
            return [IsAuthenticated(), CanAccessExpediente()]
        return super().get_permissions()

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        log_action(
            usuario=request.user, accion='VIEW',
            objeto=f'ExpedienteClinico:{instance.pk}',
            ip=request.META.get('REMOTE_ADDR', ''),
        )
        return Response(self.get_serializer(instance).data)

    def perform_create(self, serializer):
        exp = serializer.save()
        log_action(
            usuario=self.request.user, accion='CREATE',
            objeto=f'ExpedienteClinico:{exp.pk}',
            ip=self.request.META.get('REMOTE_ADDR', ''),
        )


class UserProfileViewSet(viewsets.GenericViewSet):
    serializer_class   = UserProfileSerializer
    permission_classes = [IsAuthenticated]

    @action(detail=False, methods=['get'])
    def me(self, request):
        return Response(self.get_serializer(request.user).data)


class AuditLogViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class   = AuditLogSerializer
    permission_classes = [IsAuthenticated, IsAdminRole]
    queryset           = AuditLog.objects.order_by('-timestamp')[:1000]

    @action(detail=False, methods=['get'])
    def integrity(self, request):
        result = AuditLog.verify_chain_integrity()
        return Response(result)
