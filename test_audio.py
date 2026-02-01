"""
Script de prueba para verificar que el audio funciona
"""
import sys
sys.path.insert(0, '.')

from modules.recognizer import AUDIO_AVAILABLE, AUDIO_METHOD, play_greeting_audio
import time

print("=" * 50)
print("PRUEBA DE AUDIO")
print("=" * 50)
print(f"AUDIO_AVAILABLE: {AUDIO_AVAILABLE}")
print(f"AUDIO_METHOD: {AUDIO_METHOD}")
print()

if not AUDIO_AVAILABLE:
    print("❌ Audio no disponible. Instala las dependencias:")
    print("   pip install gtts pydub")
    sys.exit(1)

print("Probando reproducción de audio...")
print("Deberías escuchar: 'Hola, esta es una prueba de audio'")
print()

try:
    play_greeting_audio("Hola, esta es una prueba de audio", "Test")
    print("\nEsperando a que termine la reproducción...")
    time.sleep(5)  # Dar tiempo para que el audio se reproduzca
    print("\n✓ Prueba completada")
except Exception as e:
    print(f"\n❌ Error: {e}")
    import traceback
    traceback.print_exc()
