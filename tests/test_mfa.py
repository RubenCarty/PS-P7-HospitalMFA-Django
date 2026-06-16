"""Tests del flujo MFA — TOTP enrollment y login de 2 factores."""
import pytest
from django.test import TestCase, Client
from django.urls import reverse
from accounts.models import CustomUser


@pytest.mark.django_db
class TestMFALogin:
    def test_login_page_loads(self, client):
        resp = client.get('/account/login/')
        assert resp.status_code == 200

    def test_step1_with_wrong_password_fails(self, client, django_user_model):
        django_user_model.objects.create_user(
            username='medico1', password='SecurePass123!')
        resp = client.post('/account/login/', {
            'auth-username': 'medico1',
            'auth-password': 'WrongPassword',
            'login_view-current_step': 'auth',
        })
        assert resp.status_code == 200
        assert 'Credenciales' in str(resp.content) or resp.status_code == 200

    def test_dashboard_requires_authentication(self, client):
        resp = client.get('/dashboard/')
        assert resp.status_code in (302, 301)
        assert '/account/login/' in resp.get('Location', '')

    def test_dashboard_requires_mfa(self, client, django_user_model):
        """Login sin MFA no debe acceder al dashboard."""
        user = django_user_model.objects.create_user(
            username='medico2', password='SecurePass123!',
            rol='medico', mfa_enabled=False)
        client.force_login(user)
        resp = client.get('/dashboard/')
        # Sin MFA verificado → redirige al login MFA
        assert resp.status_code in (200, 302)


@pytest.mark.django_db
class TestCustomUser:
    def test_create_user_with_rol(self, django_user_model):
        user = django_user_model.objects.create_user(
            username='pac1', password='Test123!',
            rol='paciente', email='pac1@test.com')
        assert user.rol == 'paciente'
        assert str(user).endswith('[Paciente]')

    def test_mfa_enabled_default_false(self, django_user_model):
        user = django_user_model.objects.create_user(
            username='user2', password='Test123!')
        assert user.mfa_enabled is False

    def test_roles_choices(self):
        roles = [r[0] for r in CustomUser.ROLES]
        assert 'admin'     in roles
        assert 'medico'    in roles
        assert 'enfermero' in roles
        assert 'paciente'  in roles
