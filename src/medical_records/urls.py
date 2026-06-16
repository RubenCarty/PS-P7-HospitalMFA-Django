from django.urls import path
from . import views

app_name = 'medical_records'

urlpatterns = [
    path('',              views.lista_expedientes,  name='lista'),
    path('nuevo/',        views.crear_expediente,   name='crear'),
    path('<uuid:pk>/',    views.detalle_expediente,  name='detalle'),
    path('<uuid:pk>/editar/', views.editar_expediente, name='editar'),
]
