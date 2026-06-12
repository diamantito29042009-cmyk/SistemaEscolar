from PyQt5.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QLineEdit,
    QComboBox,
    QHBoxLayout,
    QPushButton
)

from PyQt5.QtCore import Qt

from services.estudiantes_service import (
    cargar_estudiantes
)

from services.promedio_service import (
    calcular_promedio,
    esta_aprobado
)

from utils.validators import (
    GRADOS_VALIDOS,
    SECCIONES_VALIDAS
)

from ui.detalle_estudiante_window import (
    DetalleEstudianteWindow
)

from PyQt5.QtGui import (
    QDoubleValidator
)


class VerEstudiantesWindow(QWidget):

    def __init__(
    self,
    ventana_padre=None
):
        super().__init__()

        self.setWindowTitle(
            "Ver Estudiantes"
        )

        self.resize(1000, 550)

        self.ventana_detalle = None

        self.ventana_padre = ventana_padre

        self.init_ui()

    def init_ui(self):

        layout = QVBoxLayout()

        titulo = QLabel(
            "LISTA DE ESTUDIANTES"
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

        # =========================
        # FILTROS
        # =========================

        filtros_layout = QHBoxLayout()

        # Nombre

        self.input_nombre = QLineEdit()

        self.input_nombre.setPlaceholderText(
            "Nombre"
        )

        self.input_nombre.textChanged.connect(
            self.filtrar_estudiantes
        )

        filtros_layout.addWidget(
            self.input_nombre
        )

        # ID

        self.input_id = QLineEdit()

        self.input_id.setPlaceholderText(
            "ID"
        )

        self.input_id.textChanged.connect(
            self.filtrar_estudiantes
        )

        filtros_layout.addWidget(
            self.input_id
        )

        # Grado

        self.combo_grado = QComboBox()

        self.combo_grado.addItem(
            "Todos"
        )

        self.combo_grado.addItems(
            GRADOS_VALIDOS
        )

        self.combo_grado.currentTextChanged.connect(
            self.filtrar_estudiantes
        )

        filtros_layout.addWidget(
            self.combo_grado
        )

        # Sección

        self.combo_seccion = QComboBox()

        self.combo_seccion.addItem(
            "Todas"
        )

        self.combo_seccion.addItems(
            SECCIONES_VALIDAS
        )

        self.combo_seccion.currentTextChanged.connect(
            self.filtrar_estudiantes
        )

        filtros_layout.addWidget(
            self.combo_seccion
        )

        # Promedio

        self.input_promedio = QLineEdit()

        self.input_promedio.setPlaceholderText(
    "Promedio mínimo"
)

        validador_promedio = QDoubleValidator(
    0.0,
    20.0,
    2
)

        self.input_promedio.setValidator(
    validador_promedio
)

        self.input_promedio.textChanged.connect(
            self.filtrar_estudiantes
        )

        filtros_layout.addWidget(
            self.input_promedio
        )

        layout.addLayout(
            filtros_layout
        )

        # =========================
        # MENSAJE SIN RESULTADOS
        # =========================

        self.label_sin_resultados = QLabel(
            "No se encontraron estudiantes."
        )

        self.label_sin_resultados.setAlignment(
            Qt.AlignCenter
        )

        self.label_sin_resultados.hide()

        layout.addWidget(
            self.label_sin_resultados
        )

        # =========================
        # TABLA
        # =========================

        self.tabla = QTableWidget()

        self.tabla.setColumnCount(6)

        self.tabla.setHorizontalHeaderLabels([
            "ID",
            "Nombre",
            "Grado",
            "Sección",
            "Promedio",
            "Estado"
        ])

        self.tabla.horizontalHeader().setSectionResizeMode(
            QHeaderView.Stretch
        )

        self.tabla.cellDoubleClicked.connect(
            self.abrir_detalle_estudiante
        )

        layout.addWidget(
            self.tabla
        )

        self.setLayout(
            layout
        )

        self.cargar_tabla()

    def cargar_tabla(self):

        estudiantes = cargar_estudiantes()

        self.tabla.setRowCount(
            len(estudiantes)
        )

        for fila, estudiante in enumerate(
            estudiantes
        ):

            promedio = calcular_promedio(
                estudiante
            )

            resultado = esta_aprobado(
                estudiante
            )

            if resultado is None:

                estado = "Sin notas"

            elif resultado:

                estado = "Aprobado"

            else:

                estado = "Reprobado"

            self.tabla.setItem(
                fila,
                0,
                QTableWidgetItem(
                    str(estudiante.id)
                )
            )

            self.tabla.setItem(
                fila,
                1,
                QTableWidgetItem(
                    estudiante.nombre_completo
                )
            )

            self.tabla.setItem(
                fila,
                2,
                QTableWidgetItem(
                    estudiante.grado
                )
            )

            self.tabla.setItem(
                fila,
                3,
                QTableWidgetItem(
                    estudiante.seccion
                )
            )

            self.tabla.setItem(
                fila,
                4,
                QTableWidgetItem(
                    str(promedio)
                )
            )

            self.tabla.setItem(
                fila,
                5,
                QTableWidgetItem(
                    estado
                )
            )

    def actualizar_tabla(self):

        self.cargar_tabla()

        self.filtrar_estudiantes()

    def filtrar_estudiantes(self):

        nombre = (
            self.input_nombre.text()
            .lower()
            .strip()
        )

        id_busqueda = (
            self.input_id.text()
            .strip()
        )

        grado = (
            self.combo_grado.currentText()
        )

        seccion = (
            self.combo_seccion.currentText()
        )

        promedio_minimo = (
            self.input_promedio.text()
            .strip()
        )

        encontrados = 0

        for fila in range(
            self.tabla.rowCount()
        ):

            texto_id = self.tabla.item(
                fila,
                0
            ).text()

            texto_nombre = self.tabla.item(
                fila,
                1
            ).text().lower()

            texto_grado = self.tabla.item(
                fila,
                2
            ).text()

            texto_seccion = self.tabla.item(
                fila,
                3
            ).text()

            texto_promedio = float(
                self.tabla.item(
                    fila,
                    4
                ).text()
            )

            visible = True

            if nombre and nombre not in texto_nombre:
                visible = False

            if id_busqueda and id_busqueda != texto_id:
                visible = False

            if grado != "Todos":

                if texto_grado != grado:
                    visible = False

            if seccion != "Todas":

                if texto_seccion != seccion:
                    visible = False

            if promedio_minimo:

                try:

                    if texto_promedio < float(
                        promedio_minimo
                    ):
                        visible = False

                except ValueError:
                    pass

            self.tabla.setRowHidden(
                fila,
                not visible
            )

            if visible:
                encontrados += 1

        self.label_sin_resultados.setVisible(
            encontrados == 0
        )

    def abrir_detalle_estudiante(
        self,
        fila,
        columna
    ):

        id_estudiante = int(
            self.tabla.item(
                fila,
                0
            ).text()
        )

        estudiantes = cargar_estudiantes()

        for estudiante in estudiantes:

            if estudiante.id == id_estudiante:

                self.ventana_detalle = (
                    DetalleEstudianteWindow(
                        estudiante,
                        self
                    )
                )

                self.hide()

                self.ventana_detalle.show()

                break

    def regresar(self):

        if self.ventana_padre:

            self.ventana_padre.show()

        self.close()

    def closeEvent(self, event):

        if self.ventana_padre:

            self.ventana_padre.show()

        event.accept()