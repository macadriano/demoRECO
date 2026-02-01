# Instalación de CMake (Requerido)

CMake es necesario para compilar dlib. Sigue estos pasos:

## Opción 1: Instalador de Windows (Recomendado)

1. **Descarga CMake:**
   - Ve a: https://cmake.org/download/
   - Descarga "Windows x64 Installer" (o x86 si tienes Windows de 32 bits)
   - Archivo: `cmake-x.x.x-windows-x86_64.msi`

2. **Instala CMake:**
   - Ejecuta el instalador descargado
   - **IMPORTANTE**: Durante la instalación, marca la opción:
     ✅ **"Add CMake to system PATH for all users"** 
     O
     ✅ **"Add CMake to system PATH for current user"**
   - Completa la instalación

3. **Verifica la instalación:**
   - Cierra y vuelve a abrir PowerShell
   - Ejecuta: `cmake --version`
   - Deberías ver la versión de CMake

4. **Continúa con la instalación:**
   ```powershell
   pip install face-recognition
   ```

## Opción 2: Usando Chocolatey (Si lo tienes instalado)

```powershell
choco install cmake
```

## Opción 3: Usando winget (Windows 10/11)

```powershell
winget install Kitware.CMake
```

## Después de instalar CMake

1. **Cierra y vuelve a abrir PowerShell** (importante para que se actualice el PATH)

2. **Verifica CMake:**
   ```powershell
   cmake --version
   ```

3. **Instala face-recognition:**
   ```powershell
   pip install face-recognition
   ```

## Si aún tienes problemas

Si después de instalar CMake sigues teniendo problemas, también necesitarás **Visual C++ Build Tools**:

1. Descarga desde: https://visualstudio.microsoft.com/downloads/
2. Busca "Build Tools for Visual Studio 2022"
3. Instala y selecciona "Desktop development with C++"
