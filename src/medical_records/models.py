import uuid
from datetime import datetime
from django.db import models
from django.conf import settings
from django_cryptography.fields import encrypt


class ExpedienteClinico(models.Model):
    """
    Expediente clínico con cifrado AES-256-GCM en campos PHI.
    Los campos marcados con encrypt() se almacenan cifrados en PostgreSQL.
    La desencriptación es transparente al leer desde Python.

    HIPAA §164.312(a)(2)(iv): Cifrado y desencriptación de PHI.
    """
    id          = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    paciente    = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.PROTECT,
        related_name='expedientes_como_paciente',
        limit_choices_to={'rol': 'paciente'})
    medico      = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.PROTECT,
        related_name='expedientes_como_medico',
        limit_choices_to={'rol': 'medico'})
    fecha_apertura      = models.DateTimeField(auto_now_add=True)
    ultima_modificacion = models.DateTimeField(auto_now=True)
    activo              = models.BooleanField(default=True)

    # ── Campos PHI cifrados con AES-256-GCM ──────────────────────────────────
    diagnostico    = encrypt(models.TextField(verbose_name='Diagnóstico'))
    medicacion     = encrypt(models.TextField(verbose_name='Medicación'))
    notas_clinicas = encrypt(models.TextField(blank=True, verbose_name='Notas clínicas'))
    alergias       = encrypt(models.TextField(blank=True, verbose_name='Alergias'))
    antecedentes   = encrypt(models.TextField(blank=True, verbose_name='Antecedentes'))
    # ─────────────────────────────────────────────────────────────────────────

    class Meta:
        verbose_name        = 'Expediente Clínico'
        verbose_name_plural = 'Expedientes Clínicos'
        ordering            = ['-fecha_apertura']
        indexes             = [
            models.Index(fields=['paciente', 'activo']),
            models.Index(fields=['medico', 'activo']),
        ]

    def __str__(self):
        return f"EXP-{str(self.id)[:8].upper()} | {self.paciente.get_full_name()}"

    # ── Control de acceso ABAC ────────────────────────────────────────────────

    def user_can_access(self, user) -> bool:
        """
        Verifica si el usuario tiene acceso a ESTE expediente.
        Se llama en cada vista para prevenir IDOR.
        """
        if user.rol == 'admin':
            return True
        if user.rol == 'medico':
            return self.medico_id == user.id
        if user.rol == 'enfermero':
            return (self.paciente.pabellon == user.pabellon
                    and user.turno_activo)
        if user.rol == 'paciente':
            return self.paciente_id == user.id
        return False

    def user_can_edit(self, user) -> bool:
        return user.rol in ('admin', 'medico') and self.user_can_access(user)
