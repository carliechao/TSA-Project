from PyQt5.QtWidgets import *
from PyQt5.QtGui import QPainter, QPen
from PyQt5.QtCore import Qt, QPoint

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("BluePrint - Learn Perspective Drawing!")
        self.setGeometry(0,0,1100,700)
        self.LessonsCompleted = 0
        self.setup_ui()

    def setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)

        main_layout = QHBoxLayout(central)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        


        # Sidebar
        sidebar = QWidget()
        sidebar.setFixedWidth(220)
        sidebar.setStyleSheet("background-color: #292638")
        side_layout = QVBoxLayout(sidebar)
        logo = QLabel("📐 BluePrint")
        logo.setStyleSheet(
            "color: white; font-size: 25px; font-weight: bold;"
        )
        side_layout.addWidget(logo)
        side_layout.addSpacing(30)
        buttons = [
                  "Dashboard",
                  "Lessons",
                  "Practice",
                  "Progress",
                ]
        for name in buttons:
            btn = QPushButton(name)
            #btn.setFixedHeight(45)
            btn.setStyleSheet("""
                QPushButton {
                    color: white;
                    background: blue;
                    text-align: left;
                    padding-left: 20px;
                    font-size: 15px;
                    border: none;
                }
            """)
            side_layout.addWidget(btn)
        main_layout.addWidget(sidebar)

        self.pages = QStackedWidget()

    