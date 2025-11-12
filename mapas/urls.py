from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ParaderoViewSet, PuntoTuristicoViewSet, RutaViewSet, mapa_view

router = DefaultRouter()
router.register(r'paraderos', ParaderoViewSet, basename='paradero')
router.register(r'puntos-turisticos', PuntoTuristicoViewSet, basename='puntoturistico')
router.register(r'rutas', RutaViewSet, basename='ruta')

urlpatterns = [
    path('', mapa_view, name='mapa'),
    path('api/', include(router.urls)),
]

