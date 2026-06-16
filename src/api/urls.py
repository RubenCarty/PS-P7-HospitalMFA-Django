from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from . import views

app_name = 'api'

router = DefaultRouter()
router.register('expedientes',  views.ExpedienteViewSet,  basename='expediente')
router.register('users',        views.UserProfileViewSet,  basename='user')
router.register('audit-logs',   views.AuditLogViewSet,     basename='auditlog')

urlpatterns = [
    path('', include(router.urls)),
    path('auth/token/',         TokenObtainPairView.as_view(),  name='token_obtain'),
    path('auth/token/refresh/', TokenRefreshView.as_view(),     name='token_refresh'),
]
