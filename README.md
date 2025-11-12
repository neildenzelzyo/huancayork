# 🗺️ Huancayork - Plataforma de Turismo y Transporte

Plataforma web para visualizar rutas de transporte público y puntos turísticos de Huancayo.

## 🚀 Tecnologías

- **Backend**: Django 4.2
- **Base de Datos**: PostgreSQL 15
- **Containerización**: Docker & Docker Compose
- **Mapas**: Leaflet.js con OpenStreetMap
- **Control de Versiones**: Git con GitHub

## 📋 Requisitos Previos

- Docker y Docker Compose instalados
- Git instalado
- Cuenta de GitHub

## 🛠️ Instalación

### 1. Clonar el repositorio

```bash
git clone <url-del-repositorio>
cd huancayork
```

### 2. Crear archivo de variables de entorno (opcional)

```bash
cp .env.example .env
```

Edita el archivo `.env` con tus configuraciones si es necesario.

### 3. Construir y ejecutar con Docker Compose

```bash
docker-compose up --build
```

Esto iniciará:
- PostgreSQL en el puerto 5432
- Django en el puerto 8000

### 4. Crear superusuario (en otra terminal)

```bash
docker-compose exec web python manage.py createsuperuser
```

### 5. Acceder a la aplicación

- **Aplicación web**: http://localhost:8000
- **Admin Django**: http://localhost:8000/admin
- **API REST**: http://localhost:8000/api/

## 🌿 Trabajo con Git Branches

### Crear una nueva rama para una funcionalidad

```bash
git checkout -b feature/nombre-funcionalidad
```

### Ejemplos de nombres de ramas

- `feature/agregar-filtros-mapa`
- `feature/mejorar-ui-rutas`
- `bugfix/corregir-geolocalizacion`
- `refactor/optimizar-consultas-db`

### Flujo de trabajo recomendado

1. **Crear branch desde main**:
   ```bash
   git checkout main
   git pull origin main
   git checkout -b feature/mi-funcionalidad
   ```

2. **Trabajar en la funcionalidad**:
   ```bash
   # Hacer cambios
   git add .
   git commit -m "Descripción de los cambios"
   ```

3. **Subir cambios a GitHub**:
   ```bash
   git push origin feature/mi-funcionalidad
   ```

4. **Crear Pull Request en GitHub** para mergear a main

5. **Después del merge, actualizar main local**:
   ```bash
   git checkout main
   git pull origin main
   ```

## 📁 Estructura del Proyecto

```
huancayork/
├── huancayork/          # Configuración principal de Django
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── mapas/              # Aplicación principal
│   ├── models.py       # Modelos de datos
│   ├── views.py        # Vistas y API
│   ├── serializers.py  # Serializers para API
│   ├── admin.py        # Configuración del admin
│   └── urls.py         # URLs de la app
├── templates/          # Plantillas HTML
│   └── mapas/
│       └── mapa.html   # Vista principal del mapa
├── static/             # Archivos estáticos
├── media/             # Archivos subidos por usuarios
├── docker-compose.yml # Configuración de Docker
├── Dockerfile         # Imagen de Docker
├── requirements.txt   # Dependencias Python
└── README.md          # Este archivo
```

## 🗄️ Modelos de Datos

### Paradero
- Ubicación geográfica de paraderos de transporte

### PuntoTuristico
- Puntos de interés turístico en Huancayo

### Ruta
- Rutas de transporte público con número y color

### RutaParadero
- Relación entre rutas y paraderos con orden

### SegmentoRuta
- Segmentos de línea para dibujar rutas en el mapa

## 🗺️ API Endpoints

### Rutas
- `GET /api/rutas/` - Listar todas las rutas
- `GET /api/rutas/{id}/` - Detalle de una ruta
- `GET /api/rutas/{id}/paraderos/` - Paraderos de una ruta

### Paraderos
- `GET /api/paraderos/` - Listar todos los paraderos
- `GET /api/paraderos/{id}/` - Detalle de un paradero

### Puntos Turísticos
- `GET /api/puntos-turisticos/` - Listar puntos turísticos
- `GET /api/puntos-turisticos/{id}/` - Detalle de un punto

## 🐳 Comandos Docker Útiles

```bash
# Ver logs
docker-compose logs -f

# Ejecutar migraciones
docker-compose exec web python manage.py migrate

# Crear migraciones
docker-compose exec web python manage.py makemigrations

# Acceder a la shell de Django
docker-compose exec web python manage.py shell

# Detener contenedores
docker-compose down

# Detener y eliminar volúmenes
docker-compose down -v
```

## 🔧 Desarrollo Local (sin Docker)

Si prefieres trabajar sin Docker:

```bash
# Crear entorno virtual
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Configurar PostgreSQL localmente
# Editar settings.py con tus credenciales

# Ejecutar migraciones
python manage.py migrate

# Crear superusuario
python manage.py createsuperuser

# Ejecutar servidor
python manage.py runserver
```

## 📝 Notas Importantes

- **Nunca trabajes directamente en main**: Siempre crea una branch para tus cambios
- **Commits descriptivos**: Usa mensajes claros sobre qué cambiaste
- **Pull antes de push**: Siempre actualiza tu branch antes de hacer push
- **Revisa antes de mergear**: Asegúrate de que todo funcione antes de crear un PR

## 🤝 Contribuir

1. Crea una branch para tu funcionalidad
2. Realiza tus cambios
3. Haz commit con mensajes descriptivos
4. Push a GitHub
5. Crea un Pull Request

## 📄 Licencia

Este proyecto es privado y está destinado únicamente para el desarrollo del proyecto Huancayork.

## 🆘 Soporte

Si encuentras algún problema:
1. Revisa los logs: `docker-compose logs`
2. Verifica que PostgreSQL esté corriendo
3. Asegúrate de que las migraciones estén aplicadas
4. Revisa que el puerto 8000 no esté en uso

