# Realizado por: [Jesus Colmenares]
# Fecha: 2025-06-09
# Descripción: Este script crea una aplicación de escritorio con PyQt5 que permite ingresar pares ordenados
# y visualiza un grafo basado en esos pares utilizando NetworkX y Matplotlib.
# Script realizado para Matematicas Discretas.
# Universidad Nacional Experimental de Guayana

import sys
from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import *
import networkx as nx
import re
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure


class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Sistema De Grafos")
        self.setFixedSize(600,900)
        self.setStyleSheet("background-color: #232946;")

        self.titulo = QLabel("Grafos", self)
        self.line_edit = QLineEdit(self)
        self.boton = QPushButton("Verificar", self)

        self.initUI()

    def initUI(self):
        # Título
        self.titulo.setFont(QFont("Arial", 40, QFont.Bold))
        self.titulo.setStyleSheet("color: #eebbc3;")
        self.titulo.setAlignment(Qt.AlignCenter)
        self.titulo.setGeometry(0, 30, 600, 60)

        # LineEdit
        self.line_edit.setGeometry(100, 150, 400, 50)
        self.line_edit.setStyleSheet("""
            QLineEdit {
                font-size: 22px;
                font-family: Arial;
                padding: 10px;
                border-radius: 10px;
                border: 2px solid #eebbc3;
                background: #121629;
                color: #fffffe;
            }
            QLineEdit:focus {
                border: 2px solid #a3cef1;
            }
        """)
        self.line_edit.setPlaceholderText("Ingresa los pares ordenados")

        # Botón
        self.boton.setGeometry(100, 230, 120, 45)
        self.boton.setStyleSheet("""
            QPushButton {
                background-color: #eebbc3;
                color: #232946;
                font-size: 20px;
                font-family: Arial;
                border-radius: 10px;
                font-weight: bold;
                border: 2px solid #a3cef1;
                margin-right: 10px;
            }
            QPushButton:hover {
                background-color: #a3cef1;
                color: #232946;
                border: 2px solid #eebbc3;
            }
        """)
        self.boton.clicked.connect(self.ingreso)

        # Botón para graficar
        self.graficar_btn = QPushButton("Graficar", self)
        self.graficar_btn.setGeometry(240, 230, 120, 45)
        self.graficar_btn.setStyleSheet("""
            QPushButton {
                background-color: #eebbc3;
                color: #232946;
                font-size: 20px;
                font-family: Arial;
                border-radius: 10px;
                font-weight: bold;
                border: 2px solid #a3cef1;
                margin-right: 10px;
            }
            QPushButton:hover {
                background-color: #a3cef1;
                color: #232946;
                border: 2px solid #eebbc3;
            }
        """)
        self.graficar_btn.clicked.connect(self.graficar_grafo)

        # Widget para mostrar el grafo
        self.grafo_frame = QFrame(self)
        self.grafo_frame.setGeometry(50, 500, 500, 350)
        self.grafo_frame.setStyleSheet("background-color: #121629; border-radius: 10px;")
        self.grafo_layout = QVBoxLayout(self.grafo_frame)
        self.grafo_layout.setContentsMargins(0, 0, 0, 0)
        self.grafo_frame.setLayout(self.grafo_layout)
        self.canvas = None

        # Label para mostrar el resultado
        self.resultado_label = QLabel("", self)
        self.resultado_label.setGeometry(10, 300, 600, 50)
        self.resultado_label.setStyleSheet("color: #eebbc3; font-size: 22px; font-family: Arial;")
        self.resultado_label.setAlignment(Qt.AlignCenter)

        # Botón limpiar
        self.limpiar_btn = QPushButton("Limpiar", self)
        self.limpiar_btn.setGeometry(380, 230, 120, 45)
        self.limpiar_btn.setStyleSheet("""
            QPushButton {
                background-color: #eebbc3;
                color: #232946;
                font-size: 20px;
                font-family: Arial;
                border-radius: 10px;
                font-weight: bold;
                border: 2px solid #a3cef1;
                margin-right: 10px;
            }
            QPushButton:hover {
                background-color: #a3cef1;
                color: #232946;
                border: 2px solid #eebbc3;
            }
        """)
        self.limpiar_btn.clicked.connect(self.limpiar_todo)

    def ingreso(self):
        texto = self.line_edit.text().strip()
        if not texto:
            self.resultado_label.setText("Por favor, ingresa al menos un par ordenado.")
            return
        # Buscar todos los pares del tipo (a,b) donde a y b pueden ser números o letras
        pares = re.findall(r'\(\s*[^,\s]+\s*,\s*[^)\s]+\s*\)', texto)
        if not pares:
            self.resultado_label.setText("Formato invalido. Usa el formato (a,b), (c,d), ...")
            return
        self.resultado_label.setText(f"Pares ingresados válidos: {', '.join(pares)}")
       

    def graficar_grafo(self):
        texto = self.line_edit.text().strip()
        if not texto:
            self.resultado_label.setText("Por favor, ingresa al menos un par ordenado.")
            return
        pares = re.findall(r'\(\s*[^,\s]+\s*,\s*[^)\s]+\s*\)', texto)
        if not pares:
            self.resultado_label.setText("Formato invalido. Usa el formato (a,b), (c,d), ...")
            return
        aristas = []
        for par in pares:
            try:
                a, b = par.strip('()').split(',')
                a, b = a.strip(), b.strip()
                aristas.append((a, b))
            except Exception:
                continue
        if not aristas:
            self.resultado_label.setText("No se pudieron procesar los pares.")
            return
        G = nx.Graph()
        G.add_edges_from(aristas)
        # Limpiar canvas anterior si existe
        if self.canvas:
            self.grafo_layout.removeWidget(self.canvas)
            self.canvas.setParent(None)
            self.canvas = None
        # Crear nueva figura y canvas
        fig = Figure(figsize=(6, 4.5))
        ax = fig.add_subplot(111)
        ax.set_facecolor('#121629')
        fig.patch.set_facecolor('#121629')
        nx.draw(G, with_labels=True, node_color='#eebbc3', edge_color='#a3cef1', font_weight='bold', font_color='#232946', ax=ax)
        ax.set_title('Grafo generado', color='#eebbc3')
        ax.tick_params(left=False, bottom=False, labelleft=False, labelbottom=False)
        self.canvas = FigureCanvas(fig)
        self.grafo_layout.addWidget(self.canvas)
        # Mostrar información del grafo
        info = f'Nodos: {G.number_of_nodes()} | Aristas: {G.number_of_edges()}'
        try:
            if nx.is_connected(G):
                info += ' | Grafo conexo'
            else:
                info += ' | Grafo no conexo'
        except nx.NetworkXError:
            info += ' | Grafo no conexo'
        self.resultado_label.setText(info)

    def limpiar_todo(self):
        self.line_edit.clear()
        self.resultado_label.setText("")
        if self.canvas:
            self.grafo_layout.removeWidget(self.canvas)
            self.canvas.setParent(None)
            self.canvas = None


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = VentanaPrincipal()
    window.show()
    sys.exit(app.exec_())
