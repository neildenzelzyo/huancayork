from rest_framework import serializers
from .models import Paradero, PuntoTuristico, Ruta, RutaParadero, SegmentoRuta


class ParaderoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Paradero
        fields = ['id', 'nombre', 'descripcion', 'latitud', 'longitud', 
                  'direccion', 'activo', 'fecha_creacion']


class PuntoTuristicoSerializer(serializers.ModelSerializer):
    imagen_url = serializers.SerializerMethodField()

    class Meta:
        model = PuntoTuristico
        fields = ['id', 'nombre', 'descripcion', 'latitud', 'longitud',
                  'direccion', 'categoria', 'imagen_url', 'horario_apertura',
                  'horario_cierre', 'precio_entrada', 'activo', 'fecha_creacion']

    def get_imagen_url(self, obj):
        if obj.imagen:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.imagen.url)
        return None


class RutaParaderoSerializer(serializers.ModelSerializer):
    paradero = ParaderoSerializer(read_only=True)

    class Meta:
        model = RutaParadero
        fields = ['id', 'paradero', 'orden', 'tiempo_estimado']


class SegmentoRutaSerializer(serializers.ModelSerializer):
    coordenadas = serializers.SerializerMethodField()

    class Meta:
        model = SegmentoRuta
        fields = ['id', 'orden', 'coordenadas']

    def get_coordenadas(self, obj):
        if obj.coordenadas_json:
            return obj.coordenadas_json
        return []


class RutaSerializer(serializers.ModelSerializer):
    paraderos = RutaParaderoSerializer(many=True, read_only=True, source='paraderos.all')
    segmentos = SegmentoRutaSerializer(many=True, read_only=True, source='segmentos.all')

    class Meta:
        model = Ruta
        fields = ['id', 'nombre', 'descripcion', 'numero_ruta', 'color',
                  'activa', 'paraderos', 'segmentos', 'fecha_creacion']

