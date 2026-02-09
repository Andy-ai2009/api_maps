import sys
import requests

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap, QImage
from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout


API_KEY = "f3a0fe3a-b07e-4840-a1da-06f18b2ddf13"
MAP_API_SERVER = "https://static-maps.yandex.ru/v1"


class MapWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.lon = 30.314130
        self.lat = 59.938630
        self.spn_x = 0.02
        self.spn_y = 0.02

        self.setWindowTitle("Карта по координатам")
        self.resize(800, 600)

        self.image_label = QLabel()
        self.image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        layout = QVBoxLayout()
        layout.addWidget(self.image_label)
        self.setLayout(layout)

        self.load_map()

    def load_map(self):
        params = {
            "ll": f"{self.lon},{self.lat}",
            "spn": f"{self.spn_x},{self.spn_y}",
            "apikey": API_KEY,
            "l": "map",
        }
        response = requests.get(MAP_API_SERVER, params=params, timeout=10)

        image = QImage.fromData(response.content)

        pixmap = QPixmap.fromImage(image)
        self.image_label.setPixmap(pixmap)
        self.image_label.setScaledContents(True)


def main():
    app = QApplication(sys.argv)
    w = MapWindow()
    w.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
