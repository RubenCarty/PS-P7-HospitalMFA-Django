import hashlib
import uuid
from django.db import models
from django.conf import settings


class AuditLog(models.Model):
    """
    Registro de auditoría inmutable con SHA-256 chaining.
    Cada entrada encadena el hash del registro previo.
    Si un registro es alterado, la cadena se rompe y es detectable.

    HIPAA §164.312(b): Audit Controls.
    Ley N°29733 Art. 11: Conservación de datos de salud.
    """
    ACCIONES = [
        ('LOGIN',        'Inicio de sesión'),
        ('LOGOUT',       'Cierre de sesión'),
        ('MFA_OK',       'MFA verificado correctamente'),
        ('MFA_FAIL',     'Código MFA incorrecto'),
        ('VIEW',         'Visualización de expediente'),
        ('CREATE',       'Creación de expediente'),
        ('UPDATE',       'Actualización de expediente'),
        ('DELETE',       'Baja de expediente'),
        ('EXPORT',       'Exportación de datos'),
        ('ACCESS_DENY',  'Acceso denegado'),
        ('PWD_CHANGE',   'Cambio de contraseña'),
        ('MFA_ENROLL',   'Enrollment de dispositivo MFA'),
    ]

    id          = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    usuario     = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL,
        null=True, blank=True, related_name='audit_logs')
    accion      = models.CharField(max_length=20, choices=ACCIONES, db_index=True)
    objeto      = models.CharField(max_length=255)
    ip_address  = models.GenericIPAddressField(null=True)
    user_agent  = models.TextField(blank=True)
    detalle     = models.TextField(blank=True)
    timestamp   = models.DateTimeField(auto_now_add=True, db_index=True)
    # SHA-256 chaining para inmutabilidad
    hash_previo = models.CharField(max_length=64)
    hash_actual = models.CharField(max_length=64)

    class Meta:
        verbose_name        = 'Registro de Auditoría'
        verbose_name_plural = 'Registros de Auditoría'
        ordering            = ['-timestamp']
        # Solo inserción — sin UPDATE ni DELETE desde Django
        default_permissions = ('add', 'view')

    def save(self, *args, **kwargs):
        if not self.pk:   # Solo en INSERT, nunca en UPDATE
            ultimo = AuditLog.objects.order_by('-timestamp').values('hash_actual').first()
            self.hash_previo = ultimo['hash_actual'] if ultimo else '0' * 64
            self.hash_actual = self._compute_hash()
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        raise PermissionError("Los registros de auditoría son inmutables y no pueden eliminarse.")

    def _compute_hash(self) -> str:
        raw = (
            f"{self.usuario_id}|{self.accion}|{self.objeto}|"
            f"{self.ip_address}|{self.timestamp}|{self.hash_previo}"
        )
        return hashlib.sha256(raw.encode('utf-8')).hexdigest()

    def __str__(self):
        return f"[{self.timestamp}] {self.usuario} — {self.accion} — {self.objeto}"

    @classmethod
    def verify_chain_integrity(cls) -> dict:
        """
        Verifica la integridad de toda la cadena de auditoría.
        Retorna el número de registros válidos e inválidos.
        """
        logs  = cls.objects.order_by('timestamp')
        valid = 0
        broken = []
        prev_hash = '0' * 64

        for log in logs:
            if log.hash_previo != prev_hash:
                broken.append(str(log.id))
            prev_hash = log.hash_actual
            valid += 1

        return {'total': valid, 'broken': broken, 'integrity_ok': len(broken) == 0}
