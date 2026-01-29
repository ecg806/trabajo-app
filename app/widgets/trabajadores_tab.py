from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QTabWidget,
    QGroupBox, QLabel, QLineEdit, QTextEdit,
    QPushButton, QComboBox, QTableWidget, QTableWidgetItem,
    QDateEdit, QSpinBox, QFormLayout, QGridLayout,
    QMessageBox, QCheckBox, QScrollArea
)
from PyQt6.QtCore import Qt, QDate
from app.utils.database import Database
import datetime

class TrabajadoresTab(QWidget):
    def __init__(self, db):
        super().__init__()
        self.db = db
        self.init_ui()
        
    def init_ui(self):
        layout = QVBoxLayout(self)
        
        # Fecha y título
        header_layout = QHBoxLayout()
        self.date_edit = QDateEdit()
        self.date_edit.setDate(QDate.currentDate())
        self.date_edit.setCalendarPopup(True)
        self.date_edit.setDisplayFormat("dd/MM/yyyy")
        
        header_layout.addWidget(QLabel("Fecha:"))
        header_layout.addWidget(self.date_edit)
        header_layout.addStretch()
        
        layout.addLayout(header_layout)
        
        # Crear pestañas para los turnos
        self.turn_tabs = QTabWidget()
        
        # Pestaña Mañana
        self.morning_tab = self.create_turn_tab("Mañana")
        self.turn_tabs.addTab(self.morning_tab, "☀️ Mañana")
        
        # Pestaña Tarde
        self.afternoon_tab = self.create_turn_tab("Tarde")
        self.turn_tabs.addTab(self.afternoon_tab, "🌞 Tarde")
        
        # Pestaña Noche
        self.night_tab = self.create_turn_tab("Noche")
        self.turn_tabs.addTab(self.night_tab, "🌙 Noche")
        
        layout.addWidget(self.turn_tabs)
        
        # Botón para generar PDF
        btn_generate = QPushButton("📄 Generar PDF del Día")
        btn_generate.clicked.connect(self.generate_pdf)
        btn_generate.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                font-weight: bold;
                padding: 10px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
        """)
        
        layout.addWidget(btn_generate)
        
    def create_turn_tab(self, turn_name):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        # Grupo para trabajadores
        workers_group = QGroupBox("Trabajadores")
        workers_layout = QGridLayout()
        
        # Campos para números de trabajadores (ejemplo: hasta 10 trabajadores)
        self.worker_fields = []
        for i in range(10):
            row = i // 5
            col = (i % 5) * 2
            label = QLabel(f"Trabajador {i+1}:")
            field = QLineEdit()
            field.setPlaceholderText("ID o número")
            workers_layout.addWidget(label, row, col)
            workers_layout.addWidget(field, row, col + 1)
            self.worker_fields.append((turn_name, field))
        
        workers_group.setLayout(workers_layout)
        layout.addWidget(workers_group)
        
        # Actividades preestablecidas
        activities_group = QGroupBox("Actividades/Visitas")
        activities_layout = QVBoxLayout()
        
        # Lista de actividades predefinidas
        predefined_activities = [
            "Reunión de coordinación",
            "Mantenimiento preventivo",
            "Inspección de seguridad",
            "Visita de proveedores",
            "Capacitación del personal",
            "Limpieza general",
            "Control de inventario",
            "Visita de clientes",
            "Reparación de equipos",
            "Auditoría interna"
        ]
        
        # Checkboxes para actividades rápidas
        self.activity_checks = []
        for activity in predefined_activities:
            check = QCheckBox(activity)
            check.turn = turn_name
            activities_layout.addWidget(check)
            self.activity_checks.append(check)
        
        # Campo para actividades personalizadas
        custom_layout = QHBoxLayout()
        custom_layout.addWidget(QLabel("Otras actividades:"))
        self.custom_activity = QTextEdit()
        self.custom_activity.setMaximumHeight(100)
        self.custom_activity.setPlaceholderText("Describe otras actividades realizadas...")
        activities_layout.addWidget(self.custom_activity)
        
        activities_group.setLayout(activities_layout)
        layout.addWidget(activities_group)
        
        # Observaciones
        notes_group = QGroupBox("Observaciones del Turno")
        notes_layout = QVBoxLayout()
        self.notes_field = QTextEdit()
        self.notes_field.setPlaceholderText("Observaciones importantes del turno...")
        notes_layout.addWidget(self.notes_field)
        notes_group.setLayout(notes_layout)
        
        layout.addWidget(notes_group)
        layout.addStretch()
        
        return widget
    
    def get_turn_data(self, turn_name):
        """Obtiene los datos de un turno específico"""
        data = {
            'trabajadores': [],
            'actividades': [],
            'observaciones': ''
        }
        
        # Obtener trabajadores
        for turn, field in self.worker_fields:
            if turn == turn_name and field.text().strip():
                data['trabajadores'].append(field.text().strip())
        
        # Obtener actividades seleccionadas
        for check in self.activity_checks:
            if hasattr(check, 'turn') and check.turn == turn_name and check.isChecked():
                data['actividades'].append(check.text())
        
        # Agregar actividades personalizadas
        custom_text = self.custom_activity.toPlainText().strip()
        if custom_text:
            data['actividades'].append(f"Otras: {custom_text}")
        
        return data
    
    def generate_pdf(self):
        try:
            from app.utils.helpers import PDFGenerator
            
            date = self.date_edit.date().toString("dd-MM-yyyy")
            
            # Recolectar datos de todos los turnos
            data = {
                'fecha': date,
                'mañana': self.get_turn_data("Mañana"),
                'tarde': self.get_turn_data("Tarde"),
                'noche': self.get_turn_data("Noche")
            }
            
            # Generar PDF
            generator = PDFGenerator()
            filename = generator.generate_daily_report(data)
            
            QMessageBox.information(
                self, "PDF Generado",
                f"PDF creado exitosamente:\n{filename}"
            )
            
            # Guardar en base de datos
            self.save_to_database(data)
            
        except Exception as e:
            QMessageBox.critical(
                self, "Error",
                f"No se pudo generar el PDF:\n{str(e)}"
            )
    
    def save_to_database(self, data):
        """Guarda los datos en la base de datos"""
        try:
            # Esta función se implementará en database.py
            pass
        except Exception as e:
            print(f"Error al guardar en BD: {e}")
    
    def clear_fields(self):
        """Limpia todos los campos"""
        for _, field in self.worker_fields:
            field.clear()
        
        for check in self.activity_checks:
            check.setChecked(False)
        
        self.custom_activity.clear()
        self.notes_field.clear()
        self.date_edit.setDate(QDate.currentDate())