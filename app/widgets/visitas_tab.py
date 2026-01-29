from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGroupBox,
    QLabel, QLineEdit, QPushButton, QTableWidget,
    QTableWidgetItem, QComboBox, QDateTimeEdit,
    QMessageBox, QFormLayout, QHeaderView, QDateEdit,
    QSplitter
)
from PyQt6.QtCore import Qt, QDateTime

class VisitasTab(QWidget):
    def __init__(self, db):
        super().__init__()
        self.db = db
        self.init_ui()
        self.load_visits()
        
    def init_ui(self):
        layout = QVBoxLayout(self)
        
        splitter = QSplitter(Qt.Orientation.Horizontal)
        
        # Panel izquierdo: Registro de visitas
        left_panel = QWidget()
        left_layout = QVBoxLayout(left_panel)
        
        form_group = QGroupBox("Registrar Nueva Visita")
        form_layout = QFormLayout()
        
        self.visitor_name = QLineEdit()
        self.visitor_name.setPlaceholderText("Nombre completo")
        form_layout.addRow("Visitante:", self.visitor_name)
        
        self.visitor_id = QLineEdit()
        self.visitor_id.setPlaceholderText("DNI o identificación")
        form_layout.addRow("Identificación:", self.visitor_id)
        
        self.company_input = QLineEdit()
        self.company_input.setPlaceholderText("Empresa o institución")
        form_layout.addRow("Empresa:", self.company_input)
        
        self.reason_combo = QComboBox()
        self.reason_combo.addItems([
            "Reunión de trabajo",
            "Entrega de materiales",
            "Visita técnica",
            "Inspección",
            "Capacitación",
            "Otro"
        ])
        form_layout.addRow("Motivo:", self.reason_combo)
        
        self.contact_input = QLineEdit()
        self.contact_input.setPlaceholderText("Persona a visitar")
        form_layout.addRow("Contacto interno:", self.contact_input)
        
        self.datetime_input = QDateTimeEdit()
        self.datetime_input.setDateTime(QDateTime.currentDateTime())
        self.datetime_input.setDisplayFormat("dd/MM/yyyy HH:mm")
        form_layout.addRow("Fecha y hora:", self.datetime_input)
        
        self.notes_input = QLineEdit()
        self.notes_input.setPlaceholderText("Observaciones adicionales")
        form_layout.addRow("Observaciones:", self.notes_input)
        
        btn_layout = QHBoxLayout()
        self.btn_register = QPushButton("📝 Registrar Visita")
        self.btn_register.clicked.connect(self.register_visit)
        self.btn_clear_visit = QPushButton("Limpiar")
        self.btn_clear_visit.clicked.connect(self.clear_visit_form)
        
        btn_layout.addWidget(self.btn_register)
        btn_layout.addWidget(self.btn_clear_visit)
        form_layout.addRow("", btn_layout)
        
        form_group.setLayout(form_layout)
        left_layout.addWidget(form_group)
        
        # Filtros
        filter_group = QGroupBox("Filtrar Visitas")
        filter_layout = QHBoxLayout()
        
        self.filter_date = QDateEdit()
        self.filter_date.setDate(QDateTime.currentDateTime().date())
        self.filter_date.setDisplayFormat("dd/MM/yyyy")
        
        filter_layout.addWidget(QLabel("Fecha:"))
        filter_layout.addWidget(self.filter_date)
        
        self.btn_filter = QPushButton("🔍 Filtrar")
        self.btn_filter.clicked.connect(self.filter_visits)
        self.btn_clear_filter = QPushButton("Mostrar Todas")
        self.btn_clear_filter.clicked.connect(self.load_visits)
        
        filter_layout.addWidget(self.btn_filter)
        filter_layout.addWidget(self.btn_clear_filter)
        filter_layout.addStretch()
        
        filter_group.setLayout(filter_layout)
        left_layout.addWidget(filter_group)
        
        left_layout.addStretch()
        
        # Panel derecho: Lista de visitas
        right_panel = QWidget()
        right_layout = QVBoxLayout(right_panel)
        
        right_layout.addWidget(QLabel("📋 Historial de Visitas:"))
        
        self.visits_table = QTableWidget()
        self.visits_table.setColumnCount(7)
        self.visits_table.setHorizontalHeaderLabels([
            "Fecha", "Hora", "Visitante", "Identificación", "Empresa", "Motivo", "Contacto"
        ])
        self.visits_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        
        right_layout.addWidget(self.visits_table)
        
        # Botones de acción
        action_layout = QHBoxLayout()
        self.btn_export_visits = QPushButton("📊 Exportar Reporte")
        self.btn_delete_visit = QPushButton("🗑️ Eliminar Seleccionada")
        self.btn_delete_visit.clicked.connect(self.delete_visit)
        
        action_layout.addWidget(self.btn_export_visits)
        action_layout.addWidget(self.btn_delete_visit)
        action_layout.addStretch()
        
        right_layout.addLayout(action_layout)
        
        # Configurar splitter
        splitter.addWidget(left_panel)
        splitter.addWidget(right_panel)
        splitter.setSizes([400, 600])
        
        layout.addWidget(splitter)
    
    def register_visit(self):
        """Registra una nueva visita"""
        if not self.visitor_name.text().strip():
            QMessageBox.warning(self, "Advertencia", "El nombre del visitante es obligatorio")
            return
            
        visit_data = {
            'nombre': self.visitor_name.text().strip(),
            'identificacion': self.visitor_id.text().strip(),
            'empresa': self.company_input.text().strip(),
            'motivo': self.reason_combo.currentText(),
            'contacto': self.contact_input.text().strip(),
            'fecha_hora': self.datetime_input.dateTime().toString("yyyy-MM-dd HH:mm:ss"),
            'observaciones': self.notes_input.text().strip()
        }
        
        try:
            success = self.db.add_visit(visit_data)
            if success:
                QMessageBox.information(self, "Éxito", "Visita registrada correctamente")
                self.clear_visit_form()
                self.load_visits()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"No se pudo registrar la visita:\n{str(e)}")
    
    def load_visits(self):
        """Carga todas las visitas"""
        try:
            visits = self.db.get_visits()
            self.populate_table(visits)
        except Exception as e:
            QMessageBox.critical(self, "Error", f"No se pudieron cargar las visitas:\n{str(e)}")
    
    def filter_visits(self):
        """Filtra visitas por fecha"""
        try:
            date_str = self.filter_date.date().toString("yyyy-MM-dd")
            visits = self.db.get_visits_by_date(date_str)
            self.populate_table(visits)
        except Exception as e:
            QMessageBox.critical(self, "Error", f"No se pudieron filtrar las visitas:\n{str(e)}")
    
    def populate_table(self, visits):
        """Llena la tabla con las visitas"""
        self.visits_table.setRowCount(len(visits))
        
        for row, visit in enumerate(visits):
            # Separar fecha y hora
            fecha_hora = visit['fecha_hora'].split(' ')
            fecha = fecha_hora[0] if len(fecha_hora) > 0 else ''
            hora = fecha_hora[1] if len(fecha_hora) > 1 else ''
            
            data = [
                fecha, hora, visit['nombre'], visit['identificacion'],
                visit['empresa'], visit['motivo'], visit['contacto']
            ]
            
            for col, value in enumerate(data):
                item = QTableWidgetItem(str(value))
                item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)
                self.visits_table.setItem(row, col, item)
    
    def delete_visit(self):
        """Elimina la visita seleccionada"""
        selected = self.visits_table.currentRow()
        if selected >= 0:
            reply = QMessageBox.question(
                self, "Confirmar",
                "¿Está seguro de eliminar esta visita?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
            )
            
            if reply == QMessageBox.StandardButton.Yes:
                try:
                    visit_id = self.visits_table.item(selected, 2).text()  # Usar nombre como referencia
                    self.db.delete_visit(visit_id)
                    self.load_visits()
                except Exception as e:
                    QMessageBox.critical(self, "Error", f"No se pudo eliminar:\n{str(e)}")
        else:
            QMessageBox.warning(self, "Advertencia", "Seleccione una visita para eliminar")
    
    def clear_visit_form(self):
        """Limpia el formulario de visitas"""
        self.visitor_name.clear()
        self.visitor_id.clear()
        self.company_input.clear()
        self.reason_combo.setCurrentIndex(0)
        self.contact_input.clear()
        self.datetime_input.setDateTime(QDateTime.currentDateTime())
        self.notes_input.clear()