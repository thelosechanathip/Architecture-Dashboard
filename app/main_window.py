from PyQt6.QtWidgets import (QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, 
                             QFrame, QStackedWidget, QPushButton)
from PyQt6.QtCore import Qt, QPropertyAnimation, QEasingCurve
from app.config import StyleConfig
from app.components.navbar import Navbar
from app.pages.dashboard import DashboardPage
from app.pages.analytics import AnalyticsPage
from app.pages.settings import SettingsPage

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Full Height Sidebar Dashboard")
        self.resize(1100, 750)
        
        # --- 1. Main Structure Setup ---
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        
        # Root Layout เป็นแนวนอน (ซ้าย: Sidebar | ขวา: ส่วนเนื้อหา)
        root_layout = QHBoxLayout(main_widget)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)
        
        # --- 2. Create Sidebar (Left Side) ---
        self.init_sidebar()
        root_layout.addWidget(self.sidebar)
        
        # --- 3. Create Right Container (Right Side) ---
        # ส่วนขวามือต้องเป็น container ที่เก็บ Navbar(บน) และ Content(ล่าง)
        right_container = QWidget()
        right_layout = QVBoxLayout(right_container)
        right_layout.setContentsMargins(0, 0, 0, 0)
        right_layout.setSpacing(0)
        
        # 3.1 Add Navbar to Top of Right Container
        self.navbar = Navbar()
        right_layout.addWidget(self.navbar)
        
        # 3.2 Add Content Area to Bottom of Right Container
        self.init_content()
        right_layout.addWidget(self.content_area)
        
        # Add Right Container to Root Layout
        root_layout.addWidget(right_container)
        
        # --- 4. Logic & Styling ---
        # เชื่อมปุ่ม Toggle จาก Navbar เพื่อสั่งย่อ/ขยาย Sidebar ที่อยู่ด้านซ้าย
        self.navbar.toggle_btn.clicked.connect(self.toggle_sidebar)
        
        self.setStyleSheet(StyleConfig.STYLESHEET)

    def init_sidebar(self):
        self.sidebar = QFrame()
        self.sidebar.setObjectName("Sidebar")
        
        # Sidebar Config
        self.sidebar_expanded_width = 220
        self.sidebar_collapsed_width = 60
        
        # ตั้งค่า Width เริ่มต้น
        self.sidebar.setFixedWidth(self.sidebar_expanded_width)
        self.sidebar.setMinimumWidth(self.sidebar_expanded_width)
        self.sidebar.setMaximumWidth(self.sidebar_expanded_width)
        
        self.sidebar_layout = QVBoxLayout(self.sidebar)
        self.sidebar_layout.setContentsMargins(0, 20, 0, 20)
        self.sidebar_layout.setSpacing(10)
        
        # เพิ่ม Logo หรือชื่อแอพไว้ที่หัว Sidebar (เพราะ Navbar ไม่ได้คลุม Sidebar แล้ว)
        self.sidebar_label = QPushButton("  MY APP")
        self.sidebar_label.setStyleSheet("border:none; color: white; font-size: 18px; font-weight: bold; text-align: left; padding-left: 15px;")
        self.sidebar_label.setFixedHeight(50)
        self.sidebar_layout.addWidget(self.sidebar_label)
        
        # เมนูต่างๆ
        self.add_sidebar_btn("🏠  Dashboard", 0)
        self.add_sidebar_btn("📈  Analytics", 1)
        self.add_sidebar_btn("⚙️  Settings", 2)
        
        self.sidebar_layout.addStretch()

    def init_content(self):
        self.content_area = QStackedWidget()
        self.content_area.addWidget(DashboardPage())
        self.content_area.addWidget(AnalyticsPage())
        self.content_area.addWidget(SettingsPage())

    def add_sidebar_btn(self, text, index):
        btn = QPushButton(text)
        btn.setObjectName("SidebarBtn")
        btn.setCheckable(True)
        btn.setAutoExclusive(True)
        btn.setCursor(Qt.CursorShape.PointingHandCursor)
        if index == 0: btn.setChecked(True)
        btn.clicked.connect(lambda checked, idx=index: self.content_area.setCurrentIndex(idx))
        self.sidebar_layout.addWidget(btn)

    def toggle_sidebar(self):
        width = self.sidebar.width()
        
        if width == self.sidebar_expanded_width:
            new_width = self.sidebar_collapsed_width
            self.sidebar_label.hide() # ซ่อน Logo ตอนพับ
        else:
            new_width = self.sidebar_expanded_width
            self.sidebar_label.show() # แสดง Logo ตอนกาง
            
        self.anim = QPropertyAnimation(self.sidebar, b"minimumWidth")
        self.anim.setDuration(250)
        self.anim.setStartValue(width)
        self.anim.setEndValue(new_width)
        self.anim.setEasingCurve(QEasingCurve.Type.InOutCubic)
        self.anim.start()
        
        self.anim_2 = QPropertyAnimation(self.sidebar, b"maximumWidth")
        self.anim_2.setDuration(250)
        self.anim_2.setStartValue(width)
        self.anim_2.setEndValue(new_width)
        self.anim_2.setEasingCurve(QEasingCurve.Type.InOutCubic)
        self.anim_2.start()