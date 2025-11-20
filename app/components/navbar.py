from PyQt6.QtWidgets import QFrame, QHBoxLayout, QLabel, QPushButton, QWidget
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QCursor

class Navbar(QFrame):
    def __init__(self):
        super().__init__()
        self.setFixedHeight(60) # ความสูงมาตรฐาน Navbar
        self.setStyleSheet("background-color: #ffffff; border-bottom: 1px solid #e0e0e0;")
        
        layout = QHBoxLayout(self)
        layout.setContentsMargins(20, 0, 20, 0)
        
        # 1. Toggle Button (ย้ายมาจาก Sidebar)
        self.toggle_btn = QPushButton("☰")
        self.toggle_btn.setFixedSize(40, 40)
        self.toggle_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.toggle_btn.setStyleSheet("""
            QPushButton { border: none; font-size: 24px; color: #2c3e50; }
            QPushButton:hover { color: #3498db; }
        """)
        
        # 2. Brand / Title
        title = QLabel("My Dashboard")
        title.setStyleSheet("font-size: 18px; font-weight: bold; color: #2c3e50; margin-left: 10px;")
        
        layout.addWidget(self.toggle_btn)
        layout.addWidget(title)
        layout.addStretch()
        
        # 3. Right Side Items (User Profile example)
        user_profile = QLabel("Admin User 👤")
        user_profile.setStyleSheet("color: #7f8c8d; font-size: 14px;")
        layout.addWidget(user_profile)