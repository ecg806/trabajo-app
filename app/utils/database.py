import sqlite3
from datetime import datetime
import os

class Database:
    def __init__(self, db_path='data/database.db'):
        self.db_path = db_path
        self.init_database()
    
    def get_connection(self):
        """Crea una conexión a la base de datos"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn
    
    def init_database(self):
        """Inicializa la base de datos con las tablas necesarias"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Tabla de trabajadores (registros diarios)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS registros_trabajo (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                fecha TEXT NOT NULL,
                turno TEXT NOT NULL,
                trabajadores TEXT,
                actividades TEXT,
                observaciones TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Tabla de vehículos
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS vehiculos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                placa TEXT UNIQUE NOT NULL,
                marca TEXT,
                modelo TEXT,
                color TEXT,
                estado TEXT,
                ubicacion TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Tabla de visitas
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS visitas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                identificacion TEXT,
                empresa TEXT,
                motivo TEXT,
                contacto TEXT,
                fecha_hora TEXT NOT NULL,
                observaciones TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Tabla de guías
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS guias (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titulo TEXT NOT NULL,
                categoria TEXT,
                departamento TEXT,
                descripcion TEXT,
                archivo TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
    
    # Métodos para trabajadores
    def save_daily_record(self, data):
        """Guarda un registro diario de trabajo"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        for turno in ['mañana', 'tarde', 'noche']:
            cursor.execute('''
                INSERT INTO registros_trabajo 
                (fecha, turno, trabajadores, actividades, observaciones)
                VALUES (?, ?, ?, ?, ?)
            ''', (
                data['fecha'],
                turno,
                ','.join(data[turno]['trabajadores']),
                ','.join(data[turno]['actividades']),
                data[turno]['observaciones']
            ))
        
        conn.commit()
        conn.close()
        return True
    
    # Métodos para vehículos
    def add_vehicle(self, vehicle_data):
        """Agrega un vehículo"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO vehiculos (placa, marca, modelo, color, estado, ubicacion)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (
            vehicle_data['placa'],
            vehicle_data['marca'],
            vehicle_data['modelo'],
            vehicle_data['color'],
            vehicle_data['estado'],
            vehicle_data['ubicacion']
        ))
        
        conn.commit()
        conn.close()
        return True
    
    def get_vehicles(self):
        """Obtiene todos los vehículos"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM vehiculos ORDER BY created_at DESC')
        vehicles = cursor.fetchall()
        
        conn.close()
        return [dict(vehicle) for vehicle in vehicles]
    
    def delete_vehicle(self, vehicle_id):
        """Elimina un vehículo"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('DELETE FROM vehiculos WHERE id = ?', (vehicle_id,))
        
        conn.commit()
        conn.close()
        return True
    
    # Métodos para visitas
    def add_visit(self, visit_data):
        """Agrega una visita"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO visitas 
            (nombre, identificacion, empresa, motivo, contacto, fecha_hora, observaciones)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (
            visit_data['nombre'],
            visit_data['identificacion'],
            visit_data['empresa'],
            visit_data['motivo'],
            visit_data['contacto'],
            visit_data['fecha_hora'],
            visit_data['observaciones']
        ))
        
        conn.commit()
        conn.close()
        return True
    
    def get_visits(self):
        """Obtiene todas las visitas"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM visitas ORDER BY fecha_hora DESC')
        visits = cursor.fetchall()
        
        conn.close()
        return [dict(visit) for visit in visits]
    
    def get_visits_by_date(self, date_str):
        """Obtiene visitas por fecha"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM visitas 
            WHERE DATE(fecha_hora) = ?
            ORDER BY fecha_hora DESC
        ''', (date_str,))
        
        visits = cursor.fetchall()
        conn.close()
        return [dict(visit) for visit in visits]
    
    def delete_visit(self, visit_name):
        """Elimina una visita"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('DELETE FROM visitas WHERE nombre = ?', (visit_name,))
        
        conn.commit()
        conn.close()
        return True
    
    # Métodos para guías
    def add_guide(self, guide_data):
        """Agrega una guía"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO guias (titulo, categoria, departamento, descripcion, archivo)
            VALUES (?, ?, ?, ?, ?)
        ''', (
            guide_data['titulo'],
            guide_data['categoria'],
            guide_data['departamento'],
            guide_data['descripcion'],
            guide_data['archivo']
        ))
        
        conn.commit()
        conn.close()
        return True
    
    def get_guides(self):
        """Obtiene todas las guías"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM guias ORDER BY titulo')
        guides = cursor.fetchall()
        
        conn.close()
        return [dict(guide) for guide in guides]
    
    def delete_guide(self, guide_title):
        """Elimina una guía"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('DELETE FROM guias WHERE titulo = ?', (guide_title,))
        
        conn.commit()
        conn.close()
        return True