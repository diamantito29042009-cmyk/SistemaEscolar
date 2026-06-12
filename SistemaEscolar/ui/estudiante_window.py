from PyQt5.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QComboBox,
    QMessageBox
)

from models.estudiante import Estudiante

from services.estudiantes_service import (
    agregar_estudiante,
    generar_nuevo_id
)

from utils.validators import (
    validar_nombre,
    validar_apellido,
    GRADOS_VALIDOS,
    SECCIONES_VALIDAS
)


class EstudianteWindow(QWidget):

    def __init__(
        self,
        ventana_padre=None
    ):
            super().__init__()

            self.setWindowTitle(
            "Registrar Estudiante"
        )

            self.resize(400, 350)

            self.ventana_padre = ventana_padre

            self.init_ui()

    def init_ui(self):

        layout = QVBoxLayout()

        layout.setSpacing(10)

        # Nombre
        layout.addWidget(
            QLabel("Nombre")
        )

        self.input_nombre = QLineEdit()

        layout.addWidget(
            self.input_nombre
        )

        # Apellido
        layout.addWidget(
            QLabel("Apellido")
        )

        self.input_apellido = QLineEdit()

        layout.addWidget(
            self.input_apellido
        )

        # Grado
        layout.addWidget(
            QLabel("Grado")
        )

        self.combo_grado = QComboBox()

        self.combo_grado.addItems(
            GRADOS_VALIDOS
        )

        layout.addWidget(
            self.combo_grado
        )

        # Sección
        layout.addWidget(
            QLabel("Sección")
        )

        self.combo_seccion = QComboBox()

        self.combo_seccion.addItems(
            SECCIONES_VALIDAS
        )

        layout.addWidget(
            self.combo_seccion
        )

        # Botón guardar
        self.btn_guardar = QPushButton(
            "Guardar Estudiante"
        )

        self.btn_guardar.clicked.connect(
            self.guardar_estudiante
        )

        layout.addWidget(
            self.btn_guardar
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

        self.setLayout(layout)


    def guardar_estudiante(self):

        nombre = self.input_nombre.text()

        apellido = self.input_apellido.text()

        grado = (
            self.combo_grado.currentText()
        )

        seccion = (
            self.combo_seccion.currentText()
        )

        if not validar_nombre(nombre):

            QMessageBox.warning(
                self,
                "Error",
                "Ingrese un nombre válido."
            )

            return

        if not validar_apellido(apellido):

            QMessageBox.warning(
                self,
                "Error",
                "Ingrese un apellido válido."
            )

            return

        estudiante = Estudiante(
            id=generar_nuevo_id(),
            nombre=nombre,
            apellido=apellido,
            grado=grado,
            seccion=seccion
        )

        agregar_estudiante(
            estudiante
        )

        QMessageBox.information(
            self,
            "Éxito",
            "Estudiante registrado correctamente."
        )

        self.input_nombre.clear()
        self.input_apellido.clear()

        self.input_nombre.setFocus()

    def regresar(self):

        if self.ventana_padre:

            self.ventana_padre.show()

        self.close()

    def closeEvent(self, event):

        if self.ventana_padre:

            self.ventana_padre.show()

        event.accept()