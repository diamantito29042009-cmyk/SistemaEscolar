from PyQt5.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QPushButton,
    QMessageBox,
    QAbstractItemView
)

from PyQt5.QtCore import Qt

from services.promedio_service import (
    calcular_promedio,
    esta_aprobado
)

from services.estudiantes_service import (
    buscar_estudiante_por_id,
    eliminar_estudiante,
    actualizar_estudiante
)

from ui.editar_estudiante_window import (
    EditarEstudianteWindow
)

from ui.editar_calificacion_window import (
    EditarCalificacionWindow
)


class DetalleEstudianteWindow(QWidget):

    def __init__(
        self,
        estudiante,
        ventana_padre=None
    ):
        super().__init__()

        self.estudiante = estudiante
        self.ventana_padre = ventana_padre

        self.ventana_editar = None
        self.ventana_editar_calificacion = None

        self.setWindowTitle(
            "Detalle del Estudiante"
        )

        self.resize(700, 550)

        self.init_ui()

    def init_ui(self):

        layout = QVBoxLayout()

        self.titulo = QLabel()

        self.titulo.setAlignment(
            Qt.AlignCenter
        )

        self.titulo.setStyleSheet("""
            font-size: 18px;
            font-weight: bold;
        """)

        layout.addWidget(
            self.titulo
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

        self.label_id = QLabel()
        self.label_grado = QLabel()
        self.label_seccion = QLabel()

        layout.addWidget(
            self.label_id
        )

        layout.addWidget(
            self.label_grado
        )

        layout.addWidget(
            self.label_seccion
        )

        # Editar estudiante

        self.btn_editar = QPushButton(
            "Editar Estudiante"
        )

        self.btn_editar.clicked.connect(
            self.abrir_editar
        )

        layout.addWidget(
            self.btn_editar
        )

        # Eliminar estudiante

        self.btn_eliminar = QPushButton(
            "Eliminar Estudiante"
        )

        self.btn_eliminar.setStyleSheet("""
            background-color: #c62828;
            color: white;
            font-weight: bold;
        """)

        self.btn_eliminar.clicked.connect(
            self.eliminar_estudiante_actual
        )

        layout.addWidget(
            self.btn_eliminar
        )

        titulo_materias = QLabel(
            "Materias Registradas"
        )

        titulo_materias.setAlignment(
            Qt.AlignCenter
        )

        titulo_materias.setStyleSheet("""
            font-weight: bold;
        """)

        layout.addWidget(
            titulo_materias
        )

        self.tabla = QTableWidget()

        self.tabla.setColumnCount(2)

        self.tabla.setHorizontalHeaderLabels([
    "Materia",
    "Nota"
])

        self.tabla.setEditTriggers(
    QAbstractItemView.NoEditTriggers
)

        self.tabla.setSelectionBehavior(
    QAbstractItemView.SelectRows
)

        self.tabla.setSelectionMode(
    QAbstractItemView.SingleSelection
)

        self.tabla.horizontalHeader().setSectionResizeMode(
            QHeaderView.Stretch
        )

        self.tabla.verticalHeader().setVisible(
    False
)

        layout.addWidget(
            self.tabla
        )

        # Editar calificación

        self.btn_editar_calificacion = QPushButton(
            "Editar Calificación"
        )

        self.btn_editar_calificacion.clicked.connect(
            self.editar_calificacion
        )

        layout.addWidget(
            self.btn_editar_calificacion
        )

        # Eliminar calificación

        self.btn_eliminar_calificacion = QPushButton(
            "Eliminar Calificación"
        )

        self.btn_eliminar_calificacion.clicked.connect(
            self.eliminar_calificacion
        )

        layout.addWidget(
            self.btn_eliminar_calificacion
        )

        self.label_promedio = QLabel()

        self.label_promedio.setStyleSheet("""
            font-weight: bold;
        """)

        layout.addWidget(
            self.label_promedio
        )

        self.label_estado = QLabel()

        self.label_estado.setStyleSheet("""
            font-weight: bold;
        """)

        layout.addWidget(
            self.label_estado
        )

        self.setLayout(
            layout
        )

        self.cargar_datos()

    def cargar_datos(self):

        self.titulo.setText(
            self.estudiante.nombre_completo
        )

        self.label_id.setText(
            f"ID: {self.estudiante.id}"
        )

        self.label_grado.setText(
            f"Grado: {self.estudiante.grado}"
        )

        self.label_seccion.setText(
            f"Sección: {self.estudiante.seccion}"
        )

        self.tabla.clearContents()

        self.tabla.setRowCount(
            len(self.estudiante.calificaciones)
        )

        for fila, calificacion in enumerate(
            self.estudiante.calificaciones
        ):

            self.tabla.setItem(
                fila,
                0,
                QTableWidgetItem(
                    calificacion.materia
                )
            )

            self.tabla.setItem(
                fila,
                1,
                QTableWidgetItem(
                    str(calificacion.nota)
                )
            )

        promedio = calcular_promedio(
            self.estudiante
        )

        resultado = esta_aprobado(
            self.estudiante
        )

        if resultado is None:

            estado = "Sin notas"

        elif resultado:

            estado = "Aprobado"

        else:

            estado = "Reprobado"

        self.label_promedio.setText(
            f"Promedio: {promedio}"
        )

        self.label_estado.setText(
            f"Estado: {estado}"
        )

    def abrir_editar(self):

        self.ventana_editar = (
            EditarEstudianteWindow(
                self.estudiante
            )
        )

        self.ventana_editar.estudiante_actualizado.connect(
            self.actualizar_datos
        )

        self.ventana_editar.show()

    def actualizar_datos(self):

        estudiante_actualizado = (
            buscar_estudiante_por_id(
                self.estudiante.id
            )
        )

        if estudiante_actualizado:

            self.estudiante = (
                estudiante_actualizado
            )

            self.cargar_datos()

            if self.ventana_padre:

                self.ventana_padre.actualizar_tabla()

    def eliminar_estudiante_actual(self):

        respuesta = QMessageBox.question(
            self,
            "Confirmar eliminación",
            (
                f"¿Desea eliminar a "
                f"{self.estudiante.nombre_completo}?"
            ),
            QMessageBox.Yes |
            QMessageBox.No
        )

        if respuesta == QMessageBox.Yes:

            eliminar_estudiante(
                self.estudiante.id
            )

            if self.ventana_padre:

                self.ventana_padre.actualizar_tabla()

            QMessageBox.information(
                self,
                "Éxito",
                "Estudiante eliminado correctamente."
            )

            self.close()

    def editar_calificacion(self):

        fila = self.tabla.currentRow()

        if fila < 0:

            QMessageBox.warning(
                self,
                "Error",
                "Seleccione una calificación."
            )

            return

        calificacion = (
            self.estudiante.calificaciones[fila]
        )

        self.ventana_editar_calificacion = (
            EditarCalificacionWindow(
                calificacion
            )
        )

        self.ventana_editar_calificacion\
            .calificacion_actualizada.connect(
                self.guardar_cambios_calificacion
            )

        self.ventana_editar_calificacion.show()

    def guardar_cambios_calificacion(self):

        actualizar_estudiante(
            self.estudiante
        )

        self.cargar_datos()

        if self.ventana_padre:

            self.ventana_padre.actualizar_tabla()

    def eliminar_calificacion(self):

        fila = self.tabla.currentRow()

        if fila < 0:

            QMessageBox.warning(
                self,
                "Error",
                "Seleccione una calificación."
            )

            return

        calificacion = (
            self.estudiante.calificaciones[fila]
        )

        respuesta = QMessageBox.question(
            self,
            "Confirmar eliminación",
            (
                f"¿Eliminar la materia "
                f"{calificacion.materia}?"
            ),
            QMessageBox.Yes |
            QMessageBox.No
        )

        if respuesta == QMessageBox.Yes:

            self.estudiante.calificaciones.pop(
                fila
            )

            actualizar_estudiante(
                self.estudiante
            )

            self.cargar_datos()

            if self.ventana_padre:

                self.ventana_padre.actualizar_tabla()

    def regresar(self):

        if self.ventana_padre:

            self.ventana_padre.show()

        self.close()