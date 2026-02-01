"""
Módulo para captura de imágenes desde video
Basado en captura_foto.py
"""
import cv2
import os
import imutils

def capture_faces_from_video(person_name, video_source=0, num_images=10):
    """
    Captura imágenes de caras desde un video
    
    Args:
        person_name: Nombre de la persona (se usará como nombre de carpeta)
        video_source: Fuente de video (0 para webcam, o ruta a archivo de video)
        num_images: Número de imágenes a capturar
    
    Returns:
        dict: Resultado de la operación
    """
    try:
        # Crear carpeta para la persona
        person_folder = os.path.join('dataset', person_name)
        os.makedirs(person_folder, exist_ok=True)
        
        # Inicializar captura de video
        if isinstance(video_source, str):
            cap = cv2.VideoCapture(video_source)
        else:
            cap = cv2.VideoCapture(video_source)
        
        if not cap.isOpened():
            return {'success': False, 'message': f'No se pudo abrir la fuente de video {video_source}'}
        
        # Cargar clasificador de caras
        face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        
        count = 0
        saved_count = 0
        
        # Crear ventana antes de mostrar (importante en Windows)
        cv2.namedWindow('Captura de Imágenes', cv2.WINDOW_NORMAL)
        cv2.resizeWindow('Captura de Imágenes', 800, 600)
        
        print(f"[INFO] Capturando {num_images} imágenes para {person_name}...")
        print("[INFO] Presione 's' para guardar, 'q' para salir")
        print("[INFO] Asegúrate de que la ventana de la cámara esté en primer plano")
        
        while saved_count < num_images:
            ret, frame = cap.read()
            
            if not ret:
                break
            
            frame = cv2.flip(frame, 1)
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            aux_frame = frame.copy()
            
            # Detectar caras
            faces = face_cascade.detectMultiScale(gray, 1.3, 5)
            
            # Dibujar rectángulos alrededor de las caras
            for (x, y, w, h) in faces:
                p1 = (x - 50, y - 50)
                p2 = (x + w + 50, y + h + 50)
                cv2.rectangle(frame, p1, p2, (128, 0, 255), 2)
            
            # Mostrar instrucciones
            cv2.rectangle(frame, (10, 5), (500, 25), (255, 255, 255), -1)
            cv2.putText(frame, f'Presione s para guardar ({saved_count}/{num_images})', 
                       (10, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (128, 0, 255), 2)
            
            cv2.imshow('Captura de Imágenes', frame)
            
            key = cv2.waitKey(1) & 0xFF
            
            if key == ord('q'):
                break
            elif key == ord('s') and len(faces) > 0:
                # Guardar imagen cuando se detecta una cara y se presiona 's'
                for (x, y, w, h) in faces:
                    rostro = aux_frame[y-50:y+h+50, x-50:x+w+50]
                    rostro = cv2.resize(rostro, (150, 150), interpolation=cv2.INTER_CUBIC)
                    
                    image_path = os.path.join(person_folder, f'{person_name}_{saved_count:04d}.jpg')
                    cv2.imwrite(image_path, frame)
                    saved_count += 1
                    print(f"[INFO] Imagen guardada: {image_path}")
                    break
        
        cap.release()
        cv2.destroyAllWindows()
        
        if saved_count > 0:
            return {
                'success': True,
                'message': f'Se capturaron {saved_count} imágenes para {person_name}',
                'count': saved_count,
                'folder': person_folder
            }
        else:
            return {'success': False, 'message': 'No se capturaron imágenes'}
            
    except Exception as e:
        return {'success': False, 'message': f'Error durante la captura: {str(e)}'}
