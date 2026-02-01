# Instalación de Dependencias de Audio

Para que el sistema pueda saludar con audio cuando reconoce a una persona, necesitas instalar las librerías de audio.

## Instalación Rápida

Ejecuta este comando:

```powershell
pip install gtts pydub
```

## Verificación

Para verificar que todo está instalado correctamente:

```powershell
python -c "from gtts import gTTS; from pydub.playback import play; print('✓ Audio instalado correctamente')"
```

## Funcionalidad

Una vez instalado:

- ✅ El sistema saludará con audio cuando reconozca a una persona
- ✅ El saludo será el texto personalizado que configuraste para cada persona
- ✅ El saludo solo se reproducirá **una vez** cuando se reconoce a la persona
- ✅ No se repetirá el saludo durante **20 segundos** (cooldown)
- ✅ Después de 20 segundos, si la persona vuelve a ser reconocida, se reproducirá el saludo nuevamente

## Nota

- El audio se genera usando Google Text-to-Speech (gTTS)
- Requiere conexión a Internet para generar el audio
- El audio se reproduce en un hilo separado para no bloquear el reconocimiento visual

## Si no instalas las librerías

El sistema funcionará normalmente, pero sin audio. Verás un mensaje de advertencia al iniciar el reconocimiento indicando que el audio está deshabilitado.
