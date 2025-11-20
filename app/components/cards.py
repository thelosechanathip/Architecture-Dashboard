from PyQt6.QtWidgets import QFrame, QVBoxLayout, QHBoxLayout, QLabel
from PyQt6.QtGui import QFont

class StatCard(QFrame):
    def __init__(self, title, value, icon_text="📊"):
        super().__init__()
        self.setObjectName("Card")
        self.setFixedHeight(120)
        
        layout = QVBoxLayout()
        
        # Header
        top_layout = QHBoxLayout()
        icon_label = QLabel(icon_text)
        icon_label.setFont(QFont("Segoe UI Emoji", 18))
        title_label = QLabel(title)
        title_label.setObjectName("CardTitle")
        
        top_layout.addWidget(icon_label)
        top_layout.addWidget(title_label)
        top_layout.addStretch()
        
        # Value
        value_label = QLabel(value)
        value_label.setObjectName("CardValue")
        
        layout.addLayout(top_layout)
        layout.addWidget(value_label)
        self.setLayout(layout)