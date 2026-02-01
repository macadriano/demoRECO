@echo off
echo ========================================
echo  Instalacion de Dependencias
echo ========================================
echo.

echo [1/4] Actualizando pip...
python -m pip install --upgrade pip
echo.

echo [2/4] Instalando setuptools y wheel...
pip install --upgrade setuptools wheel
echo.

echo [3/4] Instalando dependencias principales...
pip install Flask opencv-python face-recognition imutils numpy Pillow
echo.

echo [4/4] Instalando dlib (intentando dlib-binary primero)...
pip install dlib-binary
if %errorlevel% neq 0 (
    echo dlib-binary no disponible, intentando dlib normal...
    pip install dlib
)
echo.

echo ========================================
echo  Instalacion completada!
echo ========================================
echo.
echo Verificando instalacion...
python -c "import cv2; import face_recognition; import flask; print('✓ Todas las librerias instaladas correctamente')"
echo.
pause
