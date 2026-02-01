# Inicio Rápido

## Instalación Rápida (5 pasos)

### 1. Instalar Python
- Descarga desde https://www.python.org/downloads/
- **IMPORTANTE**: Marca "Add Python to PATH"
- Instala

### 2. Instalar CMake
- Descarga desde https://cmake.org/download/
- Instala marcando "Add to PATH"

### 3. Instalar Visual C++ Build Tools
- Descarga desde https://visualstudio.microsoft.com/downloads/
- Busca "Build Tools for Visual Studio 2022"
- Selecciona "Desktop development with C++"

### 4. Instalar Dependencias Python
Abre PowerShell en esta carpeta y ejecuta:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

**Si dlib falla**, usa:
```powershell
pip install dlib-binary
pip install face-recognition --force-reinstall
```

### 5. Ejecutar
```powershell
python app.py
```

Luego abre: http://localhost:5000

## Uso Rápido

1. **Capturar**: Ve a "Capturar", ingresa nombre, presiona 's' para guardar fotos
2. **Codificar**: Ve a "Codificar", genera los encodings
3. **Configurar**: Ve a "Reconocer", agrega información de personas
4. **Reconocer**: Inicia el reconocimiento en tiempo real

## ¿Problemas?

Lee `INSTALACION_WINDOWS.md` para guía detallada y solución de problemas.
