from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Paradero(models.Model):
    """Modelo para paraderos de transporte público"""
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)
    latitud = models.FloatField(help_text="Latitud del paradero")
    longitud = models.FloatField(help_text="Longitud del paradero")
    direccion = models.CharField(max_length=300, blank=True)
    activo = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Paradero"
        verbose_name_plural = "Paraderos"
        ordering = ['nombre']

    def __str__(self):
        return self.nombre


class PuntoTuristico(models.Model):
    """Modelo para puntos turísticos de Huancayo"""
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField()
    latitud = models.FloatField(help_text="Latitud del punto turístico")
    longitud = models.FloatField(help_text="Longitud del punto turístico")
    direccion = models.CharField(max_length=300, blank=True)
    categoria = models.CharField(
        max_length=50,
        choices=[
            ('monumento', 'Monumento'),
            ('museo', 'Museo'),
            ('plaza', 'Plaza'),
            ('iglesia', 'Iglesia'),
            ('mirador', 'Mirador'),
            ('restaurante', 'Restaurante'),
            ('otro', 'Otro'),
        ],
        default='otro'
    )
    imagen = models.ImageField(upload_to='puntos_turisticos/', blank=True, null=True)
    horario_apertura = models.TimeField(blank=True, null=True)
    horario_cierre = models.TimeField(blank=True, null=True)
    precio_entrada = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    activo = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Punto Turístico"
        verbose_name_plural = "Puntos Turísticos"
        ordering = ['nombre']

    def __str__(self):
        return self.nombre


class Ruta(models.Model):
    """Modelo para rutas de transporte público"""
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)
    numero_ruta = models.CharField(max_length=50, unique=True)
    color = models.CharField(max_length=7, default='#FF0000', help_text="Color en formato HEX")
    activa = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Ruta"
        verbose_name_plural = "Rutas"
        ordering = ['numero_ruta']

    def __str__(self):
        return f"{self.numero_ruta} - {self.nombre}"


class RutaParadero(models.Model):
    """Modelo intermedio para relacionar rutas con paraderos"""
    ruta = models.ForeignKey(Ruta, on_delete=models.CASCADE, related_name='paraderos')
    paradero = models.ForeignKey(Paradero, on_delete=models.CASCADE, related_name='rutas')
    orden = models.PositiveIntegerField(help_text="Orden de paso del paradero en la ruta")
    tiempo_estimado = models.PositiveIntegerField(
        help_text="Tiempo estimado en minutos desde el inicio de la ruta",
        default=0
    )

    class Meta:
        verbose_name = "Paradero de Ruta"
        verbose_name_plural = "Paraderos de Rutas"
        ordering = ['ruta', 'orden']
        unique_together = ['ruta', 'orden']

    def __str__(self):
        return f"{self.ruta.numero_ruta} - {self.paradero.nombre} (Orden: {self.orden})"


class SegmentoRuta(models.Model):
    """Modelo para almacenar los segmentos de línea de las rutas"""
    ruta = models.ForeignKey(Ruta, on_delete=models.CASCADE, related_name='segmentos')
    coordenadas_json = models.JSONField(help_text="Coordenadas del segmento en formato JSON [[lng, lat], ...]")
    orden = models.PositiveIntegerField(help_text="Orden del segmento en la ruta")

    class Meta:
        verbose_name = "Segmento de Ruta"
        verbose_name_plural = "Segmentos de Rutas"
        ordering = ['ruta', 'orden']

    def __str__(self):
        return f"{self.ruta.numero_ruta} - Segmento {self.orden}"

