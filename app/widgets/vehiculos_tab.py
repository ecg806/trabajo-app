from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGroupBox,
    QLabel, QLineEdit, QPushButton, QTableWidget,
    QTableWidgetItem, QComboBox, QDateEdit,
    QMessageBox, QFormLayout, QHeaderView
)
from PyQt6.QtCore import Qt, QDate

class VehiculosTab(QWidget):
    def __init__(self, db):
        super().__init__()
        self.db = db
        self.init_ui()
        self.load_vehicles()
        
    def init_ui(self):
        layout = QVBoxLayout(self)
        
        # Formulario para agregar vehículos
        form_group = QGroupBox("Registrar Vehículo")
        form_layout = QFormLayout()
        
        self.plate_input = QLineEdit()
        self.plate_input.setPlaceholderText("Ej: ABC-123")
        form_layout.addRow("Placa:", self.plate_input)
        
        self.brand_input = QLineEdit()
        self.brand_input.setPlaceholderText("Ej: Toyota")
        form_layout.addRow("Marca:", self.brand_input)
        
        self.model_input = QLineEdit()
        self.model_input.setPlaceholderText("Ej: Hilux")
        form_layout.addRow("Modelo:", self.model_input)
        
        self.color_input = QLineEdit()
        self.color_input.setPlaceholderText("Ej: Rojo")
        form_layout.addRow("Color:", self.color_input)
        
        self.status_combo = QComboBox()
        self.status_combo.addItems(["Disponible", "En uso", "En mantenimiento", "Fuera de servicio"])
        form_layout.addRow("Estado:", self.status_combo)
        
        self.location_input = QLineEdit()
        self.location_input.setPlaceholderText("Ubicación en el depósito")
        form_layout.addRow("Ubicación:", self.location_input)
        
        # Botones del formulario
        btn_layout = QHBoxLayout()
        self.btn_add = QPushButton("➕ Agregar")
        self.btn_add.clicked.connect(self.add_vehicle)
        self.btn_clear = QPushButton("🗑️ Limpiar")
        self.btn_clear.clicked.connect(self.clear_form)
        
        btn_layout.addWidget(self.btn_add)
        btn_layout.addWidget(self.btn_clear)
        form_layout.addRow("", btn_layout)
        
        form_group.setLayout(form_layout)
        layout.addWidget(form_group)
        
        # Tabla de vehículos
        self.table = QTableWidget()
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels([
            "ID", "Placa", "Marca", "Modelo", "Color", "Estado", "Ubicación"
        ])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        
        layout.addWidget(QLabel("📋 Vehículos en Depósito:"))
        layout.addWidget(self.table)
        
        # Botones de acción
        action_layout = QHBoxLayout()
        self.btn_refresh = QPushButton("🔄 Actualizar")
        self.btn_refresh.clicked.connect(self.load_vehicles)
        self.btn_export = QPushButton("📊 Exportar")
        self.btn_delete = QPushButton("🗑️ Eliminar Seleccionado")
        self.btn_delete.clicked.connect(self.delete_vehicle)
        
        action_layout.addWidget(self.btn_refresh)
        action_layout.addWidget(self.btn_export)
        action_layout.addWidget(self.btn_delete)
        action_layout.addStretch()
        
        layout.addLayout(action_layout)
    
    def add_vehicle(self):
        """Agrega un vehículo a la base de datos"""
        if not self.plate_input.text().strip():
            QMessageBox.warning(self, "Advertencia", "La placa es obligatoria")
            return
            
        vehicle_data = {
            'placa': self.plate_input.text().strip(),
            'marca': self.brand_input.text().strip(),
            'modelo': self.model_input.text().strip(),
            'color': self.color_input.text().strip(),
            'estado': self.status_combo.currentText(),
            'ubicacion': self.location_input.text().strip()
        }
        
        try:
            # Guardar en base de datos
            success = self.db.add_vehicle(vehicle_data)
            if success:
                QMessageBox.information(self, "Éxito", "Vehículo agregado correctamente")
                self.clear_form()
                self.load_vehicles()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"No se pudo agregar el vehículo:\n{str(e)}")
    
    def load_vehicles(self):
        """Carga los vehículos desde la base de datos"""
        try:
            vehicles = self.db.get_vehicles()
            self.table.setRowCount(len(vehicles))
            
            for row, vehicle in enumerate(vehicles):
                for col, value in enumerate(vehicle):
                    item = QTableWidgetItem(str(value))
                    item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)
                    self.table.setItem(row, col, item)
                    
        except Exception as e:
            QMessageBox.critical(self, "Error", f"No se pudieron cargar los vehículos:\n{str(e)}")
    
    def delete_vehicle(self):
        """Elimina el vehículo seleccionado"""
        selected = self.table.currentRow()
        if selected >= 0:
            reply = QMessageBox.question(
                self, "Confirmar",
                "¿Está seguro de eliminar este vehículo?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
            )
            
            if reply == QMessageBox.StandardButton.Yes:
                try:
                    vehicle_id = self.table.item(selected, 0).text()
                    self.db.delete_vehicle(vehicle_id)
                    self.load_vehicles()
                except Exception as e:
                    QMessageBox.critical(self, "Error", f"No se pudo eliminar:\n{str(e)}")
        else:
            QMessageBox.warning(self, "Advertencia", "Seleccione un vehículo para eliminar")
    
    def clear_form(self):
        """Limpia el formulario"""
        self.plate_input.clear()
        self.brand_input.clear()
        self.model_input.clear()
        self.color_input.clear()
        self.status_combo.setCurrentIndex(0)
        self.location_input.clear()