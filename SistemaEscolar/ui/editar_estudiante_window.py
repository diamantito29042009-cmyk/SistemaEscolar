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

from services.estudiantes_service import (
    actualizar_estudiante
)


class EditarEstudianteWindow(QWidget):

    estudiante_actualizado = pyqtSignal()

    def __init__(self, estudiante):
        super().__init__()

        self.estudiante = estudiante

        self.setWindowTitle(
            "Editar Estudiante"
        )

        self.resize(400, 350)

        self.init_ui()

    def init_ui(self):

        layout = QVBoxLayout()

        # Nombre

        layout.addWidget(
            QLabel("Nombre:")
        )

        self.input_nombre = QLineEdit()

        self.input_nombre.setText(
            self.estudiante.nombre
        )

        layout.addWidget(
            self.input_nombre
        )

        # Apellido

        layout.addWidget(
            QLabel("Apellido:")
        )

        self.input_apellido = QLineEdit()

        self.input_apellido.setText(
            self.estudiante.apellido
        )

        layout.addWidget(
            self.input_apellido
        )

        # Grado

        layout.addWidget(
            QLabel("Grado:")
        )

        self.combo_grado = QComboBox()

        self.combo_grado.addItems([
            "1er Grado",
            "2do Grado",
            "3er Grado",
            "4to Grado",
            "5to Grado",
            "6to Grado",
            "1er Año",
            "2do Año",
            "3er Año",
            "4to Año",
            "5to Año"
        ])

        self.combo_grado.setCurrentText(
            self.estudiante.grado
        )

        layout.addWidget(
            self.combo_grado
        )

        # Sección

        layout.addWidget(
            QLabel("Sección:")
        )

        self.combo_seccion = QComboBox()

        self.combo_seccion.addItems([
            "Sección Única",
            "A",
            "B",
            "C",
            "D",
            "E"
        ])

        self.combo_seccion.setCurrentText(
            self.estudiante.seccion
        )

        layout.addWidget(
            self.combo_seccion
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

        self.setLayout(
            layout
        )

    def guardar_cambios(self):

        nombre = (
            self.input_nombre.text()
            .strip()
        )

        apellido = (
            self.input_apellido.text()
            .strip()
        )

        if not nombre:

            QMessageBox.warning(
                self,
                "Error",
                "Debe ingresar un nombre."
            )

            return

        if not apellido:

            QMessageBox.warning(
                self,
                "Error",
                "Debe ingresar un apellido."
            )

            return

        self.estudiante.nombre = nombre

        self.estudiante.apellido = apellido

        self.estudiante.grado = (
            self.combo_grado.currentText()
        )

        self.estudiante.seccion = (
            self.combo_seccion.currentText()
        )

        actualizar_estudiante(
            self.estudiante
        )

        # Avisar a otras ventanas
        self.estudiante_actualizado.emit()

        QMessageBox.information(
            self,
            "Éxito",
            "Estudiante actualizado correctamente."
        )

        self.close()