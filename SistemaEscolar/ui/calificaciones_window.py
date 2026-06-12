from PyQt5.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QComboBox,
    QMessageBox
)

from models.calificacion import Calificacion

from services.estudiantes_service import (
    cargar_estudiantes,
    actualizar_estudiante
)

from utils.validators import (
    validar_nota,
    MATERIAS_VALIDAS
)


class CalificacionesWindow(QWidget):

    def __init__(
    self,
    ventana_padre=None
):
        super().__init__()

        self.setWindowTitle(
            "Registrar Calificación"
        )

        self.resize(450, 300)

        self.estudiantes = cargar_estudiantes()

        self.ventana_padre = ventana_padre

        self.init_ui()

    def init_ui(self):

        layout = QVBoxLayout()

        layout.setSpacing(10)

        self.btn_regresar = QPushButton(
        "← Regresar"
    )

        self.btn_regresar.clicked.connect(
        self.regresar
    )

        layout.addWidget(
        self.btn_regresar
    )

        # Estudiante
        layout.addWidget(
            QLabel("Estudiante")
        )

        self.combo_estudiante = QComboBox()

        for estudiante in self.estudiantes:

            self.combo_estudiante.addItem(
                estudiante.nombre_completo,
                estudiante.id
            )

        layout.addWidget(
            self.combo_estudiante
        )

        # Materia
        layout.addWidget(
            QLabel("Materia")
        )

        self.combo_materia = QComboBox()

        self.combo_materia.addItems(
            MATERIAS_VALIDAS
        )

        layout.addWidget(
            self.combo_materia
        )

        # Nota
        layout.addWidget(
            QLabel("Nota")
        )

        self.input_nota = QLineEdit()

        layout.addWidget(
            self.input_nota
        )

        # Botón guardar
        self.btn_guardar = QPushButton(
            "Guardar Calificación"
        )

        self.btn_guardar.clicked.connect(
            self.guardar_calificacion
        )

        layout.addWidget(
            self.btn_guardar
        )

        self.setLayout(layout)

    def guardar_calificacion(self):

        nota = self.input_nota.text()

        if not validar_nota(nota):

            QMessageBox.warning(
                self,
                "Error",
                "Ingrese una nota válida entre 0 y 20."
            )

            return

        id_estudiante = (
            self.combo_estudiante.currentData()
        )

        materia = (
            self.combo_materia.currentText()
        )

        estudiante = next(
            (
                e
                for e in self.estudiantes
                if e.id == id_estudiante
            ),
            None
        )

        if estudiante is None:
            return

        nota_existente = next(
            (
                calificacion
                for calificacion in estudiante.calificaciones
                if calificacion.materia == materia
            ),
            None
        )

        if nota_existente:

            nota_existente.nota = float(
                nota
            )

            mensaje = (
                "La calificación fue actualizada."
            )

        else:

            estudiante.calificaciones.append(
                Calificacion(
                    materia,
                    float(nota)
                )
            )

            mensaje = (
                "Calificación registrada."
            )

        actualizar_estudiante(
            estudiante
        )

        QMessageBox.information(
            self,
            "Éxito",
            mensaje
        )

        self.input_nota.clear()

    def regresar(self):

        if self.ventana_padre:

            self.ventana_padre.show()

        self.close()

    def closeEvent(self, event):

        if self.ventana_padre:

            self.ventana_padre.show()

        event.accept()