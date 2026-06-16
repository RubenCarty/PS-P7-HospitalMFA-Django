"""Tests de cifrado AES-256-GCM en campos PHI."""
import pytest
from accounts.models import CustomUser
from medical_records.models import ExpedienteClinico


@pytest.fixture
def paciente(db):
    return CustomUser.objects.create_user(
        username='pac_enc', password='Test123!', rol='paciente',
        first_name='Carlos', last_name='Ruiz')


@pytest.fixture
def medico(db):
    return CustomUser.objects.create_user(
        username='med_enc', password='Test123!', rol='medico',
        first_name='Dra', last_name='López')


@pytest.mark.django_db
class TestPHIEncryption:
    DIAGNOSTICO = "Diabetes mellitus tipo 2 con complicaciones renales"
    MEDICACION  = "Metformina 850mg, Insulina Glargina 20UI nocturna"

    def test_phi_stored_and_retrieved_correctly(self, paciente, medico):
        """El campo cifrado debe devolver el texto original al leer."""
        exp = ExpedienteClinico.objects.create(
            paciente=paciente, medico=medico,
            diagnostico=self.DIAGNOSTICO,
            medicacion=self.MEDICACION,
        )
        recuperado = ExpedienteClinico.objects.get(pk=exp.pk)
        assert recuperado.diagnostico == self.DIAGNOSTICO
        assert recuperado.medicacion  == self.MEDICACION

    def test_phi_not_stored_in_plaintext(self, paciente, medico):
        """
        Verifica que el diagnóstico no se pueda leer como texto plano
        consultando la BD directamente con raw SQL.
        """
        from django.db import connection
        exp = ExpedienteClinico.objects.create(
            paciente=paciente, medico=medico,
            diagnostico=self.DIAGNOSTICO,
            medicacion=self.MEDICACION,
        )
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT diagnostico FROM medical_records_expedienteclinico WHERE id = %s",
                [str(exp.pk)]
            )
            raw_value = cursor.fetchone()[0]
        # El valor crudo NO debe contener el diagnóstico en texto plano
        assert self.DIAGNOSTICO not in str(raw_value)

    def test_empty_phi_fields_allowed(self, paciente, medico):
        exp = ExpedienteClinico.objects.create(
            paciente=paciente, medico=medico,
            diagnostico='Diagnóstico base',
            medicacion='Ninguna',
            notas_clinicas='',
            alergias='',
        )
        recuperado = ExpedienteClinico.objects.get(pk=exp.pk)
        assert recuperado.notas_clinicas == ''
        assert recuperado.alergias == ''
