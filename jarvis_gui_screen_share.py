import sys
import pyautogui
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                               QLabel, QPushButton)
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QPixmap, QImage

class ScreenVisionWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("J.A.R.V.I.S - Screen Vision")
        self.resize(800, 500)
        self.setStyleSheet("background-color: rgb(10, 14, 20); color: #DCECFB;")

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)

        # Header
        header = QLabel("SCREEN VISION STREAM")
        header.setAlignment(Qt.AlignCenter)
        header.setStyleSheet("font-size: 16px; font-weight: bold; color: rgb(255, 110, 90); margin-bottom: 5px;")
        layout.addWidget(header)

        # Screen Preview
        self.preview_label = QLabel("Initializing Capture...")
        self.preview_label.setAlignment(Qt.AlignCenter)
        self.preview_label.setStyleSheet("border: 2px solid rgb(255, 110, 90); border-radius: 5px; background: black;")
        layout.addWidget(self.preview_label, 1)

        # Controls
        self.pause_btn = QPushButton("PAUSE STREAM")
        self.pause_btn.clicked.connect(self.toggle_stream)
        self.pause_btn.setStyleSheet("""
            QPushButton {
                background-color: rgba(255, 110, 90, 20);
                border: 1px solid rgb(255, 110, 90);
                color: rgb(255, 110, 90);
                padding: 8px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: rgba(255, 110, 90, 50);
            }
        """)
        layout.addWidget(self.pause_btn)

        # Timer for updating screen capture
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_frame)
        self.timer.start(100) # Update every 100ms
        self.streaming = True

    def toggle_stream(self):
        if self.streaming:
            self.timer.stop()
            self.pause_btn.setText("RESUME STREAM")
            self.streaming = False
        else:
            self.timer.start(100)
            self.pause_btn.setText("PAUSE STREAM")
            self.streaming = True

    def update_frame(self):
        try:
            # Capture screen
            screenshot = pyautogui.screenshot()
            # Resize for preview (efficiency)
            screenshot = screenshot.resize((800, 450))
            
            # Convert to QImage
            # Pyautogui returns RGB, QImage needs RGB
            img_data = screenshot.tobytes("raw", "RGB")
            q_img = QImage(img_data, screenshot.size[0], screenshot.size[1], QImage.Format_RGB888)
            
            self.preview_label.setPixmap(QPixmap.fromImage(q_img))
        except Exception as e:
            self.preview_label.setText(f"Error: {str(e)}")

def main():
    app = QApplication(sys.argv)
    window = ScreenVisionWindow()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
