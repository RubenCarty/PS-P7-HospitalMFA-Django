"""Tests del audit log inmutable con SHA-256 chaining."""
import pytest
from audit_logs.models import AuditLog
from accounts.models import CustomUser


@pytest.fixture
def admin_user(db):
    return CustomUser.objects.create_user(
        username='admin_test', password='Admin123!', rol='admin')


@pytest.mark.django_db
class TestAuditLogCreation:
    def test_create_log_generates_hash(self, admin_user):
        log = AuditLog.objects.create(
            usuario=admin_user, accion='LOGIN',
            objeto='accounts:login', ip_address='127.0.0.1')
        assert len(log.hash_actual) == 64
        assert log.hash_actual != '0' * 64

    def test_first_log_has_genesis_hash(self, admin_user):
        AuditLog.objects.all().delete()
        log = AuditLog.objects.create(
            usuario=admin_user, accion='LOGIN',
            objeto='accounts:login', ip_address='127.0.0.1')
        assert log.hash_previo == '0' * 64

    def test_second_log_chains_to_first(self, admin_user):
        AuditLog.objects.all().delete()
        log1 = AuditLog.objects.create(
            usuario=admin_user, accion='LOGIN',
            objeto='accounts:login', ip_address='127.0.0.1')
        log2 = AuditLog.objects.create(
            usuario=admin_user, accion='VIEW',
            objeto='ExpedienteClinico:001', ip_address='127.0.0.1')
        assert log2.hash_previo == log1.hash_actual

    def test_cannot_delete_audit_log(self, admin_user):
        log = AuditLog.objects.create(
            usuario=admin_user, accion='LOGIN',
            objeto='test', ip_address='127.0.0.1')
        with pytest.raises(PermissionError):
            log.delete()


@pytest.mark.django_db
class TestChainIntegrity:
    def test_clean_chain_passes_integrity(self, admin_user):
        AuditLog.objects.all().delete()
        for accion in ('LOGIN', 'VIEW', 'LOGOUT'):
            AuditLog.objects.create(
                usuario=admin_user, accion=accion,
                objeto='test', ip_address='127.0.0.1')
        result = AuditLog.verify_chain_integrity()
        assert result['integrity_ok'] is True
        assert result['total'] == 3
        assert len(result['broken']) == 0
