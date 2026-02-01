"""
Módulo para manejo de base de datos SQLite
Almacena información de personas reconocidas
"""
import sqlite3
import os

DB_PATH = 'facial_recognition.db'

def get_db_connection():
    """Obtiene conexión a la base de datos"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Inicializa la base de datos y crea las tablas necesarias"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS persons (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL,
            greeting TEXT DEFAULT 'Hola',
            info TEXT DEFAULT '',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()

def get_all_persons():
    """Obtiene todas las personas de la base de datos"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT name, greeting, info FROM persons ORDER BY name')
    rows = cursor.fetchall()
    conn.close()
    
    return [{'name': row['name'], 'greeting': row['greeting'], 'info': row['info']} for row in rows]

def get_person_info(name):
    """Obtiene información de una persona específica"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT name, greeting, info FROM persons WHERE name = ?', (name,))
    row = cursor.fetchone()
    conn.close()
    
    if row:
        return {'name': row['name'], 'greeting': row['greeting'], 'info': row['info']}
    return None

def add_person_info(name, greeting='Hola', info=''):
    """Agrega información de una persona"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute(
            'INSERT INTO persons (name, greeting, info) VALUES (?, ?, ?)',
            (name, greeting or 'Hola', info or '')
        )
        conn.commit()
        return {'success': True, 'message': f'Información de {name} agregada correctamente'}
    except sqlite3.IntegrityError:
        return {'success': False, 'message': f'La persona {name} ya existe. Use actualizar en su lugar.'}
    except Exception as e:
        return {'success': False, 'message': str(e)}
    finally:
        conn.close()

def update_person_info(name, greeting=None, info=None):
    """Actualiza información de una persona"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        updates = []
        params = []
        
        if greeting is not None:
            updates.append('greeting = ?')
            params.append(greeting)
        
        if info is not None:
            updates.append('info = ?')
            params.append(info)
        
        if not updates:
            return {'success': False, 'message': 'No hay datos para actualizar'}
        
        updates.append('updated_at = CURRENT_TIMESTAMP')
        params.append(name)
        
        query = f'UPDATE persons SET {", ".join(updates)} WHERE name = ?'
        cursor.execute(query, params)
        
        if cursor.rowcount == 0:
            return {'success': False, 'message': f'La persona {name} no existe'}
        
        conn.commit()
        return {'success': True, 'message': f'Información de {name} actualizada correctamente'}
    except Exception as e:
        return {'success': False, 'message': str(e)}
    finally:
        conn.close()
