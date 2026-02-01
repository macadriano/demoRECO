"""
Módulo para reconocimiento facial en tiempo real
Basado en main.py pero simplificado y mejorado
"""
import cv2
import face_recognition
import pickle
import os
import imutils
import time
import threading
import tempfile
from io import BytesIO
from modules.database import get_person_info

# Intentar importar librerías de audio
AUDIO_AVAILABLE = False
AUDIO_METHOD = None

try:
    from gtts import gTTS
    AUDIO_AVAILABLE = True
    # Intentar usar pydub primero
    try:
        from pydub import AudioSegment
        from pydub.playback import play
        AUDIO_METHOD = 'pydub'
    except ImportError:
        # Si pydub no está disponible, intentar playsound
        try:
            from playsound import playsound
            import tempfile
            AUDIO_METHOD = 'playsound'
        except ImportError:
            # Si playsound tampoco está, usar pyttsx3 (texto a voz offline)
            try:
                import pyttsx3
                AUDIO_METHOD = 'pyttsx3'
            except ImportError:
                AUDIO_AVAILABLE = False
                print("[WARNING] gTTS está instalado pero no hay reproductor de audio.")
                print("[INFO] Instala uno de estos: pip install pydub (requiere ffmpeg) o pip install playsound o pip install pyttsx3")
except ImportError:
    AUDIO_AVAILABLE = False
    print("[WARNING] gTTS no está instalado. El audio no funcionará.")
    print("[INFO] Instala con: pip install gtts")

# Variable global para el modelo cargado
_loaded_data = None
_encodings_path = 'encodings/encodings.pickle'

# Diccionario para rastrear el último tiempo de saludo por persona
_last_greeting_time = {}
GREETING_COOLDOWN = 20  # Segundos de cooldown entre saludos

def load_encodings():
    """Carga los encodings desde el archivo pickle"""
    global _loaded_data
    
    if _loaded_data is None:
        if not os.path.exists(_encodings_path):
            return None
        
        try:
            with open(_encodings_path, "rb") as f:
                _loaded_data = pickle.loads(f.read())
            print(f"[INFO] Encodings cargados: {len(_loaded_data['encodings'])} caras")
            return _loaded_data
        except Exception as e:
            print(f"[ERROR] Error al cargar encodings: {e}")
            return None
    
    return _loaded_data

def play_greeting_audio(greeting_text, person_name):
    """
    Reproduce el saludo en audio usando gTTS
    Se ejecuta en un hilo separado para no bloquear el reconocimiento
    """
    if not AUDIO_AVAILABLE:
        print(f"[AUDIO] Audio no disponible. Saludo: {greeting_text}")
        return
    
    def _play_audio():
        try:
            print(f"[AUDIO] Iniciando generación de audio para: '{greeting_text}'")
            if AUDIO_METHOD == 'pydub':
                # Método 1: Usar pydub (requiere ffmpeg)
                print("[AUDIO] Generando audio con gTTS...")
                tts = gTTS(text=greeting_text, lang='es', slow=False)
                fp = BytesIO()
                tts.write_to_fp(fp)
                fp.seek(0)
                print("[AUDIO] Cargando audio en pydub...")
                audio = AudioSegment.from_file(fp, format="mp3")
                print("[AUDIO] Reproduciendo audio...")
                play(audio)
                print(f"[AUDIO] ✓ Saludo reproducido con pydub: {greeting_text}")
                
            elif AUDIO_METHOD == 'playsound':
                # Método 2: Usar playsound (más simple, no requiere ffmpeg)
                tts = gTTS(text=greeting_text, lang='es', slow=False)
                with tempfile.NamedTemporaryFile(delete=False, suffix='.mp3') as tmp_file:
                    tts.save(tmp_file.name)
                    tmp_path = tmp_file.name
                
                from playsound import playsound
                playsound(tmp_path)
                os.unlink(tmp_path)  # Eliminar archivo temporal
                print(f"[AUDIO] Saludo reproducido con playsound: {greeting_text}")
                
            elif AUDIO_METHOD == 'pyttsx3':
                # Método 3: Usar pyttsx3 (offline, no requiere internet)
                import pyttsx3
                engine = pyttsx3.init()
                # Configurar voz en español si está disponible
                voices = engine.getProperty('voices')
                for voice in voices:
                    if 'spanish' in voice.name.lower() or 'español' in voice.name.lower():
                        engine.setProperty('voice', voice.id)
                        break
                engine.setProperty('rate', 150)  # Velocidad de habla
                engine.say(greeting_text)
                engine.runAndWait()
                print(f"[AUDIO] Saludo reproducido con pyttsx3: {greeting_text}")
            else:
                print(f"[ERROR] Método de audio no disponible. Saludo: {greeting_text}")
                
        except Exception as e:
            print(f"[ERROR] Error al reproducir audio: {e}")
            import traceback
            traceback.print_exc()
    
    # Ejecutar en hilo separado para no bloquear el reconocimiento
    audio_thread = threading.Thread(target=_play_audio, daemon=True)
    audio_thread.start()

