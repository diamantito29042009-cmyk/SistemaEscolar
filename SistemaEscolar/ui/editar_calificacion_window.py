from PyQt5.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QMessageBox,
    QComboBox
)

from PyQt5.QtCore import pyqtSignal

from utils.validators import (
    validar_nota,
    MATERIAS_VALIDAS
)


class EditarCalificacionWindow(QWidget):

    calificacion_actualizada = pyqtSignal()

    def __init__(
        self,
        calificacion
    ):
        super().__init__()

        self.calificacion = calificacion

        self.setWindowTitle(
            "Editar Calificación"
        )

        self.resize(350, 250)

        self.init_ui()

    def init_ui(self):

        layout = QVBoxLayout()

        # Materia

        layout.addWidget(
            QLabel("Materia")
        )

        self.combo_materia = QComboBox()

        self.combo_materia.addItems(
            MATERIAS_VALIDAS
        )

        self.combo_materia.setCurrentText(
            self.calificacion.materia
        )

        layout.addWidget(
            self.combo_materia
        )

        # Nota

        layout.addWidget(
            QLabel("Nota")
        )

        self.input_nota = QLineEdit()

        self.input_nota.setText(
            str(self.calificacion.nota)
        )

        layout.addWidget(
            self.input_nota
        )

        # Botón guardar

        self.btn_guardar = QPushButton(
            "Guardar Cambios"
        )

        self.btn_guardar.clicked.connect(
            self.guardar_cambios
        )

        layout.addWidget(
            self.btn_guardar
        )

        self.setLayout(layout)

    def guardar_cambios(self):

        nota = (
            self.input_nota.text()
            .strip()
        )

        if not validar_nota(nota):

            QMessageBox.warning(
                self,
                "Error",
                "Ingrese una nota válida entre 0 y 20."
            )

            return

        self.calificacion.materia = (
            self.combo_materia.currentText()
        )

        self.calificacion.nota = float(
            nota
        )

        self.calificacion_actualizada.emit()

        QMessageBox.information(
            self,
            "Éxito",
            "Calificación actualizada."
        )

        self.close()