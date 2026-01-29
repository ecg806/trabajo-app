from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGroupBox,
    QLabel, QLineEdit, QPushButton, QTableWidget,
    QTableWidgetItem, QComboBox, QTextEdit,
    QMessageBox, QFormLayout, QHeaderView, QFileDialog
)
from PyQt6.QtCore import Qt
import os

class GuiasTab(QWidget):
    def __init__(self, db):
        super().__init__()
        self.db = db
        self.init_ui()
        self.load_guides()
        
    def init_ui(self):
        layout = QVBoxLayout(self)
        
        # Formulario para agregar guías
        form_group = QGroupBox("Agregar Nueva Guía")
        form_layout = QFormLayout()
        
        self.title_input = QLineEdit()
        self.title_input.setPlaceholderText("Título de la guía")
        form_layout.addRow("Título:", self.title_input)
        
        self.category_combo = QComboBox()
        self.category_combo.addItems([
            "Seguridad",
            "Operaciones",
            "Mantenimiento",
            "Calidad",
            "Procedimientos",
            "Emergencias",
            "Otro"
        ])
        form_layout.addRow("Categoría:", self.category_combo)
        
        self.department_combo = QComboBox()
        self.department_combo.addItems([
            "Producción",
            "Mantenimiento",
            "Calidad",
            "Logística",
            "RH",
            "Administración",
            "Todos"
        ])
        form_layout.addRow("Departamento:", self.department_combo)
        
        self.description_input = QTextEdit()
        self.description_input.setMaximumHeight(100)
        self.description_input.setPlaceholderText("Descripción breve de la guía...")
        form_layout.addRow("Descripción:", self.description_input)
        
        self.file_path_input = QLineEdit()
        self.file_path_input.setPlaceholderText("Ruta del archivo PDF o documento")
        form_layout.addRow("Archivo:", self.file_path_input)
        
        btn_file = QPushButton("📁 Buscar Archivo")
        btn_file.clicked.connect(self.browse_file)
        form_layout.addRow("", btn_file)
        
        # Botones del formulario
        btn_layout = QHBoxLayout()
        self.btn_add_guide = QPushButton("➕ Agregar Guía")
        self.btn_add_guide.clicked.connect(self.add_guide)
        self.btn_clear_guide = QPushButton("Limpiar")
        self.btn_clear_guide.clicked.connect(self.clear_guide_form)
        
        btn_layout.addWidget(self.btn_add_guide)
        btn_layout.addWidget(self.btn_clear_guide)
        form_layout.addRow("", btn_layout)
        
        form_group.setLayout(form_layout)
        layout.addWidget(form_group)
        
        # Tabla de guías
        self.guides_table = QTableWidget()
        self.guides_table.setColumnCount(5)
        self.guides_table.setHorizontalHeaderLabels([
            "Título", "Categoría", "Departamento", "Descripción", "Archivo"
        ])
        self.guides_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.guides_table.doubleClicked.connect(self.open_guide)
        
        layout.addWidget(QLabel("📚 Guías Disponibles:"))
        layout.addWidget(self.guides_table)
        
        # Botones de acción
        action_layout = QHBoxLayout()
        self.btn_open = QPushButton("📖 Abrir Guía")
        self.btn_open.clicked.connect(self.open_selected_guide)
        self.btn_delete_guide = QPushButton("🗑️ Eliminar Guía")
        self.btn_delete_guide.clicked.connect(self.delete_guide)
        
        action_layout.addWidget(self.btn_open)
        action_layout.addWidget(self.btn_delete_guide)
        action_layout.addStretch()
        
        layout.addLayout(action_layout)
    
    def browse_file(self):
        """Abre un diálogo para seleccionar archivo"""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Seleccionar Archivo",
            "",
            "Documentos (*.pdf *.doc *.docx *.txt);;Todos los archivos (*)"
        )
        
        if file_path:
            self.file_path_input.setText(file_path)
    
    def add_guide(self):
        """Agrega una nueva guía"""
        if not self.title_input.text().strip():
            QMessageBox.warning(self, "Advertencia", "El título es obligatorio")
            return
            
        guide_data = {
            'titulo': self.title_input.text().strip(),
            'categoria': self.category_combo.currentText(),
            'departamento': self.department_combo.currentText(),
            'descripcion': self.description_input.toPlainText().strip(),
            'archivo': self.file_path_input.text().strip()
        }
        
        try:
            success = self.db.add_guide(guide_data)
            if success:
                QMessageBox.information(self, "Éxito", "Guía agregada correctamente")
                self.clear_guide_form()
                self.load_guides()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"No se pudo agregar la guía:\n{str(e)}")
    
    def load_guides(self):
        """Carga las guías desde la base de datos"""
        try:
            guides = self.db.get_guides()
            self.guides_table.setRowCount(len(guides))
            
            for row, guide in enumerate(guides):
                data = [
                    guide['titulo'], guide['categoria'], guide['departamento'],
                    guide['descripcion'], guide['archivo']
                ]
                
                for col, value in enumerate(data):
                    item = QTableWidgetItem(str(value))
                    item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)
                    
                    # Truncar descripción larga
                    if col == 3 and len(value) > 50:
                        item.setText(value[:50] + "...")
                        item.setToolTip(value)
                    
                    self.guides_table.setItem(row, col, item)
                    
        except Exception as e:
            QMessageBox.critical(self, "Error", f"No se pudieron cargar las guías:\n{str(e)}")
    
    def open_selected_guide(self):
        """Abre la guía seleccionada"""
        self.open_guide()
    
    def open_guide(self, index=None):
        """Abre el archivo de la guía"""
        if index is None:
            row = self.guides_table.currentRow()
        else:
            row = index.row()
            
        if row >= 0:
            file_path = self.guides_table.item(row, 4).text()
            if file_path and os.path.exists(file_path):
                try:
                    import subprocess
                    import platform
                    
                    system = platform.system()
                    if system == 'Darwin':  # macOS
                        subprocess.run(['open', file_path])
                    elif system == 'Windows':
                        os.startfile(file_path)
                    elif system == 'Linux':
                        subprocess.run(['xdg-open', file_path])
                        
                except Exception as e:
                    QMessageBox.warning(self, "Advertencia", f"No se pudo abrir el archivo:\n{str(e)}")
            else:
                QMessageBox.warning(self, "Advertencia", "El archivo no existe o no se especificó la ruta")
        else:
            QMessageBox.warning(self, "Advertencia", "Seleccione una guía para abrir")
    
    def delete_guide(self):
        """Elimina la guía seleccionada"""
        selected = self.guides_table.currentRow()
        if selected >= 0:
            reply = QMessageBox.question(
                self, "Confirmar",
                "¿Está seguro de eliminar esta guía?\nNota: El archivo no se eliminará del disco.",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
            )
            
            if reply == QMessageBox.StandardButton.Yes:
                try:
                    guide_title = self.guides_table.item(selected, 0).text()
                    self.db.delete_guide(guide_title)
                    self.load_guides()
                except Exception as e:
                    QMessageBox.critical(self, "Error", f"No se pudo eliminar:\n{str(e)}")
        else:
            QMessageBox.warning(self, "Advertencia", "Seleccione una guía para eliminar")
    
    def clear_guide_form(self):
        """Limpia el formulario de guías"""
        self.title_input.clear()
        self.category_combo.setCurrentIndex(0)
        self.department_combo.setCurrentIndex(0)
        self.description_input.clear()
        self.file_path_input.clear()