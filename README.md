# Sistema de Reconocimiento Facial

Aplicación web sencilla para captura, codificación y reconocimiento facial en tiempo real.

## Características

- 📸 **Captura de Imágenes**: Toma fotos desde cámara web o archivo de video
- 🔧 **Generación de Encodings**: Crea archivos pickle con encodings faciales
- 👁️ **Reconocimiento en Tiempo Real**: Identifica personas y muestra saludos personalizados
- 👥 **Gestión de Personas**: Agrega información personalizada (saludos, datos adicionales)
- 🌐 **Interfaz Web**: Interface HTML sencilla y moderna, sin necesidad de login

## Requisitos del Sistema

- Windows 10 o superior
- Python 3.8 o superior
- Cámara web (opcional, para captura y reconocimiento)
- 4GB RAM mínimo (8GB recomendado)

## Instalación en Windows

### Paso 1: Instalar Python

1. Descarga Python desde [python.org](https://www.python.org/downloads/)
2. Durante la instalación, **asegúrate de marcar la opción "Add Python to PATH"**
3. Verifica la instalación abriendo PowerShell y ejecutando:
   ```powershell
   python --version
   ```

### Paso 2: Instalar CMake (Requerido para dlib)

1. Descarga CMake desde [cmake.org](https://cmake.org/download/)
2. Selecciona "Add CMake to system PATH" durante la instalación
3. O descarga el instalador de Windows y agrega CMake manualmente al PATH

### Paso 3: Instalar Visual C++ Build Tools (Requerido para dlib)

1. Descarga "Build Tools for Visual Studio" desde [visualstudio.microsoft.com](https://visualstudio.microsoft.com/downloads/#build-tools-for-visual-studio-2022)
2. Durante la instalación, selecciona "Desktop development with C++"
3. Esto puede tardar varios minutos

**Alternativa más rápida**: Si tienes problemas, puedes instalar dlib precompilado:
```powershell
pip install dlib-binary
```

### Paso 4: Instalar Dependencias de Python

Abre PowerShell en la carpeta del proyecto y ejecuta:

```powershell
# Actualizar pip
python -m pip install --upgrade pip

# Instalar dependencias
pip install -r requirements.txt
```

**Nota**: La instalación de `dlib` y `face-recognition` puede tardar varios minutos.

### Paso 5: Verificar Instalación

Ejecuta este comando para verificar que todo esté instalado correctamente:

```powershell
python -c "import cv2, face_recognition, flask; print('¡Todo instalado correctamente!')"
```

## Uso

### Iniciar la Aplicación

1. Abre PowerShell en la carpeta del proyecto
2. Ejecuta:
   ```powershell
   python app.py
   ```
3. Abre tu navegador y ve a: `image.png`

### Flujo de Trabajo

#### 1. Capturar Imágenes

1. Ve a la sección **Capturar**
2. Ingresa el nombre de la persona (ej: "Juan Pérez")
3. Selecciona la fuente de video (cámara web o archivo)
4. Especifica cuántas imágenes capturar (recomendado: 10-15)
5. Haz clic en **Iniciar Captura**
6. En la ventana que se abre:
   - Presiona **'s'** para guardar cada imagen cuando veas una cara
   - Presiona **'q'** para salir

#### 2. Generar Encodings

1. Ve a la sección **Codificar**
2. Selecciona el método de detección:
   - **HOG**: Más rápido, recomendado para la mayoría de casos
   - **CNN**: Más preciso pero más lento
3. Haz clic en **Generar Encodings**
4. Espera a que termine el proceso (puede tardar varios minutos)

#### 3. Configurar Información de Personas

1. Ve a la sección **Reconocer**
2. En "Gestión de Personas", agrega información para cada persona:
   - **Nombre**: Debe coincidir exactamente con el nombre usado en la captura
   - **Saludo Personalizado**: Mensaje que se mostrará al reconocerla (ej: "¡Hola Juan!")
   - **Información Adicional**: Datos extra a mostrar (opcional)
3. Puedes editar la información de personas existentes

#### 4. Reconocer Caras

1. Ve a la sección **Reconocer**
2. Selecciona la fuente de video
3. Haz clic en **Iniciar Reconocimiento**
4. En la ventana que se abre:
   - Las personas conocidas verán su saludo personalizado
   - Las desconocidas verán "No te conozco"
   - Presiona **'q'** para salir

## Estructura del Proyecto

```
demoRECO/
├── app.py                 # Aplicación Flask principal
├── requirements.txt       # Dependencias de Python
├── README.md             # Este archivo
├── modules/              # Módulos de la aplicación
│   ├── __init__.py
│   ├── capture.py        # Captura de imágenes
│   ├── encoder.py        # Generación de encodings
│   ├── recognizer.py     # Reconocimiento facial
│   └── database.py       # Base de datos SQLite
├── templates/            # Plantillas HTML
│   ├── base.html
│   ├── index.html
│   ├── capture.html
│   ├── encode.html
│   └── recognize.html
├── dataset/             # Imágenes capturadas (se crea automáticamente)
│   └── [nombre_persona]/
│       └── *.jpg
├── encodings/           # Archivos pickle (se crea automáticamente)
│   └── encodings.pickle
└── facial_recognition.db # Base de datos SQLite (se crea automáticamente)
```

## Solución de Problemas

### Error al instalar dlib

**Problema**: `pip install dlib` falla con errores de compilación.

**Solución 1**: Instalar dlib precompilado:
```powershell
pip install dlib-binary
```

**Solución 2**: Asegúrate de tener instalado:
- CMake
- Visual C++ Build Tools
- Python 3.8 o superior

### Error: "No module named 'cv2'"

**Solución**: Reinstala opencv-python:
```powershell
pip install --upgrade opencv-python
```

### La cámara no se abre

**Solución**: 
- Verifica que la cámara no esté siendo usada por otra aplicación
- Prueba cambiar el número de cámara (0, 1, 2, etc.)
- Si usas un archivo de video, verifica que la ruta sea correcta

### Error: "No se encontró el archivo de encodings"

**Solución**: Debes generar los encodings primero en la sección **Codificar** antes de usar el reconocimiento.

### El reconocimiento no funciona bien

**Solución**:
- Captura más imágenes (15-20 por persona)
- Asegúrate de tener buena iluminación
- Regenera los encodings después de agregar nuevas personas
- Prueba con el método CNN en lugar de HOG

## Próximos Pasos (Extensión Web)

Para extender esta aplicación a una solución web completa:

### Backend (Django)
- Migrar la lógica de Flask a Django
- Implementar autenticación de usuarios
- API REST para integración con frontend
- Almacenamiento de imágenes en cloud storage

### Frontend (React)
- Aplicación React para interfaz moderna
- WebRTC para captura de video en navegador
- Notificaciones en tiempo real
- Dashboard de administración

## Licencia

Software libre para uso educativo y personal.

## Soporte

Para problemas o preguntas, revisa la sección de Solución de Problemas arriba o consulta la documentación de las librerías utilizadas.
