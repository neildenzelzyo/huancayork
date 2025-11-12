# ✅ Configuración de Git Completada

## Estado Actual

✅ **Repositorio Git inicializado**
✅ **Branch `main` creada** (código estable)
✅ **Branch `develop` creada** (desarrollo activo)
✅ **Commit inicial realizado**
✅ **.gitignore configurado**

## Estructura de Branches

```
main          ← Código de producción (estable)
└── develop   ← Código de desarrollo (activo)
```

## Próximos Pasos

### 1. Conectar con GitHub

```bash
# Crear repositorio en GitHub primero, luego:
git remote add origin https://github.com/tu-usuario/huancayork.git
git push -u origin main
git push -u origin develop
```

### 2. Trabajar en una nueva funcionalidad

```bash
# Desde develop
git checkout develop
git pull origin develop

# Crear nueva branch
git checkout -b feature/nombre-funcionalidad develop

# Trabajar, hacer commits
git add .
git commit -m "feat: descripción del cambio"
git push origin feature/nombre-funcionalidad
```

### 3. Crear Pull Request

1. Ir a GitHub
2. Crear Pull Request desde `feature/nombre-funcionalidad` hacia `develop`
3. Revisar y mergear
4. Actualizar develop local: `git checkout develop && git pull`

## Archivos Creados

- `.gitignore` - Archivos y carpetas ignorados por Git
- `.github/BRANCH_STRATEGY.md` - Documentación de estrategia de branches
- `.github/workflows/ci.yml` - Workflow de CI/CD para GitHub Actions

## Comandos Útiles

```bash
# Ver branches
git branch -a

# Cambiar de branch
git checkout nombre-branch

# Ver estado
git status

# Ver historial
git log --oneline --graph --all

# Ver diferencias
git diff
```

## Reglas Importantes

1. ✅ **NUNCA trabajar directamente en `main`**
2. ✅ **Siempre crear una branch para cada cambio**
3. ✅ **Hacer commits frecuentes y descriptivos**
4. ✅ **Actualizar tu branch antes de crear PR**
5. ✅ **Revisar código antes de mergear**

