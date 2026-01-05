import sys
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                               QHBoxLayout, QTextEdit, QLineEdit, QPushButton, QLabel)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QColor

class ChatbotWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("J.A.R.V.I.S - AI Chatbot")
        self.resize(500, 600)
        self.setStyleSheet("background-color: rgb(10, 14, 20); color: #DCECFB;")

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)

        # Header
        header = QLabel("AI CHAT INTERFACE")
        header.setAlignment(Qt.AlignCenter)
        header.setStyleSheet("font-size: 18px; font-weight: bold; color: rgb(60, 200, 255); margin-bottom: 10px;")
        layout.addWidget(header)

        # Chat Area
        self.chat_display = QTextEdit()
        self.chat_display.setReadOnly(True)
        self.chat_display.setStyleSheet("""
            QTextEdit {
                background-color: rgba(20, 30, 45, 200);
                border: 1px solid rgb(60, 120, 180);
                border-radius: 5px;
                padding: 10px;
                font-size: 14px;
            }
        """)
        layout.addWidget(self.chat_display)

        # Input Area
        input_layout = QHBoxLayout()
        self.input_field = QLineEdit()
        self.input_field.setPlaceholderText("Type a message...")
        self.input_field.setStyleSheet("""
            QLineEdit {
                background-color: rgba(25, 45, 70, 200);
                border: 1px solid rgb(60, 120, 180);
                border-radius: 5px;
                padding: 8px;
                color: white;
            }
        """)
        self.input_field.returnPressed.connect(self.send_message)
        input_layout.addWidget(self.input_field)

        send_btn = QPushButton("SEND")
        send_btn.setFixedWidth(80)
        send_btn.clicked.connect(self.send_message)
        send_btn.setStyleSheet("""
            QPushButton {
                background-color: rgb(60, 200, 255);
                color: rgb(10, 14, 20);
                border-radius: 5px;
                padding: 8px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: rgb(100, 220, 255);
            }
        """)
        input_layout.addWidget(send_btn)

        layout.addLayout(input_layout)
        
        # Initial Message
        self.append_message("System", "Chat interface initialized. How can I help you, sir?")

    def send_message(self):
        text = self.input_field.text().strip()
        if not text:
            return
        
        self.append_message("You", text)
        self.input_field.clear()
        
        # Mock Response (In a real app, this would connect to the agent)
        # For now, just a placeholder response
        self.append_message("J.A.R.V.I.S", f"Processing: {text} (Feature not fully connected)")

    def append_message(self, sender, message):
        color = "#3CC8FF" if sender == "J.A.R.V.I.S" or sender == "System" else "#FFFFFF"
        self.chat_display.append(f"<b style='color:{color}'>{sender}:</b> {message}<br>")

def main():
    app = QApplication(sys.argv)
    window = ChatbotWindow()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
