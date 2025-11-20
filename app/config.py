class StyleConfig:
    SIDEBAR_BG = "#2c3e50"
    MAIN_BG = "#f4f6f9"
    ACCENT_COLOR = "#3498db"
    TEXT_COLOR = "#ecf0f1"
    CARD_BG = "#ffffff"
    STYLESHEET = f"""
        QMainWindow {{ background-color: {MAIN_BG}; }}
        
        /* Sidebar */
        QFrame#Sidebar {{ background-color: {SIDEBAR_BG}; border-radius: 0px; }}
        QPushButton#SidebarBtn {{
            background-color: transparent; color: {TEXT_COLOR};
            text-align: left; padding: 15px; font-size: 14px; border: none;
            border-left: 4px solid transparent;
        }}
        QPushButton#SidebarBtn:hover {{ background-color: #34495e; }}
        QPushButton#SidebarBtn:checked {{
            background-color: #34495e; border-left: 4px solid {ACCENT_COLOR}; font-weight: bold;
        }}
        
        /* Content */
        QLabel#PageTitle {{ font-size: 24px; font-weight: bold; color: #2c3e50; margin-bottom: 10px; }}
        QFrame#Card {{ background-color: {CARD_BG}; border-radius: 10px; border: 1px solid #e0e0e0; }}
        QLabel#CardTitle {{ color: #7f8c8d; font-size: 12px; }}
        QLabel#CardValue {{ color: #2c3e50; font-size: 28px; font-weight: bold; }}
    """