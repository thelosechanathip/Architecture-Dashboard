from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QLabel, QFormLayout, 
                             QLineEdit, QCheckBox, QPushButton, QFrame, QMessageBox)

class SettingsPage(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        
        # Title
        title = QLabel("System Settings")
        title.setStyleSheet("font-size: 24px; font-weight: bold; color: #2c3e50; margin-bottom: 10px;")
        layout.addWidget(title)
        
        # Container for settings form
        form_container = QFrame()
        form_container.setStyleSheet("background-color: white; border-radius: 10px; border: 1px solid #e0e0e0;")
        form_layout_wrapper = QVBoxLayout(form_container)
        form_layout_wrapper.setContentsMargins(30, 30, 30, 30)
        
        # Form Layout
        form_layout = QFormLayout()
        form_layout.setSpacing(20)
        
        # Inputs
        self.username_input = QLineEdit("admin")
        self.email_input = QLineEdit("admin@company.com")
        self.api_key_input = QLineEdit()
        self.api_key_input.setPlaceholderText("Enter your API Key")
        self.api_key_input.setEchoMode(QLineEdit.EchoMode.Password) # ซ่อนตัวอักษร
        
        self.dark_mode_cb = QCheckBox("Enable Dark Mode")
        self.notif_cb = QCheckBox("Enable Email Notifications")
        self.notif_cb.setChecked(True)
        
        # Add rows to form
        form_layout.addRow("Username:", self.username_input)
        form_layout.addRow("Email:", self.email_input)
        form_layout.addRow("API Key:", self.api_key_input)
        form_layout.addRow("Display:", self.dark_mode_cb)
        form_layout.addRow("Notifications:", self.notif_cb)
        
        form_layout_wrapper.addLayout(form_layout)
        layout.addWidget(form_container)
        
        layout.addSpacing(20)
        
        # Buttons
        btn_save = QPushButton("Save Changes")
        btn_save.setFixedSize(150, 40)
        btn_save.setStyleSheet("""
            background-color: #2ecc71; color: white; font-weight: bold; border-radius: 5px;
        """)
        btn_save.clicked.connect(self.save_settings)
        
        layout.addWidget(btn_save)
        layout.addStretch()
        self.setLayout(layout)

    def save_settings(self):
        # ตัวอย่างฟังก์ชันกดปุ่ม Save
        print(f"Saved: {self.username_input.text()}, DarkMode: {self.dark_mode_cb.isChecked()}")
        QMessageBox.information(self, "Success", "Settings have been saved successfully!")