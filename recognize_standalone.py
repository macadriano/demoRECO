"""
Script standalone para reconocimiento facial
Se ejecuta como proceso separado para que OpenCV pueda mostrar ventanas
"""
import sys
import os

# Agregar el directorio actual al path para importar módulos
sys.path.insert(0, os.path.dirname(__file__))

from modules.recognizer import recognize_faces

def main():
    if len(sys.argv) < 2:
        print("Uso: python recognize_standalone.py <video_source>")
        sys.exit(1)
    
    video_source = int(sys.argv[1]) if sys.argv[1].isdigit() else sys.argv[1]
    
    print(f"[INFO] Iniciando reconocimiento facial desde fuente {video_source}...")
    print("[INFO] Presione 'q' para salir")
    
    result = recognize_faces(video_source)
    
    if result.get('success'):
        print("[SUCCESS] Reconocimiento finalizado")
    else:
        print(f"[ERROR] {result.get('message', 'Error desconocido')}")

if __name__ == '__main__':
    main()
