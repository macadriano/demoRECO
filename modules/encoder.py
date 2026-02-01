"""
Módulo para generar encodings faciales y crear archivo pickle
Basado en encode_faces.py
"""
import face_recognition
import cv2
import pickle
import os
from imutils import paths

def generate_encodings(detection_method='hog', dataset_path='dataset', output_path='encodings/encodings.pickle'):
    """
    Genera encodings faciales a partir de imágenes en el dataset
    
    Args:
        detection_method: 'hog' (más rápido) o 'cnn' (más preciso)
        dataset_path: Ruta al directorio con las imágenes
        output_path: Ruta donde guardar el archivo pickle
    
    Returns:
        dict: Resultado de la operación
    """
    try:
        # Verificar que existe el dataset
        if not os.path.exists(dataset_path):
            return {'success': False, 'message': f'El directorio {dataset_path} no existe'}
        
        # Obtener todas las rutas de imágenes
        image_paths = list(paths.list_images(dataset_path))
        
        if len(image_paths) == 0:
            return {'success': False, 'message': f'No se encontraron imágenes en {dataset_path}'}
        
        print(f"[INFO] Procesando {len(image_paths)} imágenes...")
        
        known_encodings = []
        known_names = []
        
        # Procesar cada imagen
        for (i, image_path) in enumerate(image_paths):
            print(f"[INFO] Procesando imagen {i + 1}/{len(image_paths)}: {image_path}")
            
            # Extraer el nombre de la persona del path (nombre de la carpeta)
            name = image_path.split(os.path.sep)[-2]
            
            # Cargar imagen
            image = cv2.imread(image_path)
            if image is None:
                print(f"[WARNING] No se pudo cargar la imagen: {image_path}")
                continue
            
            # Convertir BGR a RGB
            rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            
            # Detectar ubicaciones de caras
            boxes = face_recognition.face_locations(rgb, model=detection_method)
            
            # Generar encodings
            encodings = face_recognition.face_encodings(rgb, boxes)
            
            # Agregar encodings y nombres
            for encoding in encodings:
                known_encodings.append(encoding)
                known_names.append(name)
        
        if len(known_encodings) == 0:
            return {'success': False, 'message': 'No se encontraron caras en las imágenes'}
        
        # Crear directorio de salida si no existe
        output_dir = os.path.dirname(output_path)
        if output_dir and not os.path.exists(output_dir):
            os.makedirs(output_dir, exist_ok=True)
        
        # Serializar encodings
        print(f"[INFO] Serializando {len(known_encodings)} encodings...")
        data = {"encodings": known_encodings, "names": known_names}
        
        with open(output_path, "wb") as f:
            f.write(pickle.dumps(data))
        
        # Contar personas únicas
        unique_names = set(known_names)
        
        return {
            'success': True,
            'message': f'Se generaron {len(known_encodings)} encodings para {len(unique_names)} persona(s)',
            'encodings_count': len(known_encodings),
            'persons_count': len(unique_names),
            'output_path': output_path,
            'persons': list(unique_names)
        }
        
    except Exception as e:
        return {'success': False, 'message': f'Error al generar encodings: {str(e)}'}
