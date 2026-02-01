@echo off
echo ========================================
echo  Instalacion de Dependencias
echo ========================================
echo.
echo Paso 1: Actualizando pip, setuptools y wheel...
python -m pip install --upgrade pip setuptools wheel
echo.
echo Paso 2: Instalando dependencias principales...
pip install Flask opencv-python face-recognition imutils numpy Pillow
echo.
echo Paso 3: Instalando dlib-binary (recomendado para Python 3.12)...
pip install dlib-binary
echo.
echo Paso 4: Verificando instalacion...
python -c "import cv2; import face_recognition; import flask; print('✓ Instalacion completada correctamente!')"
echo.
echo ========================================
echo  Instalacion finalizada!
echo ========================================
pause
