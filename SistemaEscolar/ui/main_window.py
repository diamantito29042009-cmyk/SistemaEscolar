from PyQt5.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QMessageBox
)

from PyQt5.QtCore import Qt

from ui.estudiante_window import (
    EstudianteWindow
)

from ui.calificaciones_window import (
    CalificacionesWindow
)

from ui.ver_estudiantes_window import (
    VerEstudiantesWindow
)

from ui.estadisticas_window import (
    EstadisticasWindow
)


class MainWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle(
            "Sistema de Control de Notas"
        )

        self.resize(500, 450)

        self.ventana_estudiante = None
        self.ventana_calificaciones = None
        self.ventana_ver_estudiantes = None
        self.ventana_estadisticas = None

        self.init_ui()

    def init_ui(self):

        layout = QVBoxLayout()

        titulo = QLabel(
            "SISTEMA DE CONTROL DE NOTAS"
        )

        titulo.setAlignment(
            Qt.AlignCenter
        )

        titulo.setStyleSheet("""
            font-size: 20px;
            font-weight: bold;
            margin-bottom: 15px;
        """)

        layout.addWidget(
            titulo
        )

        self.btn_registrar_estudiante = QPushButton(
            "Registrar Estudiante"
        )

        self.btn_registrar_calificaciones = QPushButton(
            "Registrar Calificaciones"
        )

        self.btn_ver_estudiantes = QPushButton(
            "Ver Estudiantes"
        )

        self.btn_estadisticas = QPushButton(
            "Estadísticas"
        )

        self.btn_salir = QPushButton(
            "Salir"
        )

        self.btn_registrar_estudiante.clicked.connect(
            self.abrir_registro_estudiante
        )

        self.btn_registrar_calificaciones.clicked.connect(
            self.abrir_registro_calificaciones
        )

        self.btn_ver_estudiantes.clicked.connect(
            self.abrir_ver_estudiantes
        )

        self.btn_estadisticas.clicked.connect(
            self.abrir_estadisticas
        )

        self.btn_salir.clicked.connect(
            self.salir
        )

        layout.addWidget(
            self.btn_registrar_estudiante
        )

        layout.addWidget(
            self.btn_registrar_calificaciones
        )

        layout.addWidget(
            self.btn_ver_estudiantes
        )

        layout.addWidget(
            self.btn_estadisticas
        )

        layout.addWidget(
            self.btn_salir
        )

        self.setLayout(
            layout
        )

    def abrir_registro_estudiante(self):

        self.ventana_estudiante = (
        EstudianteWindow(
            self
        )
    )

        self.hide()

        self.ventana_estudiante.show()

    def abrir_registro_calificaciones(self):

        self.ventana_calificaciones = (
        CalificacionesWindow(
            self
        )
    )

        self.hide()

        self.ventana_calificaciones.show()

    def abrir_ver_estudiantes(self):

        self.ventana_ver_estudiantes = (
        VerEstudiantesWindow(
            self
        )
    )

        self.hide()

        self.ventana_ver_estudiantes.show()

        self.hide()

        self.ventana_ver_estudiantes.show()

    def abrir_estadisticas(self):

        self.ventana_estadisticas = (
        EstadisticasWindow(
            self
        )
    )

        self.hide()

        self.ventana_estadisticas.show()

    def salir(self):

        respuesta = QMessageBox.question(
            self,
            "Salir",
            "¿Desea cerrar la aplicación?",
            QMessageBox.Yes |
            QMessageBox.No
        )

        if respuesta == QMessageBox.Yes:

            self.close()