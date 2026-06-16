# Checklist Exposición Parcial (EP) — Semana 4
## G7 UQ·SecureHIS — Auto-evaluación antes de la presentación

**Grupo:** G7 — UQ·SecureHIS  
**Integrantes:** _______________________________________________  
**Fecha EP:** _______________

---

## ✅ Funcionalidades que DEBEN funcionar el día de la EP

| # | Funcionalidad | Estado | Evidencia (captura/link) |
|---|---|:---:|---|
| 1 | Login paso 1: email + contraseña funciona | ⬜ | |
| 2 | Login paso 2: pide código TOTP de 6 dígitos | ⬜ | |
| 3 | TOTP incorrecto → error, no ingresa | ⬜ | |
| 4 | Admin puede ver TODOS los expedientes | ⬜ | |
| 5 | Médico solo ve SUS expedientes | ⬜ | |
| 6 | Enfermero solo puede leer, no editar | ⬜ | |
| 7 | Paciente solo ve SU expediente | ⬜ | |
| 8 | Paciente intenta URL de otro paciente → Http404 | ⬜ | |
| 9 | Campo `diagnostico` cifrado en BD (mostrar psql) | ⬜ | |
| 10 | Campo `medicacion` cifrado en BD | ⬜ | |
| 11 | 5 intentos fallidos → cuenta bloqueada | ⬜ | |
| 12 | Logout invalida la sesión completamente | ⬜ | |

---

## 📊 Progreso al 60% — ¿Qué queda pendiente para S8?

| Módulo | Estado S4 | Pendiente para S8 |
|---|---|---|
| MFA TOTP | ✅ Completo | SMS backup (S5) |
| RBAC 4 roles | ✅ Completo | — |
| Cifrado AES-256 | ✅ Completo | — |
| IDOR prevention | ✅ Completo | — |
| Audit log SHA-256 | ⬜ Pendiente | S5 |
| HIPAA compliance | ⬜ Pendiente | S5 |
| API REST | ⬜ Pendiente | S6 |
| Azure deploy | ⬜ Pendiente | S6 |
| PenTest G5 | ⬜ Pendiente | S7 |
| Elevator Pitch video | ⬜ Pendiente | S8 |
| Borrador Scopus | ⬜ Pendiente | S8 |

---

## 🎯 Link al video Elevator Pitch (S8)
> Completar en Semana 8:  
> **YouTube URL:** _______________________________________________

## 📎 Capturas de pantalla requeridas
Guardar en `semana-04/Screenshots/`:
- `01_login_paso1.png` — Formulario de login con email/contraseña
- `02_login_paso2_totp.png` — Solicitud de código TOTP
- `03_google_authenticator.png` — App con código generado
- `04_dashboard_admin.png` — Dashboard del administrador
- `05_dashboard_medico.png` — Dashboard del médico
- `06_expediente_detalle.png` — Vista de expediente descifrado
- `07_psql_cifrado.png` — Campo `diagnostico` cifrado en psql
- `08_idor_404.png` — 404 al intentar acceder a expediente ajeno
- `09_brute_force_bloqueado.png` — Cuenta bloqueada tras 5 intentos
