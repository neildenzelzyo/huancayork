# 🌿 Estrategia de Branches - Huancayork

## Estructura de Branches

### Branches Principales

- **`main`**: Branch principal de producción. Solo contiene código estable y probado.
- **`develop`**: Branch de desarrollo. Integra todas las funcionalidades antes de pasar a main.

### Branches de Trabajo

#### Feature Branches
Para nuevas funcionalidades:
```
feature/nombre-funcionalidad
```

**Ejemplos:**
- `feature/agregar-filtros-mapa`
- `feature/integracion-pagos`
- `feature/notificaciones-push`

**Flujo:**
1. Crear desde `develop`: `git checkout -b feature/nueva-funcionalidad develop`
2. Trabajar en la funcionalidad
3. Hacer commits frecuentes con mensajes descriptivos
4. Push: `git push origin feature/nueva-funcionalidad`
5. Crear Pull Request a `develop`
6. Después del merge, eliminar la branch local

#### Bugfix Branches
Para corrección de bugs:
```
bugfix/descripcion-bug
```

**Ejemplos:**
- `bugfix/corregir-geolocalizacion`
- `bugfix/error-carga-rutas`
- `bugfix/validacion-formularios`

**Flujo:**
1. Crear desde `develop`: `git checkout -b bugfix/descripcion develop`
2. Corregir el bug
3. Push y crear Pull Request a `develop`

#### Hotfix Branches
Para correcciones urgentes en producción:
```
hotfix/descripcion-urgente
```

**Flujo:**
1. Crear desde `main`: `git checkout -b hotfix/descripcion main`
2. Corregir el problema
3. Merge a `main` y `develop`
4. Crear tag de versión

#### Release Branches
Para preparar releases:
```
release/v1.0.0
```

## Convenciones de Nombres

### Commits
Usar mensajes descriptivos en español:
```
feat: agregar filtro de rutas por categoría
fix: corregir error en cálculo de distancias
docs: actualizar README con nuevas instrucciones
refactor: optimizar consultas de base de datos
test: agregar tests para modelo Ruta
style: formatear código según PEP 8
```

### Branches
- Usar minúsculas
- Separar palabras con guiones
- Ser descriptivo pero conciso
- No usar espacios ni caracteres especiales

## Flujo de Trabajo Recomendado

### 1. Iniciar una nueva funcionalidad

```bash
# Actualizar develop
git checkout develop
git pull origin develop

# Crear nueva branch
git checkout -b feature/mi-funcionalidad develop

# Trabajar y hacer commits
git add .
git commit -m "feat: descripción del cambio"
git push origin feature/mi-funcionalidad
```

### 2. Terminar una funcionalidad

```bash
# Asegurarse de estar actualizado
git checkout develop
git pull origin develop
git checkout feature/mi-funcionalidad
git merge develop  # Resolver conflictos si hay

# Push final
git push origin feature/mi-funcionalidad

# Crear Pull Request en GitHub
```

### 3. Después del merge

```bash
# Actualizar develop local
git checkout develop
git pull origin develop

# Eliminar branch local
git branch -d feature/mi-funcionalidad
```

## Reglas Importantes

1. **NUNCA trabajar directamente en `main`**
2. **Siempre crear una branch para cada cambio**
3. **Hacer commits frecuentes y descriptivos**
4. **Actualizar tu branch antes de crear PR**
5. **Revisar código antes de mergear**
6. **Mantener `main` siempre estable**

## Protección de Branches

En GitHub, configurar protección para:
- `main`: Requiere PR, revisión de código, y tests pasando
- `develop`: Requiere PR y revisión de código

## Tags y Versiones

Usar versionado semántico (SemVer):
- `v1.0.0` - Release inicial
- `v1.1.0` - Nueva funcionalidad
- `v1.1.1` - Bugfix

```bash
# Crear tag
git tag -a v1.0.0 -m "Release versión 1.0.0"
git push origin v1.0.0
```

