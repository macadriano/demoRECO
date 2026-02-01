# Guía Detallada de Instalación para Windows

Esta guía te llevará paso a paso para instalar todas las dependencias necesarias en Windows.

## Requisitos Previos

- Windows 10 o superior
- Conexión a Internet
- Al menos 2GB de espacio libre en disco

## Paso 1: Instalar Python

### Opción A: Instalador Oficial (Recomendado)

1. Ve a https://www.python.org/downloads/
2. Descarga la última versión de Python 3.8 o superior
3. Ejecuta el instalador
4. **IMPORTANTE**: Marca la casilla "Add Python to PATH" antes de instalar
5. Haz clic en "Install Now"
6. Espera a que termine la instalación

### Verificar Instalación

Abre PowerShell (presiona `Win + X` y selecciona "Windows PowerShell") y ejecuta:

```powershell
python --version
```

Deberías ver algo como: `Python 3.11.x`

Si no funciona, reinicia PowerShell o tu computadora.

## Paso 2: Instalar CMake

CMake es necesario para compilar dlib.

1. Ve a https://cmake.org/download/
2. Descarga "Windows x64 Installer" (o x86 si tienes Windows de 32 bits)
3. Ejecuta el instalador
4. Durante la instalación, selecciona "Add CMake to system PATH for all users" o "Add CMake to system PATH for current user"
5. Completa la instalación

### Verificar CMake

En PowerShell:

```powershell
cmake --version
```

## Paso 3: Instalar Visual C++ Build Tools

Esto es necesario para compilar paquetes de Python que requieren C++.

### Opción A: Build Tools (Más ligero)

1. Ve a https://visualstudio.microsoft.com/downloads/
2. Desplázate hasta "All downloads" y busca "Build Tools for Visual Studio 2022"
3. Descarga e instala
4. Durante la instalación, selecciona "Desktop development with C++"
5. Esto puede tardar 20-30 minutos

### Opción B: Visual Studio Community (Completo)

Si prefieres instalar Visual Studio completo:

1. Descarga Visual Studio Community desde https://visualstudio.microsoft.com/
2. Durante la instalación, selecciona "Desktop development with C++"
3. Esto puede tardar más tiempo pero incluye más herramientas

## Paso 4: Instalar Dependencias de Python

### Actualizar pip

Abre PowerShell en la carpeta del proyecto y ejecuta:

```powershell
python -m pip install --upgrade pip
```

### Instalar dependencias

```powershell
pip install -r requirements.txt
```

**Nota**: La instalación de `dlib` puede tardar 10-20 minutos ya que se compila desde el código fuente.

### Si dlib falla al instalar

Si tienes problemas con dlib, puedes usar una versión precompilada:

```powershell
pip uninstall dlib
pip install dlib-binary
```

Luego reinstala face-recognition:

```powershell
pip install face-recognition --force-reinstall
```

## Paso 5: Verificar Instalación

Ejecuta este comando para verificar que todo esté instalado:

```powershell
python -c "import cv2; import face_recognition; import flask; import imutils; print('✓ Todas las librerías instaladas correctamente')"
```

Deberías ver el mensaje de éxito sin errores.

## Paso 6: Ejecutar la Aplicación

1. Abre PowerShell en la carpeta del proyecto
2. Ejecuta:

```powershell
python app.py
```

3. Deberías ver un mensaje como:
   ```
   * Running on http://127.0.0.1:5000
   ```

4. Abre tu navegador y ve a: `http://localhost:5000`

## Solución de Problemas Comunes

### "python no se reconoce como comando"

**Solución**: Python no está en el PATH. Reinstala Python marcando "Add Python to PATH" o agrega Python manualmente al PATH del sistema.

### Error al instalar dlib: "CMake Error"

**Solución**: 
1. Verifica que CMake esté instalado: `cmake --version`
2. Asegúrate de que CMake esté en el PATH
3. O usa dlib-binary: `pip install dlib-binary`

### Error: "Microsoft Visual C++ 14.0 or greater is required"

**Solución**: Instala Visual C++ Build Tools (Paso 3)

### La cámara no funciona

**Solución**:
- Verifica que la cámara no esté siendo usada por otra aplicación (Skype, Teams, etc.)
- Prueba con diferentes números de cámara (0, 1, 2)
- Verifica los permisos de la cámara en Windows Settings > Privacy > Camera

### Puerto 5000 ya está en uso

**Solución**: Cambia el puerto en `app.py`:

```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Cambia 5000 a 5001
```

## Comandos Útiles

### Crear entorno virtual (Opcional pero recomendado)

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Verificar versiones instaladas

```powershell
pip list | findstr "opencv face-recognition flask"
```

### Reinstalar una librería específica

```powershell
pip uninstall nombre-libreria
pip install nombre-libreria
```

## Próximos Pasos

Una vez que todo esté instalado:

1. Lee el README.md principal para aprender a usar la aplicación
2. Comienza capturando imágenes de personas
3. Genera los encodings
4. Configura la información de las personas
5. ¡Disfruta del reconocimiento facial!

## Soporte Adicional

Si sigues teniendo problemas:

1. Verifica que todas las versiones sean compatibles
2. Asegúrate de tener las últimas actualizaciones de Windows
3. Revisa los logs de error en PowerShell para más detalles
4. Considera usar un entorno virtual para aislar las dependencias
