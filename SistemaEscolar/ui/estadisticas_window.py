from PyQt5.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QPushButton
)

from PyQt5.QtCore import Qt

from services.estudiantes_service import (
    cargar_estudiantes
)

from services.promedio_service import (
    calcular_promedio,
    esta_aprobado,
    obtener_promedio_general,
    obtener_mejor_estudiante,
    obtener_peor_estudiante
)


class EstadisticasWindow(QWidget):

    def __init__(
    self,
    ventana_padre=None
):
        super().__init__()

        self.setWindowTitle(
            "Estadísticas Generales"
        )

        self.ventana_padre = ventana_padre

        self.resize(500, 450)

        self.init_ui()

    def init_ui(self):

        estudiantes = cargar_estudiantes()

        layout = QVBoxLayout()

        titulo = QLabel(
            "ESTADÍSTICAS GENERALES"
        )

        titulo.setAlignment(
            Qt.AlignCenter
        )

        titulo.setStyleSheet("""
            font-size: 18px;
            font-weight: bold;
        """)

        layout.addWidget(
            titulo
        )

        self.btn_regresar = QPushButton(
    "← Regresar"
)

        self.btn_regresar.clicked.connect(
    self.regresar
)

        layout.addWidget(
    self.btn_regresar
)

        if not estudiantes:

            mensaje = QLabel(
                "No hay estudiantes registrados."
            )

            mensaje.setAlignment(
                Qt.AlignCenter
            )

            layout.addWidget(
                mensaje
            )

            self.setLayout(
                layout
            )

            return

        total = len(estudiantes)

        aprobados = 0
        reprobados = 0
        sin_notas = 0

        for estudiante in estudiantes:

            resultado = esta_aprobado(
                estudiante
            )

            if resultado is None:

                sin_notas += 1

            elif resultado:

                aprobados += 1

            else:

                reprobados += 1

        promedio_general = (
            obtener_promedio_general(
                estudiantes
            )
        )

        mejor = (
            obtener_mejor_estudiante(
                estudiantes
            )
        )

        peor = (
            obtener_peor_estudiante(
                estudiantes
            )
        )

        layout.addWidget(
            QLabel(
                f"Total de estudiantes: {total}"
            )
        )

        layout.addWidget(
            QLabel(
                f"Aprobados: {aprobados}"
            )
        )

        layout.addWidget(
            QLabel(
                f"Reprobados: {reprobados}"
            )
        )

        layout.addWidget(
            QLabel(
                f"Sin notas: {sin_notas}"
            )
        )

        layout.addWidget(
            QLabel("")
        )

        layout.addWidget(
            QLabel(
                f"Promedio general: {promedio_general}"
            )
        )

        layout.addWidget(
            QLabel("")
        )

        if mejor:

            layout.addWidget(
                QLabel(
                    "Mejor estudiante:"
                )
            )

            layout.addWidget(
                QLabel(
                    f"{mejor.nombre_completo} "
                    f"({calcular_promedio(mejor)})"
                )
            )

        if peor:

            layout.addWidget(
                QLabel("")
            )

            layout.addWidget(
                QLabel(
                    "Peor estudiante:"
                )
            )

            layout.addWidget(
                QLabel(
                    f"{peor.nombre_completo} "
                    f"({calcular_promedio(peor)})"
                )
            )

        self.setLayout(
            layout
        )

    def regresar(self):

        if self.ventana_padre:

            self.ventana_padre.show()

        self.close()

    def closeEvent(self, event):

        if self.ventana_padre:

            self.ventana_padre.show()

        event.accept()