def should_play_greeting(person_name):
    """
    Verifica si se debe reproducir el saludo basado en el cooldown de 20 segundos
    """
    global _last_greeting_time
    
    current_time = time.time()
    
    # Si nunca se ha saludado a esta persona o han pasado más de 20 segundos
    if person_name not in _last_greeting_time:
        _last_greeting_time[person_name] = current_time
        return True
    
    time_since_last = current_time - _last_greeting_time[person_name]
    
    if time_since_last >= GREETING_COOLDOWN:
        _last_greeting_time[person_name] = current_time
        return True
    
    return False

def recognize_faces(video_source=0, tolerance=0.5):
    """
    Reconoce caras en tiempo real desde video
    
    Args:
        video_source: Fuente de video (0 para webcam, o ruta a archivo)
        tolerance: Tolerancia para el reconocimiento (menor = más estricto)
    
    Returns:
        dict: Resultado de la operación
    """
    try:
        # Cargar encodings
        data = load_encodings()
        if data is None:
            return {'success': False, 'message': 'No se encontró el archivo de encodings. Genere los encodings primero.'}
        
        # Inicializar video
        if isinstance(video_source, str):
            video = cv2.VideoCapture(video_source)
        else:
            video = cv2.VideoCapture(video_source)
        
        if not video.isOpened():
            return {'success': False, 'message': f'No se pudo abrir la fuente de video {video_source}'}
        
        # Cargar detector de caras
        detector = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        
        # Crear ventana antes de mostrar (importante en Windows)
        cv2.namedWindow('Reconocimiento Facial', cv2.WINDOW_NORMAL)
        cv2.resizeWindow('Reconocimiento Facial', 800, 600)
        
        # Variable para evitar múltiples reconocimientos de la misma persona
        last_recognized = None
        
        # Limpiar el diccionario de tiempos de saludo al iniciar
        global _last_greeting_time
        _last_greeting_time = {}
        
        print("[INFO] Iniciando reconocimiento facial. Presione 'q' para salir.")
        print("[INFO] Asegúrate de que la ventana de reconocimiento esté en primer plano")
        if AUDIO_AVAILABLE:
            print(f"[INFO] Audio habilitado. Cooldown entre saludos: {GREETING_COOLDOWN} segundos")
        else:
            print("[INFO] Audio deshabilitado. Instala gtts y pydub para habilitarlo.")
        
        while True:
            success, image = video.read()
            
            if not success:
                break
            
            # Redimensionar para mejor rendimiento
            image = imutils.resize(image, width=800)
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            
            # Detectar caras con el detector de cascada
            faces = detector.detectMultiScale(
                gray, 
                scaleFactor=1.1, 
                minNeighbors=6, 
                minSize=(30, 30), 
                flags=cv2.CASCADE_SCALE_IMAGE
            )
            
            # Convertir formato de caras para face_recognition
            boxes = [(y, x + w, y + h, x) for (x, y, w, h) in faces]
            
            # Generar encodings de las caras detectadas
            encodings = face_recognition.face_encodings(image, boxes)
            names = []
            
            # Comparar con encodings conocidos
            for encoding in encodings:
                matches = face_recognition.compare_faces(
                    data["encodings"], 
                    encoding, 
                    tolerance=tolerance
                )
                name = "Desconocido"
                color = (0, 0, 255)  # Rojo para desconocidos
                
                if True in matches:
                    # Encontrar el mejor match
                    matched_idxs = [i for (i, b) in enumerate(matches) if b]
                    counts = {}
                    
                    for i in matched_idxs:
                        name = data["names"][i]
                        counts[name] = counts.get(name, 0) + 1
                    
                    name = max(counts, key=counts.get)
                    color = (0, 255, 0)  # Verde para conocidos
                
                names.append(name)
            
            # Dibujar rectángulos y nombres
            for ((x, y, w, h), name) in zip(faces, names):
                # Dibujar rectángulo
                cv2.rectangle(image, (x, y), (x + w, y + h), color, 2)
                
                # Obtener información de la persona
                if name != "Desconocido":
                    person_info = get_person_info(name)
                    greeting = person_info['greeting'] if person_info else 'Hola'
                    info = person_info['info'] if person_info else ''
                    
                    # Mostrar nombre y saludo
                    label = f"{name}: {greeting}"
                    if info:
                        label += f" - {info}"
                    
                    # Fondo para el texto
                    (text_width, text_height), baseline = cv2.getTextSize(
                        label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2
                    )
                    cv2.rectangle(
                        image, 
                        (x, y - text_height - 10), 
                        (x + text_width, y), 
                        color, 
                        -1
                    )
                    cv2.putText(
                        image, 
                        label, 
                        (x, y - 5), 
                        cv2.FONT_HERSHEY_SIMPLEX, 
                        0.6, 
                        (255, 255, 255), 
                        2
                    )
                    
                    # Reproducir saludo con audio (solo una vez y con cooldown de 20 segundos)
                    if name != last_recognized:
                        print(f"[RECONOCIDO] {name}: {greeting}")
                        if info:
                            print(f"[INFO] {info}")
                        last_recognized = name
                        
                        # Reproducir audio si está disponible y ha pasado el cooldown
                        if AUDIO_AVAILABLE:
                            if should_play_greeting(name):
                                print(f"[AUDIO] Iniciando reproducción para {name}: '{greeting}' (método: {AUDIO_METHOD})")
                                play_greeting_audio(greeting, name)
                            else:
                                time_since = time.time() - _last_greeting_time.get(name, 0)
                                print(f"[AUDIO] Cooldown activo para {name}. Tiempo restante: {GREETING_COOLDOWN - time_since:.1f}s")
                        else:
                            print(f"[AUDIO] Audio no disponible para {name}")
                else:
                    # Persona desconocida
                    label = "No te conozco"
                    (text_width, text_height), baseline = cv2.getTextSize(
                        label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2
                    )
                    cv2.rectangle(
                        image, 
                        (x, y - text_height - 10), 
                        (x + text_width, y), 
                        color, 
                        -1
                    )
                    cv2.putText(
                        image, 
                        label, 
                        (x, y - 5), 
                        cv2.FONT_HERSHEY_SIMPLEX, 
                        0.6, 
                        (255, 255, 255), 
                        2
                    )
            
            # Resetear last_recognized si no hay caras reconocidas
            if len(names) == 0 or all(n == "Desconocido" for n in names):
                last_recognized = None
            
            # Mostrar imagen
            cv2.imshow('Reconocimiento Facial', image)
            
            # Salir con 'q'
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        
        video.release()
        cv2.destroyAllWindows()
        
        return {'success': True, 'message': 'Reconocimiento finalizado'}
        
    except Exception as e:
        return {'success': False, 'message': f'Error durante el reconocimiento: {str(e)}'}
