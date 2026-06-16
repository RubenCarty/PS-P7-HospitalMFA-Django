from django.urls import path
from . import views

app_name = 'audit_logs'

urlpatterns = [
    path('',            views.lista_audit,          name='lista'),
    path('integridad/', views.verificar_integridad,  name='integridad'),
]
