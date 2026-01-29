import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QLabel, QVBoxLayout, QWidget, QTabWidget
from PyQt6.QtCore import Qt


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Gestión de Trabajo - Windows Test")
        self.setGeometry(100, 100, 900, 600)

        # Widget central
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        layout = QVBoxLayout(central_widget)

        # Título
        label = QLabel("¡Aplicación de Gestión de Trabajo!")
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label.setStyleSheet("font-size: 24px; color: darkblue; padding: 20px;")
        layout.addWidget(label)

        # Tabs (pestañas)
        tabs = QTabWidget()

        # Pestaña 1
        tab1 = QWidget()
        tab1_layout = QVBoxLayout()
        tab1_layout.addWidget(QLabel("📋 Trabajadores y PDF"))
        tab1_layout.addWidget(
            QLabel("Aquí irán los turnos: Mañana, Tarde, Noche"))
        tab1.setLayout(tab1_layout)
        tabs.addTab(tab1, "Trabajadores")

        # Pestaña 2
        tab2 = QWidget()
        tab2_layout = QVBoxLayout()
        tab2_layout.addWidget(QLabel("🚗 Vehículos"))
        tab2_layout.addWidget(QLabel("Registro de vehículos en depósito"))
        tab2.setLayout(tab2_layout)
        tabs.addTab(tab2, "Vehículos")

        # Pestaña 3
        tab3 = QWidget()
        tab3_layout = QVBoxLayout()
        tab3_layout.addWidget(QLabel("👥 Visitas"))
        tab3_layout.addWidget(QLabel("Registro de visitas al complejo"))
        tab3.setLayout(tab3_layout)
        tabs.addTab(tab3, "Visitas")

        # Pestaña 4
        tab4 = QWidget()
        tab4_layout = QVBoxLayout()
        tab4_layout.addWidget(QLabel("📚 Guías"))
        tab4_layout.addWidget(QLabel("Guías de trabajo a realizar"))
        tab4.setLayout(tab4_layout)
        tabs.addTab(tab4, "Guías")

        layout.addWidget(tabs)

        # Pie
        pie = QLabel("Desarrollado desde MacBook Air para Windows")
        pie.setAlignment(Qt.AlignmentFlag.AlignCenter)
        pie.setStyleSheet("color: gray; padding: 10px;")
        layout.addWidget(pie)


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == '__main__':
    main()
