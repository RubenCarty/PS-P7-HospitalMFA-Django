# Guía de Contribución — PS-P7 UQ·SecureHIS

## Flujo de trabajo Git

```bash
# 1. Fork → clonar tu fork
git clone https://github.com/TU-USUARIO/PS-P7-HospitalMFA-Django.git
cd PS-P7-HospitalMFA-Django

# 2. Crear rama para la semana
git checkout -b feature/s2-mfa-totp

# 3. Desarrollar → commit frecuente
git commit -m "feat(accounts): agregar enrollment TOTP con QR code"

# 4. Push + PR
git push origin feature/s2-mfa-totp
# Abrir Pull Request → solicitar revisión del docente
```

## Convención de commits

- `feat(módulo):` nueva funcionalidad
- `fix(módulo):` corrección de bug
- `security(módulo):` mejora de seguridad
- `test(módulo):` agregar tests
- `docs:` documentación

## Reglas de seguridad críticas

- **NUNCA** subir datos reales de pacientes al repositorio
- **NUNCA** subir el archivo `.env` (tiene el `SECRET_KEY` y credenciales)
- **NUNCA** hardcodear contraseñas o tokens en el código
- Usar siempre datos sintéticos para tests y demos

## Checklist antes de cada PR

- [ ] `python -m bandit -r src/` sin hallazgos de severidad HIGH
- [ ] `pytest tests/` pasa al 100%
- [ ] El `semana-XX/README.md` está actualizado
- [ ] No hay datos reales de pacientes en el commit
- [ ] No hay credenciales en el código
