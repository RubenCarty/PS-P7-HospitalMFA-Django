import uuid
from django.contrib.auth.models import AbstractUser
from django.db import models


class CustomUser(AbstractUser):
    """
    Usuario hospitalario con soporte MFA y RBAC.
    El campo `rol` determina el nivel de acceso al sistema.
    Los atributos extra (especialidad, pabellón, turno) habilitan ABAC.
    """
    ROLES = [
        ('admin',     'Administrador'),
        ('medico',    'Médico'),
        ('enfermero', 'Enfermero/a'),
        ('paciente',  'Paciente'),
    ]
    TURNOS = [
        ('mañana', 'Mañana  (06:00–14:00)'),
        ('tarde',  'Tarde   (14:00–22:00)'),
        ('noche',  'Noche   (22:00–06:00)'),
    ]

    id           = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    rol          = models.CharField(max_length=20, choices=ROLES, default='paciente', db_index=True)
    phone_number = models.CharField(max_length=20, blank=True)
    mfa_enabled  = models.BooleanField(default=False)
    # Atributos ABAC
    especialidad = models.CharField(max_length=100, blank=True, help_text='Solo para médicos')
    pabellon     = models.CharField(max_length=50,  blank=True, help_text='Solo para enfermeros')
    turno        = models.CharField(max_length=10,  blank=True, choices=TURNOS,
                                    help_text='Solo para enfermeros')
    created_at   = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name        = 'Usuario'
        verbose_name_plural = 'Usuarios'
        db_table            = 'accounts_user'
        indexes             = [models.Index(fields=['rol'])]

    def __str__(self):
        return f"{self.get_full_name()} [{self.get_rol_display()}]"

    @property
    def turno_activo(self) -> bool:
        """Verifica si el turno del enfermero está activo ahora."""
        from datetime import datetime
        hora = datetime.now().hour
        turnos_activos = {
            'mañana': range(6, 14),
            'tarde':  range(14, 22),
            'noche':  list(range(22, 24)) + list(range(0, 6)),
        }
        return hora in turnos_activos.get(self.turno, [])
