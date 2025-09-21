import sys
#Librerias 
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QPushButton, QVBoxLayout, QHBoxLayout, QTextEdit, QMessageBox
)

# Clase principal de la aplicación
class GestionGastosEstudiante(QWidget):
    def __init__(self):
        super().__init__()

        # Título y tamaño de la ventana
        self.setWindowTitle("Gestión de Gastos Universitarios")
        self.setGeometry(300, 200, 450, 350)

        # Variable para acumular el total de gastos
        self.total = 0

        # ------------------ WIDGETS ------------------
        # Etiqueta y campo de texto para el concepto del gasto
        self.label_concepto = QLabel("Concepto del gasto (ej. comida, transporte, libros):")
        self.input_concepto = QLineEdit()

        # Etiqueta y campo de texto para el monto del gasto
        self.label_monto = QLabel("Monto en dólares ($):")
        self.input_monto = QLineEdit()

        # Botones de acción
        self.boton_agregar = QPushButton("Agregar Gasto")
        self.boton_limpiar = QPushButton("Reiniciar Registro")

        # Caja de texto donde se mostrarán todos los gastos registrados
        self.lista_gastos = QTextEdit()
        self.lista_gastos.setReadOnly(True)  # Solo lectura (el usuario no puede escribir ahí)

        # Etiqueta para mostrar el total acumulado
        self.total_label = QLabel("Total gastado hasta ahora: $0.00")

        # ------------------ LAYOUTS ------------------
        # Organizar los elementos en la ventana
        layout = QVBoxLayout()  # Layout principal en forma vertical

        # Primera fila: Concepto
        fila1 = QHBoxLayout()
        fila1.addWidget(self.label_concepto)
        fila1.addWidget(self.input_concepto)

        # Segunda fila: Monto
        fila2 = QHBoxLayout()
        fila2.addWidget(self.label_monto)
        fila2.addWidget(self.input_monto)

        # Fila de botones
        fila_botones = QHBoxLayout()
        fila_botones.addWidget(self.boton_agregar)
        fila_botones.addWidget(self.boton_limpiar)

        # Agregar filas y widgets al layout principal
        layout.addLayout(fila1)
        layout.addLayout(fila2)
        layout.addLayout(fila_botones)
        layout.addWidget(QLabel("Registro de gastos del estudiante:"))
        layout.addWidget(self.lista_gastos)
        layout.addWidget(self.total_label)

        # Establecer el layout en la ventana
        self.setLayout(layout)

        # ------------------ EVENTOS ------------------
        # Conectar los botones con sus funciones
        self.boton_agregar.clicked.connect(self.agregar_gasto)
        self.boton_limpiar.clicked.connect(self.limpiar_gastos)

    # ------------------ MÉTODOS ------------------

    def agregar_gasto(self):
        """Agrega un gasto al registro y actualiza el total"""
        concepto = self.input_concepto.text().strip()  # Se obtiene el texto del concepto
        try:
            monto = float(self.input_monto.text())  # Se convierte el monto a número decimal
            if monto <= 0:
                raise ValueError  # No se aceptan valores negativos o cero

            # Sumar al total
            self.total += monto
            # Mostrar el gasto en la lista
            self.lista_gastos.append(f"{concepto}: ${monto:.2f}")
            # Actualizar el total mostrado
            self.total_label.setText(f"Total gastado hasta ahora: ${self.total:.2f}")

            # Limpiar los campos de entrada
            self.input_concepto.clear()
            self.input_monto.clear()

        except ValueError:
            # Si el monto no es válido (texto vacío o letras), mostrar advertencia
            QMessageBox.warning(self, "Error", "Ingrese un monto válido en números.")

    def limpiar_gastos(self):
        """Limpia todos los registros de gastos y reinicia el total"""
        self.lista_gastos.clear()  # Borra el historial de gastos
        self.total = 0  # Reinicia el total
        self.total_label.setText("Total gastado hasta ahora: $0.00")  # Reinicia el texto


# ------------------ PROGRAMA PRINCIPAL ------------------
if __name__ == "__main__":
    app = QApplication(sys.argv)  # Crear la aplicación
    ventana = GestionGastosEstudiante()  # Crear la ventana principal
    ventana.show()  # Mostrar la ventana
    sys.exit(app.exec_())  # Ejecutar la app hasta que se cierre
