# Solución de Errores de Instalación

## Error: "Cannot import 'setuptools.build_meta'"

Este error ocurre cuando setuptools está desactualizado o hay conflictos de versiones.

### Solución Rápida

Ejecuta estos comandos en orden:

```powershell
# 1. Actualizar herramientas de construcción
python -m pip install --upgrade pip setuptools wheel

# 2. Instalar dependencias una por una
pip install Flask
pip install opencv-python
pip install numpy
pip install Pillow
pip install imutils
pip install face-recognition

# 3. Instalar dlib-binary (más fácil que dlib)
pip install dlib-binary
```

### Solución Automática

Usa el script `INSTALAR.bat` que instala todo automáticamente:

```powershell
.\INSTALAR.bat
```

## Error: numpy no compatible con Python 3.12

Python 3.12 requiere numpy 1.26.0 o superior.

**Solución:**
```powershell
pip install --upgrade numpy
```

## Error: dlib no se compila

dlib es problemático de compilar. Usa la versión precompilada:

```powershell
pip uninstall dlib
pip install dlib-binary
```

## Error: "Defaulting to user installation"

Esto no es un error, solo una advertencia. Significa que los paquetes se instalan en tu carpeta de usuario.

**Solución opcional (recomendada):** Usa un entorno virtual:

```powershell
# Crear entorno virtual
python -m venv venv

# Activar (PowerShell)
.\venv\Scripts\Activate.ps1

# O si no funciona, usar:
venv\Scripts\activate.bat

# Instalar dependencias
pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
```

## Verificar Instalación

Después de instalar, verifica que todo funcione:

```powershell
python -c "import cv2; import face_recognition; import flask; import numpy; print('✓ Todo OK')"
```

Si ves el mensaje "✓ Todo OK", la instalación fue exitosa.

## Orden Recomendado de Instalación

1. **Actualizar herramientas:**
   ```powershell
   python -m pip install --upgrade pip setuptools wheel
   ```

2. **Instalar dependencias básicas:**
   ```powershell
   pip install Flask numpy Pillow
   ```

3. **Instalar OpenCV:**
   ```powershell
   pip install opencv-python
   ```

4. **Instalar utilidades:**
   ```powershell
   pip install imutils
   ```

5. **Instalar face-recognition (puede tardar):**
   ```powershell
   pip install face-recognition
   ```

6. **Instalar dlib-binary:**
   ```powershell
   pip install dlib-binary
   ```

## Si Nada Funciona

1. **Reinstalar Python:**
   - Desinstala Python
   - Descarga la última versión desde python.org
   - Marca "Add Python to PATH"
   - Reinstala

2. **Usar Python 3.11 en lugar de 3.12:**
   - Python 3.11 tiene mejor compatibilidad con algunas librerías
   - Puedes tener múltiples versiones instaladas

3. **Contactar para ayuda:**
   - Comparte el mensaje de error completo
   - Indica tu versión de Python: `python --version`
   - Indica tu versión de Windows
