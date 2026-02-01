# Agregar CMake al PATH

CMake está instalado pero no está en el PATH. Sigue estos pasos:

## Opción 1: Agregar CMake al PATH Manualmente

1. **Busca la ubicación de CMake:**
   - Generalmente está en: `C:\Program Files\CMake\bin`
   - O en: `C:\Program Files (x86)\CMake\bin`
   - O en: `C:\Users\[TuUsuario]\AppData\Local\Programs\CMake\bin`

2. **Agrega al PATH del sistema:**
   - Presiona `Win + R`, escribe `sysdm.cpl` y presiona Enter
   - Ve a la pestaña "Opciones avanzadas"
   - Haz clic en "Variables de entorno"
   - En "Variables del sistema", busca "Path" y haz clic en "Editar"
   - Haz clic en "Nuevo" y agrega la ruta completa a la carpeta `bin` de CMake
   - Ejemplo: `C:\Program Files\CMake\bin`
   - Haz clic en "Aceptar" en todas las ventanas

3. **Reinicia PowerShell** completamente (cierra y vuelve a abrir)

4. **Verifica:**
   ```powershell
   cmake --version
   ```

## Opción 2: Usar la Ruta Completa Temporalmente

Si encuentras CMake, puedes usarlo directamente con la ruta completa:

```powershell
# Ejemplo (ajusta la ruta según tu instalación):
& "C:\Program Files\CMake\bin\cmake.exe" --version
```

Luego, para instalar face-recognition, puedes agregar CMake al PATH de la sesión actual:

```powershell
$env:Path += ";C:\Program Files\CMake\bin"
cmake --version
pip install face-recognition
```

## Opción 3: Reinstalar CMake con PATH

1. Desinstala CMake actual
2. Descarga el instalador desde: https://cmake.org/download/
3. Durante la instalación, **asegúrate de marcar "Add CMake to system PATH"**
4. Reinicia PowerShell

## Verificar Ubicación de CMake

Ejecuta este comando para buscar CMake:

```powershell
Get-ChildItem "C:\Program Files" -Filter "cmake.exe" -Recurse -ErrorAction SilentlyContinue | Select-Object FullName
Get-ChildItem "C:\Program Files (x86)" -Filter "cmake.exe" -Recurse -ErrorAction SilentlyContinue | Select-Object FullName
```
