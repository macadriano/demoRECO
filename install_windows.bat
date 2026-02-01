@echo off
echo ========================================
echo  Instalacion de Dependencias
echo ========================================
echo.

echo Actualizando pip...
python -m pip install --upgrade pip setuptools wheel

echo.
echo Instalando dependencias basicas...
pip install Flask opencv-python face-recognition imutils numpy Pillow

echo.
echo Intentando instalar dlib...
echo Si falla, se intentara con dlib-binary...
pip install dlib 2>nul
if errorlevel 1 (
    echo.
    echo dlib fallo, instalando dlib-binary en su lugar...
    pip install dlib-binary
)

echo.
echo ========================================
echo  Instalacion completada!
echo ========================================
echo.
echo Verificando instalacion...
python -c "import cv2; import face_recognition; import flask; import imutils; print('✓ Todas las librerias instaladas correctamente')"

pause
