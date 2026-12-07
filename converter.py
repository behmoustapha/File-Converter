import ffmpeg
import sys
from pathlib import Path
from PyQt6.QtCore import pyqtSlot
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout, QLineEdit, QFileDialog

class appl(QWidget):
    def __init__(self):
        super().__init__()
        self.btn = QPushButton("Choisir un fichier")
        self.button = QPushButton("Convertir")
        layout = QVBoxLayout()
        layout.addWidget(self.btn)
        layout.addWidget(self.button)
        self.setLayout(layout)
        self.btn.clicked.connect(self.open_dialog)
        self.button.clicked.connect(self.convert)

        
    @pyqtSlot()
    def open_dialog(self):
        self.fname, _ = QFileDialog.getOpenFileName(self,"Open File","","All Files (*);; Python Files (*.py);; PNG Files (*.png)",)
        print(self.fname)
        if self.fname:
            self.name = self.fname.split("/")[-1]
            print(self.name)


    @pyqtSlot()
    def convert(self):
        self.out = QFileDialog.getExistingDirectory(self)
        print(self.out)
        (
            ffmpeg.input(f"{self.fname}")
            .output(f"{self.out}/{self.name}.mp3")
            .run()
        )

app = QApplication(sys.argv)
win = appl()
win.show()
sys.exit(app.exec())
