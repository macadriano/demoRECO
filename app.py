"""
Aplicación principal de reconocimiento facial
Interfaz web sencilla para captura, encoding y reconocimiento
"""
from flask import Flask, render_template, request, jsonify, redirect, url_for
import os
import sqlite3
from datetime import datetime
import subprocess
import sys

from modules.capture import capture_faces_from_video
from modules.encoder import generate_encodings
from modules.recognizer import recognize_faces
from modules.database import init_db, get_all_persons, add_person_info, get_person_info, update_person_info

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['UPLOAD_FOLDER'] = 'dataset'
app.config['ENCODINGS_FOLDER'] = 'encodings'
app.config['MODELS_FOLDER'] = 'models'

# Crear carpetas necesarias
for folder in [app.config['UPLOAD_FOLDER'], app.config['ENCODINGS_FOLDER'], app.config['MODELS_FOLDER']]:
    os.makedirs(folder, exist_ok=True)

# Inicializar base de datos
init_db()

@app.route('/')
def index():
    """Página principal"""
    return render_template('index.html')

@app.route('/capture')
def capture_page():
    """Página de captura de imágenes"""
    return render_template('capture.html')

@app.route('/api/capture', methods=['POST'])
def api_capture():
    """API para capturar imágenes desde video"""
    try:
        data = request.json
        person_name = data.get('name', '').strip()
        video_source = int(data.get('video_source', 0))
        num_images = int(data.get('num_images', 10))
        
        if not person_name:
            return jsonify({'success': False, 'message': 'El nombre es requerido'}), 400
        
        # Ejecutar captura en un proceso separado usando subprocess
        # Esto permite que OpenCV muestre la ventana correctamente en Windows
        script_path = os.path.join(os.path.dirname(__file__), 'capture_standalone.py')
        subprocess.Popen(
            [sys.executable, script_path, person_name, str(video_source), str(num_images)],
            creationflags=subprocess.CREATE_NEW_CONSOLE if sys.platform == 'win32' else 0
        )
        
        return jsonify({
            'success': True, 
            'message': f'Iniciando captura para {person_name}. Se abrirá una ventana con la cámara. Presiona "s" para guardar y "q" para salir.'
        })
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/encode')
def encode_page():
    """Página de generación de encodings"""
    return render_template('encode.html')

@app.route('/api/encode', methods=['POST'])
def api_encode():
    """API para generar encodings"""
    try:
        detection_method = request.json.get('detection_method', 'hog')
        result = generate_encodings(detection_method)
        return jsonify(result)
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/recognize')
def recognize_page():
    """Página de reconocimiento facial"""
    persons = get_all_persons()
    return render_template('recognize.html', persons=persons)

@app.route('/api/recognize/start', methods=['POST'])
def api_recognize_start():
    """API para iniciar reconocimiento"""
    try:
        video_source = int(request.json.get('video_source', 0))
        
        # Ejecutar reconocimiento en un proceso separado usando subprocess
        # Esto permite que OpenCV muestre la ventana correctamente en Windows
        script_path = os.path.join(os.path.dirname(__file__), 'recognize_standalone.py')
        subprocess.Popen(
            [sys.executable, script_path, str(video_source)],
            creationflags=subprocess.CREATE_NEW_CONSOLE if sys.platform == 'win32' else 0
        )
        
        return jsonify({
            'success': True,
            'message': 'Iniciando reconocimiento facial. Se abrirá una ventana con la cámara. Presiona "q" para salir.'
        })
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/persons', methods=['GET'])
def api_get_persons():
    """API para obtener todas las personas"""
    try:
        persons = get_all_persons()
        return jsonify({'success': True, 'persons': persons})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/persons', methods=['POST'])
def api_add_person():
    """API para agregar información de una persona"""
    try:
        data = request.json
        name = data.get('name', '').strip()
        greeting = data.get('greeting', '').strip()
        info = data.get('info', '').strip()
        
        if not name:
            return jsonify({'success': False, 'message': 'El nombre es requerido'}), 400
        
        result = add_person_info(name, greeting, info)
        return jsonify(result)
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/persons/<name>', methods=['PUT'])
def api_update_person(name):
    """API para actualizar información de una persona"""
    try:
        data = request.json
        greeting = data.get('greeting', '').strip()
        info = data.get('info', '').strip()
        
        result = update_person_info(name, greeting, info)
        return jsonify(result)
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
