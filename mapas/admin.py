from django.contrib import admin
from .models import Paradero, PuntoTuristico, Ruta, RutaParadero, SegmentoRuta


@admin.register(Paradero)
class ParaderoAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'direccion', 'latitud', 'longitud', 'activo', 'fecha_creacion']
    list_filter = ['activo', 'fecha_creacion']
    search_fields = ['nombre', 'direccion']
    fields = ['nombre', 'descripcion', 'latitud', 'longitud', 'direccion', 'activo']


@admin.register(PuntoTuristico)
class PuntoTuristicoAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'categoria', 'latitud', 'longitud', 'activo', 'fecha_creacion']
    list_filter = ['categoria', 'activo', 'fecha_creacion']
    search_fields = ['nombre', 'descripcion']
    fields = ['nombre', 'descripcion', 'latitud', 'longitud', 'direccion', 'categoria', 
              'imagen', 'horario_apertura', 'horario_cierre', 'precio_entrada', 'activo']


@admin.register(Ruta)
class RutaAdmin(admin.ModelAdmin):
    list_display = ['numero_ruta', 'nombre', 'activa', 'fecha_creacion']
    list_filter = ['activa', 'fecha_creacion']
    search_fields = ['numero_ruta', 'nombre']


@admin.register(RutaParadero)
class RutaParaderoAdmin(admin.ModelAdmin):
    list_display = ['ruta', 'paradero', 'orden', 'tiempo_estimado']
    list_filter = ['ruta']
    ordering = ['ruta', 'orden']


@admin.register(SegmentoRuta)
class SegmentoRutaAdmin(admin.ModelAdmin):
    list_display = ['ruta', 'orden']
    list_filter = ['ruta']
    ordering = ['ruta', 'orden']
    fields = ['ruta', 'coordenadas_json', 'orden']

