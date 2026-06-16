from rest_framework import serializers
from medical_records.models import ExpedienteClinico
from accounts.models import CustomUser
from audit_logs.models import AuditLog


class ExpedienteSerializer(serializers.ModelSerializer):
    paciente_nombre = serializers.SerializerMethodField()
    medico_nombre   = serializers.SerializerMethodField()

    class Meta:
        model  = ExpedienteClinico
        fields = ['id', 'paciente', 'paciente_nombre', 'medico', 'medico_nombre',
                  'diagnostico', 'medicacion', 'notas_clinicas', 'alergias',
                  'antecedentes', 'fecha_apertura', 'ultima_modificacion', 'activo']
        read_only_fields = ['id', 'fecha_apertura', 'ultima_modificacion']

    def get_paciente_nombre(self, obj):
        return obj.paciente.get_full_name()

    def get_medico_nombre(self, obj):
        return obj.medico.get_full_name()

    def validate(self, data):
        request = self.context.get('request')
        if request and request.user.rol == 'medico':
            data['medico'] = request.user
        return data


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model  = CustomUser
        fields = ['id', 'username', 'email', 'first_name', 'last_name',
                  'rol', 'mfa_enabled', 'especialidad', 'pabellon', 'turno']
        read_only_fields = ['id', 'rol', 'mfa_enabled']


class AuditLogSerializer(serializers.ModelSerializer):
    usuario_nombre = serializers.SerializerMethodField()

    class Meta:
        model  = AuditLog
        fields = ['id', 'usuario', 'usuario_nombre', 'accion', 'objeto',
                  'ip_address', 'detalle', 'timestamp', 'hash_actual']
        read_only_fields = fields

    def get_usuario_nombre(self, obj):
        return obj.usuario.get_full_name() if obj.usuario else 'Sistema'
