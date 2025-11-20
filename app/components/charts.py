from PyQt6.QtWidgets import QFrame, QVBoxLayout
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from app.config import StyleConfig

class ChartWidget(QFrame):
    def __init__(self):
        super().__init__()
        self.setObjectName("Card")
        layout = QVBoxLayout()
        
        self.figure = Figure(figsize=(5, 4), dpi=100)
        self.canvas = FigureCanvas(self.figure)
        
        ax = self.figure.add_subplot(111)
        data = [10, 20, 15, 25, 30]
        labels = ['A', 'B', 'C', 'D', 'E']
        ax.bar(labels, data, color=StyleConfig.ACCENT_COLOR)
        ax.set_title("Sales Performance")
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        
        layout.addWidget(self.canvas)
        self.setLayout(layout)