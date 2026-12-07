import ffmpeg
import sys
from pathlib import Path
from PyQt6.QtCore import pyqtSlot
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout, QLineEdit, QFileDialog, QComboBox

class appl(QWidget):
    def __init__(self):
        super().__init__()
        self.btn = QPushButton("Choisir un fichier")
        self.button = QPushButton("Convertir")
        self.menu = QComboBox()
        self.menu.addItems(["gif", "mp3","mp4","wav" "webp", "jpg", "jpeg"])
        layout = QVBoxLayout()
        layout.addWidget(self.btn)
        layout.addWidget(self.menu)
        layout.addWidget(self.button)
        

        self.setLayout(layout)
        self.btn.clicked.connect(self.open_dialog)
        self.button.clicked.connect(self.convert)
        
        
    @pyqtSlot()
    def open_dialog(self):
        self.fname, _ = QFileDialog.getOpenFileName(self,"Open File","","All Files (*);; Python Files (*.py);; PNG Files (*.png)",)
        self.path = Path(self.fname)


    @pyqtSlot()
    def convert(self):
        self.out = QFileDialog.getExistingDirectory(self)
        self.format = self.menu.currentText()
        (
            ffmpeg.input(f"{self.fname}")
            .output(f"{self.out}/{self.path.stem}.{self.format}")
            .run()
        )

app = QApplication(sys.argv)
win = appl()
win.show()
sys.exit(app.exec())
