"""Tests de RBAC + IDOR prevention."""
import pytest
from django.test import TestCase
from accounts.models import CustomUser
from medical_records.models import ExpedienteClinico


@pytest.fixture
def make_user(db):
    def _make(rol, **kwargs):
        return CustomUser.objects.create_user(
            username=f"{rol}_{id(kwargs)}",
            password='SecurePass123!',
            rol=rol, **kwargs)
    return _make


@pytest.fixture
def make_expediente(db, make_user):
    def _make(paciente=None, medico=None):
        p = paciente or make_user('paciente', first_name='Juan', last_name='Pérez')
        m = medico   or make_user('medico',   first_name='Dr',   last_name='García')
        return ExpedienteClinico.objects.create(
            paciente=p, medico=m,
            diagnostico='Hipertensión',
            medicacion='Enalapril 10mg',
        )
    return _make


class TestUserCanAccess:
    def test_admin_can_access_any_expediente(self, make_user, make_expediente):
        admin = make_user('admin')
        exp   = make_expediente()
        assert exp.user_can_access(admin) is True

    def test_medico_can_access_own_expediente(self, make_user, make_expediente):
        medico = make_user('medico')
        exp    = make_expediente(medico=medico)
        assert exp.user_can_access(medico) is True

    def test_medico_cannot_access_other_medico_expediente(self, make_user, make_expediente):
        otro_medico = make_user('medico')
        exp = make_expediente()   # expediente de otro médico
        assert exp.user_can_access(otro_medico) is False

    def test_paciente_can_access_own_expediente(self, make_user, make_expediente):
        paciente = make_user('paciente')
        exp      = make_expediente(paciente=paciente)
        assert exp.user_can_access(paciente) is True

    def test_paciente_cannot_access_other_expediente(self, make_user, make_expediente):
        otro_paciente = make_user('paciente')
        exp = make_expediente()    # expediente de otro paciente
        assert exp.user_can_access(otro_paciente) is False

    def test_enfermero_cannot_edit(self, make_user, make_expediente):
        enf = make_user('enfermero', pabellon='A', turno='mañana')
        exp = make_expediente()
        # Puede acceder si turno activo y pabellón coincide, pero no editar
        assert exp.user_can_edit(enf) is False


class TestUserCanEdit:
    def test_medico_can_edit_own(self, make_user, make_expediente):
        medico = make_user('medico')
        exp    = make_expediente(medico=medico)
        assert exp.user_can_edit(medico) is True

    def test_paciente_cannot_edit(self, make_user, make_expediente):
        paciente = make_user('paciente')
        exp      = make_expediente(paciente=paciente)
        assert exp.user_can_edit(paciente) is False
