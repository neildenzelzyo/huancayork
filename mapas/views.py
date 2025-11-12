from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import render
from .models import Paradero, PuntoTuristico, Ruta, RutaParadero, SegmentoRuta
from .serializers import (
    ParaderoSerializer, PuntoTuristicoSerializer, RutaSerializer,
    RutaParaderoSerializer, SegmentoRutaSerializer
)


class ParaderoViewSet(viewsets.ModelViewSet):
    queryset = Paradero.objects.filter(activo=True)
    serializer_class = ParaderoSerializer

    @action(detail=False, methods=['get'])
    def activos(self, request):
        paraderos = Paradero.objects.filter(activo=True)
        serializer = self.get_serializer(paraderos, many=True)
        return Response(serializer.data)


class PuntoTuristicoViewSet(viewsets.ModelViewSet):
    queryset = PuntoTuristico.objects.filter(activo=True)
    serializer_class = PuntoTuristicoSerializer

    def get_serializer_context(self):
        context = super().get_serializer_context()
        context['request'] = self.request
        return context

    @action(detail=False, methods=['get'])
    def activos(self, request):
        puntos = PuntoTuristico.objects.filter(activo=True)
        serializer = self.get_serializer(puntos, many=True)
        return Response(serializer.data)


class RutaViewSet(viewsets.ModelViewSet):
    queryset = Ruta.objects.filter(activa=True)
    serializer_class = RutaSerializer

    @action(detail=False, methods=['get'])
    def activas(self, request):
        rutas = Ruta.objects.filter(activa=True)
        serializer = self.get_serializer(rutas, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def paraderos(self, request, pk=None):
        ruta = self.get_object()
        paraderos = RutaParadero.objects.filter(ruta=ruta).order_by('orden')
        serializer = RutaParaderoSerializer(paraderos, many=True)
        return Response(serializer.data)


def mapa_view(request):
    """Vista principal del mapa interactivo"""
    return render(request, 'mapas/mapa.html')

