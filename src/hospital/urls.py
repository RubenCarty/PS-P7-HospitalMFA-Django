from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    # Admin con OTP requerido
    path('admin/', admin.site.urls),

    # MFA login (reemplaza django.contrib.auth.urls)
    path('account/', include('two_factor.urls', namespace='two_factor')),

    # Módulos del sistema hospitalario
    path('', RedirectView.as_view(url='/dashboard/', permanent=False)),
    path('dashboard/', include('accounts.urls', namespace='accounts')),
    path('expedientes/', include('medical_records.urls', namespace='medical_records')),
    path('auditoria/', include('audit_logs.urls', namespace='audit_logs')),

    # API REST
    path('api/v1/', include('api.urls', namespace='api')),
]
