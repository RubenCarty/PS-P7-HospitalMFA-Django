"""Tests de la API REST — autenticación JWT + permisos por rol."""
import pytest
from django.urls import reverse
from rest_framework.test import APIClient
from accounts.models import CustomUser
from medical_records.models import ExpedienteClinico


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def make_user(db):
    def _make(rol, **kw):
        return CustomUser.objects.create_user(
            username=f"{rol}_{id(kw)}", password='SecurePass123!',
            rol=rol, **kw)
    return _make


@pytest.mark.django_db
class TestExpedienteAPI:
    def test_unauthenticated_request_returns_401(self, api_client):
        resp = api_client.get('/api/v1/expedientes/')
        assert resp.status_code == 401

    def test_paciente_cannot_list_expedientes_api(self, api_client, make_user):
        user = make_user('paciente')
        api_client.force_authenticate(user=user)
        resp = api_client.get('/api/v1/expedientes/')
        assert resp.status_code == 403

    def test_medico_can_list_expedientes(self, api_client, make_user):
        medico = make_user('medico')
        api_client.force_authenticate(user=medico)
        resp = api_client.get('/api/v1/expedientes/')
        assert resp.status_code == 200
        assert 'results' in resp.data or isinstance(resp.data, list)

    def test_medico_cannot_see_other_medico_expediente(self, api_client, make_user):
        medico1  = make_user('medico')
        medico2  = make_user('medico')
        paciente = make_user('paciente')
        exp = ExpedienteClinico.objects.create(
            paciente=paciente, medico=medico1,
            diagnostico='Test', medicacion='Test')

        api_client.force_authenticate(user=medico2)
        resp = api_client.get(f'/api/v1/expedientes/{exp.pk}/')
        assert resp.status_code in (403, 404)

    def test_admin_can_see_all_expedientes(self, api_client, make_user):
        admin    = make_user('admin')
        paciente = make_user('paciente')
        medico   = make_user('medico')
        ExpedienteClinico.objects.create(
            paciente=paciente, medico=medico,
            diagnostico='Test', medicacion='Test')

        api_client.force_authenticate(user=admin)
        resp = api_client.get('/api/v1/expedientes/')
        assert resp.status_code == 200


@pytest.mark.django_db
class TestAuditLogAPI:
    def test_only_admin_can_access_audit_api(self, api_client, make_user):
        medico = make_user('medico')
        api_client.force_authenticate(user=medico)
        resp = api_client.get('/api/v1/audit-logs/')
        assert resp.status_code == 403

    def test_admin_can_access_audit_api(self, api_client, make_user):
        admin = make_user('admin')
        api_client.force_authenticate(user=admin)
        resp = api_client.get('/api/v1/audit-logs/')
        assert resp.status_code == 200
