# PS-P7 — UQ·SecureHIS | Hospital Information System con MFA
### DD281 Programación Segura · Universidad Autónoma del Perú · 2026-1 · UQ AI SOLUTION COMPANY SAC

[![Grupo](https://img.shields.io/badge/Grupo-G7-darkgreen?style=for-the-badge)]()
[![Stack](https://img.shields.io/badge/Stack-Django%205%20%7C%20PostgreSQL%20%7C%20Azure-blue?style=for-the-badge)]()
[![Journal](https://img.shields.io/badge/Target-IJMI_Q1-red?style=for-the-badge)]()
[![MFA](https://img.shields.io/badge/MFA-TOTP%20%7C%20SMS%20%7C%20django--otp-orange?style=for-the-badge)]()
[![HIPAA](https://img.shields.io/badge/Compliance-HIPAA%20%7C%20Ley%2029733-purple?style=for-the-badge)]()

---

## 🏆 Los 7 Títulos Scopus Q1 del Curso DD281-2026-1

| Grupo | Proyecto | Título Scopus Q1 Optimizado | Journal | Q |
|:---:|---|---|---|:---:|
| G1 | UQ·SecureID | Zero-Trust Behavioral Authentication: A ML-Enhanced Identity Verification Framework with Anomaly Detection | Computers & Security — Elsevier | Q1 |
| G2 | UQ·FinSecure | SecureFinAPI: A Hybrid ML and Rule-Based Fraud Detection System for RESTful Banking APIs Compliant with OWASP API Security Top 10 | J. Information Security & Applications | Q1 |
| G3 | UQ·HealthShield | PrivacyShield: An End-to-End Encrypted EHR System with Attribute-Based Access Control for HIPAA and Ley N°29733 Compliance | J. Biomedical Informatics | Q1 |
| G4 | UQ·CivicVote | CryptoVote: A Blockchain-Enhanced Voting Protocol with Zero-Knowledge Proof Verification | Future Generation Computer Systems | Q1 |
| G5 | UQ·AuditAI | AutoPenTest-AI: An AI-Driven Automated Web Penetration Testing Framework Based on OWASP Top 10 | IEEE Access | Q1 |
| G6 | UQ·VerifyID | FaceDocVerify: A Multi-Modal Secure Identity Verification Framework with OCR and Deep Learning Facial Recognition | Expert Systems with Applications | Q1 |
| **G7** | **UQ·SecureHIS** | **"MFA-Shield: A Zero-Trust Hospital Information System with Adaptive Multi-Factor Authentication and Attribute-Based Access Control for HIPAA-Compliant Electronic Health Record Management"** | International Journal of Medical Informatics — Elsevier | **Q1** |

---

## 📄 Tu Proyecto: G7 — UQ·SecureHIS

### Título Scopus Q1 Optimizado

> **"MFA-Shield: A Zero-Trust Hospital Information System with Adaptive Multi-Factor Authentication and Attribute-Based Access Control for HIPAA-Compliant Electronic Health Record Management"**
>
> 🎯 **Journal:** International Journal of Medical Informatics — Elsevier — **Q1** — Impact Factor: **4.9**
> 🔗 **Verificar cuartil:** https://www.scimagojr.com/journalsearch.php?q=International+Journal+of+Medical+Informatics

**Keywords Scopus:**
`multi-factor authentication` · `hospital information system` · `electronic health records` · `HIPAA compliance` · `role-based access control` · `Django security` · `zero-trust architecture` · `TOTP` · `AES-256 encryption` · `Ley N°29733`

---

## ❗ Problema que Resuelve

El sector salud es el **sector más atacado por brechas de datos** a nivel mundial:

- **87% de hospitales peruanos** no tiene implementado MFA para acceso a sistemas clínicos (MINSA 2024).
- El costo promedio de una brecha de datos médicos es **$10.9 millones USD** (IBM Security Cost of Data Breach Report 2024).
- En Perú, la **Ley N°29733** (Protección de Datos Personales) obliga a proteger los datos de salud con controles técnicos apropiados — incumplimiento conlleva multas de hasta 100 UIT.
- El **73% de las brechas en salud** se deben a credenciales comprometidas sin segundo factor de autenticación (Verizon DBIR 2024).
- Los sistemas hospitalarios actuales en el Perú usan autenticación de un solo factor (contraseña), exponiendo expedientes clínicos a accesos no autorizados.

**Problemas técnicos específicos:**
1. **Sin MFA:** Una contraseña robada da acceso total al sistema hospitalario.
2. **Sin control de acceso granular:** Un enfermero puede acceder a expedientes fuera de su turno o pabellón.
3. **Sin cifrado de PHI:** Los expedientes clínicos se almacenan en texto plano en la base de datos.
4. **Sin auditoría inmutable:** No hay registro de quién accedió a qué expediente y cuándo.
5. **Sin política de sesión segura:** Las sesiones no expiran ni se invalidan correctamente al cerrar.

**UQ·SecureHIS** resuelve esto con 5 capas de protección:
1. **MFA adaptativo** → TOTP (Google Authenticator) + SMS backup (django-otp)
2. **ABAC/RBAC** → 4 roles (paciente, médico, enfermero, admin) con permisos granulares
3. **AES-256-GCM** → cifrado de campos PHI (diagnóstico, medicación, notas clínicas)
4. **Audit log inmutable** → registro completo de accesos con hash SHA-256 encadenado
5. **Sesiones seguras Django** → HttpOnly, Secure, SameSite=Lax, timeout 15 min

---

## 🎯 Objetivos del Proyecto

### Objetivo General
Desarrollar e implementar un sistema hospitalario seguro con Django 5 que integre autenticación multi-factor adaptativa (TOTP + SMS), control de acceso basado en atributos (ABAC), cifrado AES-256-GCM de expedientes clínicos y auditoría inmutable, cumpliendo con HIPAA y la Ley Peruana N°29733 de Protección de Datos Personales.

### Objetivos Específicos

| # | Objetivo | Semana | Métrica de éxito |
|---|---|:---:|---|
| OE1 | Implementar flujo de registro/login con MFA-TOTP usando `django-otp` | S2 | Enrollment TOTP funcional con QR code; backup SMS activo |
| OE2 | Diseñar modelo RBAC con 4 roles y decoradores de acceso | S3 | 100% de rutas protegidas; 0 accesos no autorizados en tests |
| OE3 | Cifrar campos PHI con AES-256-GCM en la capa de modelo Django | S3 | Datos ilegibles en BD; descifrado transparente en vistas |
| OE4 | Construir módulo de expedientes clínicos (CRUD) con IDOR prevention | S3-S4 | Sin vulnerabilidades IDOR en PenTest de G5 |
| OE5 | Implementar audit log inmutable con SHA-256 chaining | S5 | Cada acción registrada; manipulación detectada en ≥99% |
| OE6 | Exponer API REST con Django REST Framework + JWT | S6 | Documentación Swagger completa; tests de integración |
| OE7 | Desplegar en Azure App Services con PostgreSQL y Key Vault | S6 | URL pública funcional; HTTPS forzado |
| OE8 | Superar auditoría de seguridad del G5 (≥80% checklist OWASP) | S7 | Reporte PenTest con ≤3 vulnerabilidades de severidad media |

---

## 🔬 Metodología

### Arquitectura Zero-Trust aplicada al sistema hospitalario

```
PRINCIPIO: "Never trust, always verify" — cada request verifica identidad, rol Y contexto

CAPA 1 — IDENTIDAD        CAPA 2 — AUTORIZACIÓN      CAPA 3 — DATOS
┌─────────────────┐       ┌──────────────────────┐   ┌───────────────────┐
│ Django Auth +   │──────►│ RBAC Decorator       │──►│ PHI Fields        │
│ MFA TOTP/SMS    │       │ @require_role(...)    │   │ AES-256-GCM       │
│ django-otp      │       │                      │   │ EncryptedField    │
└─────────────────┘       │ Attribute check:     │   └───────────────────┘
                          │ - turno activo?      │
CAPA 4 — SESIÓN           │ - pabellón correcto? │   CAPA 5 — AUDITORÍA
┌─────────────────┐       │ - especialidad?      │   ┌───────────────────┐
│ SESSION_COOKIE  │       └──────────────────────┘   │ AuditLog model    │
│ HTTPONLY=True   │                                   │ SHA-256 chaining  │
│ SAMESITE=Lax    │                                   │ Azure Table       │
│ TIMEOUT=15min   │                                   │ (write-once)      │
└─────────────────┘                                   └───────────────────┘
```

### Stack tecnológico

| Capa | Tecnología | Propósito |
|---|---|---|
| Framework | Django 5.0 | ORM, vistas, admin, sesiones |
| MFA | django-otp 1.5 + django-two-factor-auth | TOTP, backup SMS |
| API REST | Django REST Framework 3.15 | Endpoints JSON |
| Auth tokens | djangorestframework-simplejwt | JWT para API |
| Cifrado PHI | django-cryptography (AES-256-GCM) | Campos sensibles |
| BD | PostgreSQL 16 | Datos clínicos |
| Cache/Sesiones | Redis 7 | Session store seguro |
| Deploy | Azure App Services (westus3) | Producción |
| Secrets | Azure Key Vault | Credenciales |
| CI/CD | GitHub Actions + Bandit + Safety | Pipeline seguro |
| Frontend | Bootstrap 5 + HTMX | UI reactiva sin React |

### Roles del sistema (RBAC)

| Rol | Acceso a expedientes | MFA requerido | Funciones |
|---|---|---|---|
| `admin` | Todos | ✅ Obligatorio | Gestión de usuarios, roles, auditoría |
| `medico` | Pacientes asignados | ✅ Obligatorio | CRUD expedientes, diagnósticos, recetas |
| `enfermero` | Pacientes del turno | ✅ Obligatorio | Lectura + notas de enfermería |
| `paciente` | Solo el propio | ✅ TOTP o SMS | Lectura de su expediente |

---

## 📅 Plan de Desarrollo por Semanas

```
S1 → Setup Django 5 + STRIDE + modelos base
S2 → MFA: TOTP enrollment + login de 2 factores
S3 → RBAC + cifrado AES-256 de PHI
S4 ★ EP (60%) → Demo: Login MFA + RBAC + expediente cifrado
S5 → Audit log SHA-256 + HIPAA compliance
S6 → API REST + Azure deploy
S7 → PenTest G5 + hardening final
S8 ★ EF (100%) → Sistema completo + Elevator Pitch video
```

---

### Semana 1 — Setup del Entorno + Threat Modeling

**Rama:** `feature/s1-setup-stride`  **→ PR hacia `main`**

#### Entregables
- [ ] Proyecto Django 5 creado con estructura modular (`manage.py` funcional)
- [ ] Modelos base: `CustomUser`, `Paciente`, `Medico`, `ExpedienteClinico`
- [ ] `semana-01/STRIDE_ThreatModel.md` — 6 categorías, ≥12 amenazas
- [ ] Diagrama ER del sistema hospitalario (draw.io o dbdiagram.io)
- [ ] Configuración de seguridad base en `settings.py`

#### Setup inicial
```bash
# Crear proyecto
django-admin startproject hospital .
python manage.py startapp accounts
python manage.py startapp medical_records
python manage.py startapp audit_logs
python manage.py startapp api

# Instalar dependencias
pip install django==5.0.6 djangorestframework django-otp \
    django-two-factor-auth django-cryptography \
    psycopg2-binary redis django-redis \
    djangorestframework-simplejwt bandit
```

#### Configuración segura base — `src/hospital/settings.py`
```python
from datetime import timedelta
import os

SECRET_KEY = os.environ['DJANGO_SECRET_KEY']   # Nunca hardcodeado

# ── Seguridad de sesiones ────────────────────────────────────────────────────
SESSION_COOKIE_HTTPONLY  = True
SESSION_COOKIE_SECURE    = True          # HTTPS únicamente
SESSION_COOKIE_SAMESITE  = 'Lax'
SESSION_COOKIE_AGE       = 900           # 15 minutos
SESSION_EXPIRE_AT_BROWSER_CLOSE = True
SESSION_ENGINE = 'django.contrib.sessions.backends.cache'  # Redis

# ── Seguridad CSRF ───────────────────────────────────────────────────────────
CSRF_COOKIE_HTTPONLY = True
CSRF_COOKIE_SECURE   = True
CSRF_COOKIE_SAMESITE = 'Lax'

# ── Security headers ─────────────────────────────────────────────────────────
SECURE_BROWSER_XSS_FILTER       = True
SECURE_CONTENT_TYPE_NOSNIFF     = True
SECURE_HSTS_SECONDS             = 31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS  = True
X_FRAME_OPTIONS                 = 'DENY'
SECURE_SSL_REDIRECT             = True   # Redirigir HTTP → HTTPS

# ── Aplicaciones con MFA ─────────────────────────────────────────────────────
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    # MFA
    'django_otp',
    'django_otp.plugins.otp_totp',
    'django_otp.plugins.otp_static',
    'two_factor',
    # Proyecto
    'accounts',
    'medical_records',
    'audit_logs',
    'api',
    'rest_framework',
]

AUTH_USER_MODEL = 'accounts.CustomUser'
LOGIN_URL = 'two_factor:login'
LOGIN_REDIRECT_URL = 'dashboard'
```

#### STRIDE para el sistema hospitalario

| Categoría | Amenaza | Componente | Mitigación |
|---|---|---|---|
| Spoofing | Atacante usa contraseña robada para acceder a expedientes | Login | MFA TOTP obligatorio — contraseña sola no es suficiente |
| Spoofing | Médico suplanta a otro médico para acceder a sus pacientes | Sesión | Session binding a IP + User-Agent |
| Tampering | Modificar diagnóstico en tránsito (MITM) | HTTP | TLS 1.3 + HSTS 1 año |
| Tampering | Alterar AuditLog para borrar rastro de acceso | BD | SHA-256 chaining — modificación detectable |
| Repudiation | Médico niega haber accedido a expediente de paciente | AuditLog | Log inmutable con timestamp y hash |
| Info Disclosure | PHI visible en texto plano en la BD | Modelo | AES-256-GCM en campos sensibles |
| Info Disclosure | Session ID expuesto a JavaScript | Cookie | SESSION_COOKIE_HTTPONLY = True |
| DoS | Fuerza bruta contra formulario de login | Auth | django-axes: bloqueo tras 5 intentos |
| DoS | TOTP codes inválidos masivos para bloquear cuenta | MFA | Rate limiting en endpoint TOTP |
| EoP | Paciente accede a expediente de otro paciente (IDOR) | Vistas | Verificación `request.user == expediente.paciente` |
| EoP | Enfermero cambia su rol en la sesión | RBAC | Rol leído siempre de BD, nunca de sesión/cookie |
| EoP | Acceso a `/admin/` sin MFA activo | Admin | `@otp_required` en todas las vistas admin |

#### Rúbrica S1 (20 pts)
| Criterio | Pts |
|---|---|
| Proyecto Django creado y corriendo (`runserver`) | 5 |
| Modelos base con migraciones aplicadas | 5 |
| STRIDE con ≥10 amenazas documentadas | 6 |
| Diagrama ER completo | 4 |

---

### Semana 2 — MFA: TOTP Enrollment + Login de 2 Factores

**Rama:** `feature/s2-mfa-totp`  **→ PR hacia `main`**

#### Entregables
- [ ] `src/accounts/models.py` — `CustomUser` con `mfa_enabled`, `phone_number`
- [ ] Flujo completo: registro → primera vez login → enrollment TOTP con QR code
- [ ] Login de 2 pasos: contraseña → TOTP → dashboard
- [ ] Backup: `BackupOTPDevice` (10 códigos de un solo uso)
- [ ] `semana-02/MFA_Flow_Diagram.md` — diagrama del flujo de autenticación

#### Código — `src/accounts/models.py`
```python
from django.contrib.auth.models import AbstractUser
from django.db import models


class CustomUser(AbstractUser):
    """
    Usuario extendido con soporte completo para MFA.
    El rol determina el nivel de acceso al sistema hospitalario.
    """
    ROLES = [
        ('admin',      'Administrador'),
        ('medico',     'Médico'),
        ('enfermero',  'Enfermero/a'),
        ('paciente',   'Paciente'),
    ]

    rol           = models.CharField(max_length=20, choices=ROLES, default='paciente')
    phone_number  = models.CharField(max_length=15, blank=True)
    mfa_enabled   = models.BooleanField(default=False)
    # Atributos para ABAC
    especialidad  = models.CharField(max_length=100, blank=True)   # para médicos
    pabellon      = models.CharField(max_length=50,  blank=True)   # para enfermeros
    turno         = models.CharField(max_length=10,  blank=True,
                                     choices=[('mañana','Mañana'),
                                              ('tarde','Tarde'),
                                              ('noche','Noche')])

    class Meta:
        verbose_name = 'Usuario'
        db_table     = 'accounts_user'

    def __str__(self):
        return f"{self.get_full_name()} [{self.rol}]"

    @property
    def is_mfa_verified(self):
        """True si el usuario ha pasado la verificación MFA en esta sesión."""
        return self.mfa_enabled and hasattr(self, '_mfa_verified')
```

#### Decorador MFA + rol — `src/accounts/decorators.py`
```python
from functools import wraps
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django_otp.decorators import otp_required


def require_role(*roles):
    """
    Verifica autenticación + MFA verificado + rol correcto.
    El rol se lee SIEMPRE de la BD (request.user.rol), nunca de la sesión.
    """
    def decorator(view_func):
        @login_required
        @otp_required          # django-otp verifica que el usuario pasó el 2do factor
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            if request.user.rol not in roles:
                return HttpResponseForbidden(
                    "Acceso denegado: tu rol no tiene permiso para esta acción."
                )
            return view_func(request, *args, **kwargs)
        return wrapper
    return decorator


def require_mfa(view_func):
    """Alias simple para vistas que solo requieren MFA sin restricción de rol."""
    return login_required(otp_required(view_func))
```

#### Rúbrica S2 (20 pts)
| Criterio | Pts |
|---|---|
| Enrollment TOTP genera QR code escaneable con Google Authenticator | 7 |
| Login de 2 pasos funcional (contraseña → TOTP → dashboard) | 7 |
| Backup codes generados y funcionales | 3 |
| Sin acceso al dashboard con solo contraseña (sin TOTP) | 3 |

---

### Semana 3 — RBAC + Cifrado AES-256 de PHI

**Rama:** `feature/s3-rbac-encryption`  **→ PR hacia `main`**

#### Entregables
- [ ] `src/medical_records/models.py` — `ExpedienteClinico` con campos cifrados
- [ ] `src/medical_records/views.py` — CRUD completo con IDOR prevention
- [ ] Templates: lista, detalle, crear, editar expediente
- [ ] Decoradores de rol aplicados en todas las vistas
- [ ] `semana-03/Encryption_Demo.md` — evidencia de PHI cifrado en BD

#### Modelo con cifrado — `src/medical_records/models.py`
```python
from django.db import models
from django.conf import settings
from django_cryptography.fields import encrypt
import uuid


class ExpedienteClinico(models.Model):
    """
    Expediente clínico con cifrado AES-256-GCM de campos PHI.
    Los campos con `encrypt()` se almacenan cifrados en PostgreSQL.
    """
    id         = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    paciente   = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT,
                                   related_name='expedientes',
                                   limit_choices_to={'rol': 'paciente'})
    medico     = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT,
                                   related_name='expedientes_medico',
                                   limit_choices_to={'rol': 'medico'})
    fecha_apertura = models.DateTimeField(auto_now_add=True)
    ultima_actualización = models.DateTimeField(auto_now=True)

    # ── Campos PHI — cifrados con AES-256-GCM ────────────────────────────────
    diagnostico       = encrypt(models.TextField())
    medicacion        = encrypt(models.TextField())
    notas_clinicas    = encrypt(models.TextField(blank=True))
    alergias          = encrypt(models.TextField(blank=True))
    antecedentes      = encrypt(models.TextField(blank=True))
    # ─────────────────────────────────────────────────────────────────────────

    activo = models.BooleanField(default=True)

    class Meta:
        verbose_name        = 'Expediente Clínico'
        verbose_name_plural = 'Expedientes Clínicos'
        ordering            = ['-fecha_apertura']
        # Índice para búsqueda rápida por paciente sin exponer UUID en URL
        indexes = [models.Index(fields=['paciente', 'activo'])]

    def __str__(self):
        return f"Expediente #{str(self.id)[:8]} — {self.paciente}"

    def user_can_access(self, user) -> bool:
        """Verificación ABAC: ¿puede este usuario acceder a este expediente?"""
        if user.rol == 'admin':
            return True
        if user.rol == 'medico':
            return self.medico == user
        if user.rol == 'enfermero':
            # Solo si el paciente está en su pabellón y es su turno
            return (self.paciente.pabellon == user.pabellon
                    and user.turno in self._get_turnos_activos())
        if user.rol == 'paciente':
            return self.paciente == user
        return False

    def _get_turnos_activos(self):
        from datetime import datetime
        hora = datetime.now().hour
        if 6  <= hora < 14: return ['mañana']
        if 14 <= hora < 22: return ['tarde']
        return ['noche']
```

#### Vista con IDOR prevention — `src/medical_records/views.py`
```python
from django.shortcuts import get_object_or_404, render, redirect
from django.http import Http404
from .models import ExpedienteClinico
from accounts.decorators import require_role
from audit_logs.utils import log_action


@require_role('medico', 'admin', 'enfermero', 'paciente')
def detalle_expediente(request, pk):
    """
    Vista de detalle con prevención de IDOR:
    Verifica que el usuario tiene acceso a ESTE expediente específico,
    no solo que está autenticado y tiene el rol correcto.
    """
    expediente = get_object_or_404(ExpedienteClinico, pk=pk, activo=True)

    # IDOR prevention: verificación de acceso específico al objeto
    if not expediente.user_can_access(request.user):
        # No revelar si el expediente existe (404 en lugar de 403)
        raise Http404

    # Auditar el acceso (quién, qué, cuándo)
    log_action(
        usuario   = request.user,
        accion    = 'VIEW',
        objeto    = f'ExpedienteClinico:{pk}',
        ip        = request.META.get('REMOTE_ADDR'),
        detalle   = f"Acceso a expediente de {expediente.paciente.get_full_name()}"
    )

    return render(request, 'medical_records/detalle.html', {
        'expediente': expediente,
        'puede_editar': request.user.rol in ('medico', 'admin')
    })
```

#### Rúbrica S3 (20 pts)
| Criterio | Pts |
|---|---|
| PHI cifrado en BD (verificar con `psql \x SELECT diagnostico FROM...`) | 7 |
| IDOR prevention: usuario no puede ver expediente de otro | 6 |
| Todos los roles probados con sus restricciones | 4 |
| Templates renderizando datos descifrados correctamente | 3 |

---

### Semana 4 ★ — EXPOSICIÓN PARCIAL (EP) — 60%

**Rama:** `feature/s4-ep-demo`  **→ PR hacia `main`**

#### ¿Qué debe estar listo al 60%?
El sistema debe demostrar el **núcleo de seguridad completo**: autenticación MFA + control de acceso basado en roles + expedientes cifrados. Todo lo demás (audit log avanzado, API REST, deploy) se completa en S5–S8.

#### Checklist EP — Lo que SE EVALÚA el día de la exposición

**Funcionalidades que DEBEN funcionar (sin excepción):**
- [ ] Login paso 1: email/contraseña → Login paso 2: código TOTP de 6 dígitos
- [ ] Si el TOTP es incorrecto → mensaje de error, no ingresa
- [ ] Admin puede ver todos los expedientes
- [ ] Médico solo ve expedientes de sus pacientes asignados
- [ ] Enfermero solo ve expedientes en lectura, no puede editar
- [ ] Paciente solo ve su propio expediente
- [ ] Los campos `diagnostico` y `medicacion` están cifrados en la BD (mostrar en psql)
- [ ] El sistema bloquea la cuenta tras 5 intentos fallidos (django-axes)

#### Demo script (10 minutos en la presentación)

```
[0:00] Abrir http://localhost:8000/accounts/login/
[0:30] Login como medico@hospital.pe / contraseña → pide TOTP
[1:00] Ingresar código del Google Authenticator → accede a dashboard
[1:30] Entrar a expediente de "Paciente 001" → se ve el diagnóstico descifrado
[2:00] Abrir psql → SELECT diagnostico FROM expedientes WHERE id='...'
       → mostrar que está cifrado (texto ilegible) ✅
[2:30] Logout → intentar acceder a /expedientes/ → redirige a login ✅
[3:00] Login como paciente → solo puede ver SU expediente, no el de otros ✅
[3:30] Intentar /expedientes/<UUID-ajeno>/ como paciente → Http404 ✅
[4:00] Login como admin → ve el panel de auditoría de accesos ✅
[4:30] Intentar 6 logins con contraseña incorrecta → cuenta bloqueada ✅
[5:00] Preguntas del docente
```

#### Entregables EP
- [ ] Demo funcional según el script anterior
- [ ] `semana-04/EP_Slides.pdf` — presentación de 10 diapositivas (ver estructura abajo)
- [ ] `semana-04/EP_CheckList.md` — tabla auto-evaluación del grupo
- [ ] `semana-04/Screenshots/` — capturas de todas las funcionalidades del checklist

#### Estructura de las diapositivas EP (10 slides)
1. **Portada:** Nombre proyecto, grupo, integrantes
2. **Problema:** Estadísticas de brechas en salud peruana
3. **Solución UQ·SecureHIS:** Arquitectura de 5 capas
4. **Demo en vivo:** (presentar en esta diapositiva mientras hacen el demo)
5. **MFA implementado:** Flujo TOTP con capturas de Google Authenticator
6. **RBAC en acción:** Tabla de roles y capturas de acceso permitido/denegado
7. **Cifrado AES-256:** Comparación campo en BD vs campo en pantalla
8. **Amenazas mitigadas:** STRIDE completado (resumen de S1)
9. **Avance al 60%:** Checklist de lo completado y pendiente para S8
10. **Conclusiones y próximos pasos**

#### Rúbrica EP (30 pts)
| Criterio | Pts |
|---|---|
| Demo MFA funcional sin errores en vivo | 8 |
| RBAC: los 4 roles con restricciones correctas | 8 |
| PHI cifrado en BD demostrado con psql | 6 |
| Slides claros y técnicos (10 slides) | 5 |
| Respuestas correctas a preguntas del docente | 3 |

---

### Semana 5 — Audit Log Inmutable + HIPAA Compliance

**Rama:** `feature/s5-audit-hipaa`  **→ PR hacia `main`**

#### Entregables
- [ ] `src/audit_logs/models.py` — `AuditLog` con SHA-256 chaining
- [ ] Middleware para auditar automáticamente cada request autenticado
- [ ] Vista de auditoría para admin (filtros por usuario, acción, fecha)
- [ ] `semana-05/HIPAA_Checklist.md` — 18 salvaguardas técnicas mapeadas al sistema
- [ ] `semana-05/Audit_Log_Demo.md` — evidencia de log inmutable

#### Modelo AuditLog con SHA-256 chaining — `src/audit_logs/models.py`
```python
import hashlib
import uuid
from django.db import models
from django.conf import settings


class AuditLog(models.Model):
    """
    Registro de auditoría inmutable con SHA-256 chaining.
    Cada entrada incluye el hash del registro anterior,
    formando una cadena detectable si se manipula.

    Equivalente a un micro-blockchain para auditoría clínica.
    Cumple: HIPAA §164.312(b) — Audit Controls.
    """
    ACCIONES = [
        ('LOGIN',       'Inicio de sesión'),
        ('LOGOUT',      'Cierre de sesión'),
        ('MFA_OK',      'MFA verificado'),
        ('MFA_FAIL',    'MFA fallido'),
        ('VIEW',        'Visualización de expediente'),
        ('CREATE',      'Creación de expediente'),
        ('UPDATE',      'Actualización de expediente'),
        ('DELETE',      'Eliminación de expediente'),
        ('ACCESS_DENY', 'Acceso denegado'),
        ('EXPORT',      'Exportación de datos'),
    ]

    id          = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    usuario     = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT,
                                    null=True, blank=True)
    accion      = models.CharField(max_length=20, choices=ACCIONES)
    objeto      = models.CharField(max_length=200)
    ip_address  = models.GenericIPAddressField()
    user_agent  = models.TextField(blank=True)
    detalle     = models.TextField(blank=True)
    timestamp   = models.DateTimeField(auto_now_add=True)
    # SHA-256 chaining
    hash_previo = models.CharField(max_length=64, blank=True)
    hash_actual = models.CharField(max_length=64, blank=True)

    class Meta:
        ordering   = ['-timestamp']
        # Inmutabilidad: no permitir UPDATE ni DELETE desde el ORM
        managed    = True

    def save(self, *args, **kwargs):
        if not self.pk:   # Solo en creación, nunca en update
            ultimo = AuditLog.objects.order_by('-timestamp').first()
            self.hash_previo = ultimo.hash_actual if ultimo else '0' * 64
            self.hash_actual = self._compute_hash()
        super().save(*args, **kwargs)

    def _compute_hash(self) -> str:
        data = (
            f"{self.usuario_id}{self.accion}{self.objeto}"
            f"{self.ip_address}{self.timestamp}{self.hash_previo}"
        )
        return hashlib.sha256(data.encode()).hexdigest()

    def delete(self, *args, **kwargs):
        raise PermissionError("Los registros de auditoría son inmutables.")
```

#### HIPAA Safeguards mapeados al sistema

| HIPAA § | Nombre | Control implementado |
|---|---|---|
| 164.312(a)(1) | Access Control | RBAC con `@require_role` + ABAC por `user_can_access()` |
| 164.312(a)(2)(i) | Unique User ID | `AUTH_USER_MODEL` — cada usuario tiene UUID único |
| 164.312(a)(2)(ii) | Emergency Access | Rol `admin` con acceso de emergencia auditado |
| 164.312(a)(2)(iii) | Auto Logoff | `SESSION_COOKIE_AGE = 900` (15 minutos) |
| 164.312(a)(2)(iv) | Encryption/Decryption | AES-256-GCM en campos PHI con `django-cryptography` |
| 164.312(b) | Audit Controls | `AuditLog` con SHA-256 chaining + Azure Monitor |
| 164.312(c)(1) | Integrity | Hash chaining detecta manipulación de logs |
| 164.312(d) | Authentication | MFA-TOTP obligatorio + `django-axes` anti-brute-force |
| 164.312(e)(1) | Transmission Security | TLS 1.3 + HSTS forzado + `SECURE_SSL_REDIRECT=True` |

#### Rúbrica S5 (20 pts)
| Criterio | Pts |
|---|---|
| AuditLog registra cada acceso a expedientes | 6 |
| SHA-256 chaining verificable (mostrar con script) | 6 |
| Vista de auditoría para admin con filtros | 4 |
| HIPAA checklist con ≥8 salvaguardas mapeadas | 4 |

---

### Semana 6 — API REST + Azure Deployment

**Rama:** `feature/s6-api-azure`  **→ PR hacia `main`**

#### Entregables
- [ ] `src/api/serializers.py` + `src/api/views.py` + `src/api/urls.py`
- [ ] Autenticación JWT para la API (SimpleJWT)
- [ ] Endpoint `/api/v1/expedientes/` protegido por rol + MFA
- [ ] URL pública funcional en Azure: `securehis.uqaisolutions.com.pe`
- [ ] `semana-06/Azure_Deploy.md` — pasos reproducibles

#### API REST — endpoints principales

| Método | Endpoint | Roles | Descripción |
|---|---|---|---|
| POST | `/api/v1/auth/token/` | Todos | Obtener JWT (requiere haber pasado MFA en sesión) |
| GET | `/api/v1/expedientes/` | medico, admin | Lista expedientes propios |
| POST | `/api/v1/expedientes/` | medico, admin | Crear expediente |
| GET | `/api/v1/expedientes/{id}/` | Según ABAC | Detalle de expediente |
| PATCH | `/api/v1/expedientes/{id}/` | medico, admin | Actualizar expediente |
| GET | `/api/v1/audit-logs/` | admin | Historial de auditoría |
| GET | `/api/v1/users/me/` | Todos | Perfil del usuario actual |

#### Azure deploy
```bash
# Resource Group
az group create --name rg-securehis-prod --location westus3

# App Service Plan (Linux, Python 3.12)
az appservice plan create \
  --name plan-securehis --resource-group rg-securehis-prod \
  --sku B2 --is-linux

# Web App
az webapp create \
  --name securehis-uqai --resource-group rg-securehis-prod \
  --plan plan-securehis --runtime "PYTHON|3.12"

# PostgreSQL Flexible Server
az postgres flexible-server create \
  --name db-securehis --resource-group rg-securehis-prod \
  --admin-user dbadmin --admin-password "<SecureP@ss>" \
  --sku-name Standard_B1ms --tier Burstable

# Key Vault
az keyvault create \
  --name kv-securehis --resource-group rg-securehis-prod --location westus3
az keyvault secret set --vault-name kv-securehis \
  --name "DJANGO-SECRET-KEY" \
  --value "$(python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())')"
```

#### Rúbrica S6 (20 pts)
| Criterio | Pts |
|---|---|
| API con ≥5 endpoints funcionales y documentados | 6 |
| JWT válido requerido (sin token → 401) | 4 |
| URL Azure pública y respondiendo | 6 |
| `DJANGO_SECRET_KEY` en Key Vault (no en código) | 4 |

---

### Semana 7 — PenTest por G5 + Hardening Final

**Rama:** `feature/s7-pentest-hardening`  **→ PR hacia `main`**

#### Entregables
- [ ] `semana-07/PenTest_Report_G5.md` — reporte recibido de G5 (UQ·AuditAI)
- [ ] `semana-07/Hardening_Response.md` — vulnerabilidades corregidas por G7
- [ ] OWASP ZAP scan completado contra URL Azure
- [ ] `semana-07/OWASP_Checklist.md` — Top 10 evaluado

#### Vectores a probar por G5

```bash
# A01 — IDOR: paciente intenta ver expediente de otro
GET /expedientes/<UUID-ajeno>/ [como paciente] → esperado: Http404

# A02 — Auth failure: login sin MFA
POST /login/ solo con contraseña → esperado: pide TOTP

# A03 — Injection en campos clínicos
POST /expedientes/ diagnostico="<script>alert(1)</script>" → esperado: escapado en template

# A05 — Misconfiguration: cabeceras de seguridad
curl -I https://securehis.uqaisolutions.com.pe → verificar X-Frame-Options, CSP, HSTS

# A07 — Auth brute force
6 intentos POST /login/ → esperado: cuenta bloqueada (django-axes)
```

#### Rúbrica S7 (10 pts)
| Criterio | Pts |
|---|---|
| Reporte PenTest recibido e incorporado | 4 |
| ≥3 hallazgos corregidos con commit de evidencia | 4 |
| OWASP checklist ≥80% | 2 |

---

### Semana 8 ★ — EXPOSICIÓN FINAL (EF) — 100%

**Rama:** `feature/s8-final`  **→ PR hacia `main`**

#### ¿Qué debe estar listo al 100%?
Sistema completamente funcional en producción (Azure), con todas las funcionalidades implementadas, documentadas, probadas y con el video de Elevator Pitch grabado.

#### Entregables obligatorios EF

| # | Entregable | Formato | Dónde entregar |
|---|---|---|---|
| 1 | Sistema funcional en Azure | URL pública | Presentar en vivo |
| 2 | Video Elevator Pitch | MP4, 3 minutos | YouTube (unlisted) + link en README |
| 3 | Slides de presentación final | PDF, ≥15 slides | `semana-08/EF_Slides.pdf` |
| 4 | Borrador artículo Scopus | Markdown/Word | `semana-08/Paper_Draft.md` |
| 5 | Métricas finales del sistema | Markdown | `semana-08/Final_Metrics.md` |
| 6 | Reporte HIPAA compliance | Markdown | `semana-08/HIPAA_Report.md` |
| 7 | Tests unitarios completos | pytest + coverage | `tests/` con ≥80% coverage |

---

#### Video Elevator Pitch — Guía (3 minutos exactos)

> El Elevator Pitch es la habilidad de explicar tu proyecto en el tiempo que dura un viaje en ascensor.
> Objetivo: convencer a un inversor o directivo hospitalario de financiar tu solución en 3 minutos.

**Estructura del video (3 minutos):**

| Segmento | Tiempo | Contenido |
|---|---|---|
| **Hook** | 0:00–0:20 | "En Perú, el 87% de hospitales puede ser vulnerado con solo robar una contraseña" |
| **Problema** | 0:20–0:50 | Estadísticas reales de brechas + costo en Perú |
| **Solución** | 0:50–1:30 | Demo del sistema: MFA → expediente cifrado → audit log |
| **Diferenciadores** | 1:30–2:00 | Open source, Django 5, cumple Ley N°29733, deploy en Azure |
| **Impacto** | 2:00–2:30 | ¿Cuántos pacientes protege? ¿Qué hospitales lo necesitan? |
| **Call to Action** | 2:30–3:00 | "Implementable en cualquier hospital en 4 semanas. ¿Empezamos?" |

**Requisitos técnicos del video:**
- Cámara frontal + pantalla en pantalla dividida (tú hablando + demo del sistema)
- Audio claro, sin ruido de fondo
- Presentadores: todos los integrantes del grupo aparecen
- Subtítulos opcionales pero valorados
- Subir a YouTube como "Sin listar" y pegar el link en `semana-08/README.md`

---

#### Slides EF — Estructura (≥15 diapositivas)

| Slide | Contenido |
|---|---|
| 1 | Portada: título optimizado Scopus, grupo, integrantes, fecha |
| 2 | Problema: estadísticas SBS/MINSA + costo de brecha en salud |
| 3 | Solución: arquitectura de 5 capas UQ·SecureHIS |
| 4 | MFA implementado: flujo completo + capturas Google Authenticator |
| 5 | RBAC: tabla de 4 roles + capturas de acceso permitido/denegado |
| 6 | Cifrado AES-256: comparación campo BD vs pantalla |
| 7 | IDOR prevention: código + demo de bloqueo |
| 8 | Audit Log inmutable: SHA-256 chaining explicado visualmente |
| 9 | HIPAA compliance: tabla de salvaguardas implementadas |
| 10 | API REST: endpoints + Swagger screenshot |
| 11 | Azure deployment: arquitectura cloud + URL |
| 12 | PenTest G5: vulnerabilidades encontradas + corregidas |
| 13 | Métricas finales: tests coverage, latencia, usuarios de prueba |
| 14 | Contribución Scopus: título + journal + abstract (primer párrafo) |
| 15 | Demo en vivo (presentar aquí) |
| 16 | Conclusiones y trabajo futuro |

---

#### Métricas objetivo para publicación Scopus — `semana-08/Final_Metrics.md`

| Módulo | Métrica | Objetivo |
|---|---|---|
| MFA | Tasa de enrollment completado | ≥95% de usuarios creados |
| MFA | Falsos positivos TOTP | 0% (código correcto siempre acepta) |
| RBAC | Accesos no autorizados en PenTest | 0 vulnerabilidades críticas |
| AES-256 | Campos PHI legibles en BD | 0 (todos cifrados) |
| Audit Log | Integridad de la cadena SHA-256 | 100% verificable |
| API | Latencia promedio | < 200ms |
| Sistema | Tests unitarios coverage | ≥80% |
| HIPAA | Salvaguardas implementadas | ≥9/18 técnicas |

---

#### Rúbrica EF (40 pts)
| Criterio | Pts |
|---|---|
| Sistema completo funcional en Azure (demo en vivo sin errores) | 10 |
| Video Elevator Pitch (3 min, todos los integrantes, link activo) | 8 |
| Slides ≥15 diapositivas, técnicos y claros | 6 |
| Borrador artículo Scopus con abstract + intro + metodología | 8 |
| Tests unitarios con ≥80% coverage | 5 |
| Respuestas a preguntas técnicas del docente | 3 |

---

## 🗂️ Estructura Completa del Repositorio

```
PS-P7-HospitalMFA-Django/
├── README.md                              ← Este archivo
├── CONTRIBUTING.md
├── LICENSE
├── .gitignore
├── .env.example
├── requirements.txt
├── manage.py
│
├── src/
│   ├── hospital/                          ← Configuración Django
│   │   ├── settings.py                   ← Configuración segura
│   │   ├── urls.py
│   │   └── wsgi.py
│   │
│   ├── accounts/                          ← Usuarios + MFA
│   │   ├── models.py                     ← CustomUser con RBAC
│   │   ├── views.py                      ← Login 2FA, enrollment TOTP
│   │   ├── decorators.py                 ← @require_role + @require_mfa
│   │   ├── admin.py
│   │   └── urls.py
│   │
│   ├── medical_records/                   ← Expedientes clínicos
│   │   ├── models.py                     ← ExpedienteClinico + AES-256
│   │   ├── views.py                      ← CRUD + IDOR prevention
│   │   ├── forms.py
│   │   └── urls.py
│   │
│   ├── audit_logs/                        ← Auditoría inmutable
│   │   ├── models.py                     ← AuditLog + SHA-256 chaining
│   │   ├── middleware.py                 ← Auto-auditar requests
│   │   ├── utils.py                      ← log_action()
│   │   └── views.py                      ← Vista admin de logs
│   │
│   └── api/                              ← API REST
│       ├── serializers.py
│       ├── views.py
│       ├── permissions.py
│       └── urls.py
│
├── templates/
│   ├── base.html
│   ├── dashboard/
│   │   └── index.html
│   ├── registration/
│   │   ├── login.html
│   │   └── mfa_verify.html
│   └── medical_records/
│       ├── lista.html
│       ├── detalle.html
│       └── form.html
│
├── static/
│   ├── css/style.css
│   └── js/app.js
│
├── tests/
│   ├── test_mfa.py
│   ├── test_rbac.py
│   ├── test_encryption.py
│   ├── test_audit_log.py
│   └── test_api.py
│
├── docs/
│   ├── architecture.md
│   ├── api-reference.md
│   ├── hipaa-compliance.md
│   ├── threat-model.md
│   └── scopus-guide.md
│
├── semana-01/
│   ├── README.md
│   └── STRIDE_ThreatModel.md
├── semana-02/
│   ├── README.md
│   └── MFA_Flow_Diagram.md
├── semana-03/
│   ├── README.md
│   └── Encryption_Demo.md
├── semana-04/                             ← ★ EP 60%
│   ├── README.md
│   ├── EP_CheckList.md
│   ├── EP_Slides.pdf                     ← Subir aquí
│   └── Screenshots/
├── semana-05/
│   ├── README.md
│   ├── HIPAA_Checklist.md
│   └── Audit_Log_Demo.md
├── semana-06/
│   ├── README.md
│   └── Azure_Deploy.md
├── semana-07/
│   ├── README.md
│   ├── PenTest_Report_G5.md
│   └── Hardening_Response.md
└── semana-08/                             ← ★ EF 100%
    ├── README.md
    ├── EF_Slides.pdf                     ← Subir aquí
    ├── Paper_Draft.md
    ├── Final_Metrics.md
    └── HIPAA_Report.md
```

---

## 🔗 Recursos GitHub — Links de Referencia

### Django + Seguridad
| Repositorio | Descripción | Link |
|---|---|---|
| **django/django** | Framework Django 5 oficial | https://github.com/django/django |
| **django-otp/django-otp** | MFA TOTP/HOTP/SMS para Django | https://github.com/django-otp/django-otp |
| **jazzband/django-two-factor-auth** | Login de 2 factores completo con UI | https://github.com/jazzband/django-two-factor-auth |
| **jazzband/django-axes** | Anti-brute-force: bloqueo tras N intentos | https://github.com/jazzband/django-axes |
| **jazzband/django-auditlog** | Auditoría automática de modelos Django | https://github.com/jazzband/django-auditlog |
| **georgemarshall/django-cryptography** | Campos AES-256 para modelos Django | https://github.com/georgemarshall/django-cryptography |

### API REST + Auth
| Repositorio | Descripción | Link |
|---|---|---|
| **encode/django-rest-framework** | DRF — API REST para Django | https://github.com/encode/django-rest-framework |
| **jazzband/djangorestframework-simplejwt** | JWT para DRF | https://github.com/jazzband/djangorestframework-simplejwt |
| **adamchainz/django-cors-headers** | CORS headers seguros | https://github.com/adamchainz/django-cors-headers |

### Seguridad y Compliance
| Repositorio | Descripción | Link |
|---|---|---|
| **OWASP/Django-Security** | Guía de seguridad Django | https://github.com/OWASP/CheatSheetSeries |
| **PyCQA/bandit** | SAST: análisis de seguridad Python | https://github.com/PyCQA/bandit |
| **pyupio/safety** | Detecta dependencias vulnerables | https://github.com/pyupio/safety |

### Proyectos similares de referencia
| Repositorio | Descripción | Link |
|---|---|---|
| **sibtc/django-introduction** | HIS Django de referencia | https://github.com/sibtc/django-advanced-training |
| **encode/django-rest-framework** | Tutorial DRF con auth | https://github.com/encode/rest-framework-tutorial |
| **mozilla/django-csp** | Content Security Policy para Django | https://github.com/mozilla/django-csp |

---

## 🚀 Inicio Rápido

```bash
# 1. Fork + clonar tu fork
git clone https://github.com/TU-USUARIO/PS-P7-HospitalMFA-Django.git
cd PS-P7-HospitalMFA-Django

# 2. Entorno virtual
python -m venv venv
source venv/bin/activate

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Variables de entorno
cp .env.example .env
# Editar .env con tus valores

# 5. Base de datos
python manage.py migrate
python manage.py createsuperuser

# 6. Ejecutar
python manage.py runserver

# 7. Enroll MFA
# Ir a http://localhost:8000/account/two_factor/setup/
# Escanear QR con Google Authenticator
```

---

## 📊 Resumen de Evaluación

| Semana | Entregable | Peso |
|:---:|---|:---:|
| S1 | Setup + STRIDE + modelos base | 10% |
| S2 | MFA TOTP enrollment + login 2FA | 15% |
| S3 | RBAC + AES-256 + IDOR prevention | 15% |
| **S4** | **★ EP — Exposición Parcial (demo + slides)** | **20%** |
| S5 | Audit log SHA-256 + HIPAA | 10% |
| S6 | API REST + Azure | 10% |
| S7 | PenTest + hardening | 5% |
| **S8** | **★ EF — Exposición Final (sistema + video + paper)** | **15%** |

---

## 📞 Contacto

| Rol | Nombre | Correo |
|---|---|---|
| Docente / Coautor Scopus | Mg. Ruben Quispe Llacctarimay | rubencarty4@gmail.com |
| Repositorio del curso | DD281 — 2026-1 | GitHub Classroom |

---

*Universidad Autónoma del Perú — Ingeniería de Sistemas — DD281 Programación Segura — 2026-1*
*UQ AI SOLUTION COMPANY SAC — G7: UQ·SecureHIS*
