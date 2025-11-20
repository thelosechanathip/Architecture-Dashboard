import sys
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QHBoxLayout, QComboBox
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

class AnalyticsPage(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        
        # 1. Header Section
        header_layout = QHBoxLayout()
        
        title = QLabel("Analytics & Trends")
        title.setStyleSheet("font-size: 24px; font-weight: bold; color: #2c3e50;")
        
        # Filter Dropdown (ตัวอย่างการใส่ Filter)
        period_filter = QComboBox()
        period_filter.addItems(["Last 7 Days", "Last Month", "Last Year"])
        period_filter.setFixedSize(120, 30)
        
        header_layout.addWidget(title)
        header_layout.addStretch()
        header_layout.addWidget(period_filter)
        
        layout.addLayout(header_layout)
        layout.addSpacing(20)
        
        # 2. Add Line Chart
        # เราสร้างกราฟไว้ในหน้านี้เลยเพื่อให้เห็นความต่างจาก Dashboard
        self.chart = FigureCanvas(Figure(figsize=(5, 4), dpi=100))
        self.ax = self.chart.figure.add_subplot(111)
        self.plot_data()
        
        layout.addWidget(self.chart)
        
        # Description
        desc = QLabel("This chart shows the user growth trend over the selected period.")
        desc.setStyleSheet("color: #7f8c8d; margin-top: 10px;")
        layout.addWidget(desc)
        
        layout.addStretch()
        self.setLayout(layout)

    def plot_data(self):
        """ฟังก์ชันสำหรับวาดกราฟเส้น"""
        x = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
        y = [12, 19, 15, 25, 32, 30, 45]
        
        self.ax.clear()
        # วาดกราฟเส้นพร้อมจุด (marker)
        self.ax.plot(x, y, marker='o', color='#3498db', linewidth=2)
        
        self.ax.set_title("Weekly User Activity")
        self.ax.grid(True, linestyle='--', alpha=0.6)
        self.ax.spines['top'].set_visible(False)
        self.ax.spines['right'].set_visible(False)
        self.chart.draw()