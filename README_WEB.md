# Portal Web ISO 27001:2022 - Lead Auditor Certification

## 🚀 Sistema Web Completo Implementado

Portal web completo para evaluaciones de certificación ISO 27001:2022 con interfaz moderna, timer en tiempo real, y generación automática de reportes.

---

## ✨ Características Principales

### 1. Autenticación Segura
- ✅ Registro de usuarios
- ✅ Login con contraseñas hasheadas (bcrypt)
- ✅ Sesiones seguras con Flask-Login
- ✅ Protección CSRF

### 2. Dashboard Interactivo
- ✅ Estadísticas personalizadas
- ✅ Historial de evaluaciones
- ✅ Inicio rápido de nueva evaluación

### 3. Evaluación Online
- ✅ **Timer de 120 minutos** con alertas visuales
- ✅ **100 preguntas** de opción múltiple
- ✅ **Guardado automático** vía AJAX
- ✅ **Navegación fluida** entre preguntas
- ✅ **Mapa de preguntas** para vista general
- ✅ **Progreso en tiempo real**

### 4. Resultados Detallados
- ✅ Puntaje inmediato al finalizar
- ✅ Estadísticas por dominio ISO 27001
- ✅ Retroalimentación técnica completa
- ✅ Referencias normativas

### 5. Diseño Responsive
- ✅ Optimizado para desktop, tablet y móvil
- ✅ Bootstrap 5
- ✅ Font Awesome icons
- ✅ Interfaz moderna y profesional

---

## 📦 Instalación

### Paso 1: Instalar Dependencias

```bash
pip install -r requirements_web.txt
```

### Paso 2: Configurar Base de Datos

```bash
# Ejecutar migración para agregar columnas necesarias
psql -U postgres -d iso27001_certification -f database/06_migracion_web.sql
```

O desde Python:
```python
from app import create_app, db
app = create_app()
with app.app_context():
    db.create_all()
```

### Paso 3: Ejecutar Aplicación

```bash
python run.py
```

La aplicación estará disponible en: **http://localhost:5013**

---

## 🗂️ Estructura del Proyecto

```
ISO-27001-auditor-lider/
├── app/
│   ├── __init__.py              # Factory app
│   ├── config.py                # Configuración
│   ├── models.py                # Modelos SQLAlchemy
│   ├── routes.py                # Rutas principales
│   │
│   ├── auth/                    # Autenticación
│   │   ├── __init__.py
│   │   ├── routes.py            # Login/Registro/Logout
│   │   └── forms.py             # Formularios WTF
│   │
│   ├── evaluacion/              # Evaluaciones
│   │   ├── __init__.py
│   │   └── routes.py            # CRUD evaluaciones + APIs
│   │
│   ├── resultados/              # Resultados
│   │   ├── __init__.py
│   │   └── routes.py            # Historial y estadísticas
│   │
│   ├── static/                  # Archivos estáticos
│   │   ├── css/
│   │   │   └── main.css
│   │   ├── js/
│   │   └── img/
│   │
│   └── templates/               # Templates HTML
│       ├── base.html            # Template base
│       ├── index.html           # Landing page
│       ├── auth/
│       │   ├── login.html
│       │   └── registro.html
│       ├── evaluacion/
│       │   ├── dashboard.html
│       │   ├── nueva.html
│       │   ├── evaluacion.html  # Interfaz principal
│       │   ├── resultado.html
│       │   └── detalles.html
│       └── resultados/
│           └── historial.html
│
├── database/
│   └── 06_migracion_web.sql     # Migración para web
│
├── run.py                        # Punto de entrada
├── requirements_web.txt          # Dependencias
└── README_WEB.md                 # Esta documentación
```

---

## 🎯 Uso del Sistema

### 1. Registro de Usuario

1. Ir a http://localhost:5013
2. Click en "Registrarse"
3. Completar formulario:
   - Nombre completo
   - Email
   - Organización (opcional)
   - Contraseña (mín. 6 caracteres)
4. Click "Registrarse"
5. Login automático → Dashboard

### 2. Realizar Evaluación

1. En Dashboard, click "Iniciar Nueva Evaluación"
2. Leer instrucciones
3. Click "Comenzar Evaluación"
4. **Timer inicia automáticamente** (120 minutos)
5. Responder preguntas:
   - Seleccionar opción (A/B/C/D)
   - **Respuesta se guarda automáticamente**
   - Navegar con botones Anterior/Siguiente
   - Ver progreso en sidebar
   - Usar "Mapa de Preguntas" para saltar
6. Al terminar, click "Finalizar Evaluación"
7. Confirmar en modal
8. Ver resultado inmediato

### 3. Revisar Resultados

