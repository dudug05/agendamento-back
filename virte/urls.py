from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import (TokenObtainPairView,TokenRefreshView,TokenVerifyView)
from drf_spectacular.views import SpectacularAPIView, SpectacularRedocView, SpectacularSwaggerView
from rest_framework.routers import DefaultRouter

from core.views import UserViewSet, PatientViewSet, AgendaViewSet, EvolutionViewSet, SpecialistViewSet


router = DefaultRouter()
router.register(r"user", UserViewSet)
router.register(r"patients", PatientViewSet)
router.register(r"agenda", AgendaViewSet)
router.register(r"evolutions", EvolutionViewSet)
router.register(r"specialist", SpecialistViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    #Swagger Docs
    path('docs/schemas', SpectacularAPIView.as_view(), name='schema'),
    path('docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('docs/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
    #Token JWT
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/verify/', TokenVerifyView.as_view(), name='token_verify'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    #Endpoints da API
    path("api/", include(router.urls)),
]
