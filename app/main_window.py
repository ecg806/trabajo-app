import sys
from PyQt6.QtWidgets import (
    QMainWindow, QTabWidget, QWidget, QVBoxLayout,
    QStatusBar, QMessageBox
)
from PyQt6.QtCore import Qt, QDate
from PyQt6.QtGui import QIcon, QAction
from app.widgets.trabajadores_tab import TrabajadoresTab
from app.widgets.vehiculos_tab import VehiculosTab
from app.widgets.visitas_tab import VisitasTab
from app.widgets.guias_tab import GuiasTab
from app.utils.database import Database

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.db = Database()
        self.init_ui()
        
    def init_ui(self):
        self.setWindowTitle('Sistema de Gestión de Trabajo')
        self.setGeometry(100, 100, 1200, 700)
        
        # Crear menú
        self.create_menu()
        
        # Widget central con pestañas
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        layout = QVBoxLayout(central_widget)
        
        # Crear pestañas
        self.tabs = QTabWidget()
        
        # Pestaña de trabajadores y PDF
        self.trabajadores_tab = TrabajadoresTab(self.db)
        self.tabs.addTab(self.trabajadores_tab, "📋 Trabajadores y PDF")
        
        # Pestaña de vehículos
        self.vehiculos_tab = VehiculosTab(self.db)
        self.tabs.addTab(self.vehiculos_tab, "🚗 Vehículos")
        
        # Pestaña de visitas
        self.visitas_tab = VisitasTab(self.db)
        self.tabs.addTab(self.visitas_tab, "👥 Visitas")
        
        # Pestaña de guías
        self.guias_tab = GuiasTab(self.db)
        self.tabs.addTab(self.guias_tab, "📚 Guías de Trabajo")
        
        layout.addWidget(self.tabs)
        
        # Barra de estado
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.showMessage(f'Bienvenido - {QDate.currentDate().toString("dd/MM/yyyy")}')
        
    def create_menu(self):
        menubar = self.menuBar()
        
        # Menú Archivo
        file_menu = menubar.addMenu('Archivo')
        
        new_action = QAction('Nuevo', self)
        new_action.triggered.connect(self.new_file)
        file_menu.addAction(new_action)
        
        export_action = QAction('Exportar PDF', self)
        export_action.triggered.connect(self.export_pdf)
        file_menu.addAction(export_action)
        
        file_menu.addSeparator()
        
        exit_action = QAction('Salir', self)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        # Menú Ayuda
        help_menu = menubar.addMenu('Ayuda')
        
        about_action = QAction('Acerca de', self)
        about_action.triggered.connect(self.about)
        help_menu.addAction(about_action)
    
    def new_file(self):
        self.trabajadores_tab.clear_fields()
        self.status_bar.showMessage('Campos limpiados')
    
    def export_pdf(self):
        # Esta función llamará al generador de PDF de la pestaña de trabajadores
        self.trabajadores_tab.generate_pdf()
    
    def about(self):
        QMessageBox.about(self, 'Acerca de',
            '<h2>Sistema de Gestión de Trabajo</h2>'
            '<p>Versión 1.0</p>'
            '<p>Aplicación para gestión de trabajadores, vehículos, visitas y guías.</p>'
            '<p>Desarrollado con Python y PyQt6</p>')
    
    def closeEvent(self, event):
        reply = QMessageBox.question(
            self, 'Confirmar salida',
            '¿Está seguro de que desea salir?',
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            event.accept()
        else:
            event.ignore()