- **Resultado inmediato** con porcentaje y estado
- **Estadísticas por dominio** en tabla
- **Ver Respuestas Detalladas** para retroalimentación completa
- Cada pregunta muestra:
  - Opción seleccionada
  - Opción correcta
  - Explicación técnica de por qué es correcta
  - Si incorrecta, explicación de por qué no lo es
  - Referencia normativa (ej: ISO 27001:2022, Cláusula 6.1)

### 4. Historial

- Acceder desde navbar o dashboard
- Ver todas las evaluaciones pasadas
- Click para ver detalles de cada una

---

## 🔧 Configuración

### Variables de Entorno

Crear archivo `.env` (opcional):

```bash
FLASK_ENV=development
SECRET_KEY=tu-secret-key-super-segura
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/iso27001_certification
```

### Configuración de Evaluación

En `app/config.py`:

```python
TIEMPO_EVALUACION_MINUTOS = 120  # Duración
PREGUNTAS_TOTALES = 100          # Número de preguntas
PORCENTAJE_APROBACION = 70       # % mínimo para aprobar
```

---

## 🛠️ Desarrollo

### Modo Debug

```bash
export FLASK_ENV=development  # Linux/Mac
set FLASK_ENV=development     # Windows

python run.py
```

### Testing

```python
# En consola Python
from app import create_app, db
from app.models import Usuario, Evaluacion

app = create_app('development')
with app.app_context():
    # Crear usuario de prueba
    user = Usuario(nombre_completo='Test User', email='test@test.com')
    user.set_password('test123')
    db.session.add(user)
    db.session.commit()
```

---

## 📊 API Endpoints

### Autenticación
- `POST /auth/login` - Iniciar sesión
- `POST /auth/registro` - Registrarse
- `GET /auth/logout` - Cerrar sesión

### Evaluaciones
- `GET /evaluacion/dashboard` - Dashboard
- `GET /evaluacion/nueva` - Instrucciones
- `POST /evaluacion/nueva` - Iniciar evaluación
- `GET /evaluacion/<id>` - Realizar evaluación
- `POST /evaluacion/api/<id>/respuesta` - Guardar respuesta (AJAX)
- `GET /evaluacion/api/<id>/tiempo_restante` - Obtener timer
- `POST /evaluacion/<id>/finalizar` - Finalizar
- `GET /evaluacion/<id>/resultado` - Ver resultado
- `GET /evaluacion/<id>/detalles` - Ver retroalimentación

### Resultados
- `GET /resultados/historial` - Historial completo

---

## 🚀 Producción

### Opción 1: Gunicorn (Recomendado)

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 "app:create_app()"
```

### Opción 2: Nginx + Gunicorn

```nginx
server {
    listen 80;
    server_name iso27001.tudominio.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /static {
        alias /ruta/a/app/static;
    }
}
```

### Configuración Producción

1. Cambiar `SECRET_KEY` en variables de entorno
2. Establecer `FLASK_ENV=production`
3. Usar PostgreSQL en servidor dedicado
4. Configurar HTTPS
5. Implementar backups automáticos

---

## 📝 Notas Importantes

1. **Preguntas:** Asegúrate de cargar las 100 preguntas ejecutando `database/03_insert_preguntas.sql`

2. **Timer:** El timer es client-side con validación server-side. Si el usuario cierra el navegador, puede continuar donde quedó mientras el tiempo no se agote.

3. **Guardado Automático:** Cada respuesta se guarda inmediatamente en la base de datos vía AJAX. No hay riesgo de pérdida de datos.

4. **Sesiones:** Las sesiones expiran después de 2 horas de inactividad (configurable en `config.py`).

5. **Responsive:** La interfaz se adapta a móviles, tablets y desktops.

---

## 🐛 Troubleshooting

### Error: "No module named 'app'"
```bash
# Asegúrate de estar en el directorio correcto
cd /ruta/a las/ISO-27001-auditor-lider
python run.py
```

### Error: "could not connect to server"
```bash
# Verificar que PostgreSQL esté corriendo
Get-Service -Name "*postgres*"

# Verificar credenciales en app/config.py
```

### Timer no funciona
- Verificar que jQuery esté cargado
- Revisar consola del navegador (F12) por errores JavaScript

---

## 📚 Recursos Adicionales

- [Guía de Estudio](Guia_Estudio_ISO27001_2022.md)
- [Banco de Preguntas](Banco_Preguntas_ISO27001.md)
- [Casos de Estudio](Casos_Estudio_ISO27001.md)

---

## 👨‍💻 Soporte

Para problemas o preguntas:
1. Revisar esta documentación
2. Consultar logs de Flask
3. Verificar base de datos

---

**¡Sistema web completamente funcional listo para uso!** 🎉
