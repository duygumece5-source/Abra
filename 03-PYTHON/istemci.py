import sys
import zmq
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton, QListWidget, QMessageBox

context = zmq.Context()
soket = context.socket(zmq.REQ)
soket.connect("tcp://localhost:5555")

class Pencere(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Kütüphane")
        self.resize(350, 500)

        layout = QVBoxLayout()

        self.ara_kutu = QLineEdit()
        self.ara_kutu.setPlaceholderText("Kitap veya yazar ara")
        self.ara_btn = QPushButton("Ara")
        self.listele_btn = QPushButton("Listele")
        self.liste = QListWidget()

        self.ad_kutu = QLineEdit()
        self.ad_kutu.setPlaceholderText("Kitap Adı")
        self.yazar_kutu = QLineEdit()
        self.yazar_kutu.setPlaceholderText("Yazar")
        self.isbn_kutu = QLineEdit()
        self.isbn_kutu.setPlaceholderText("ISBN")
        self.adet_kutu = QLineEdit()
        self.adet_kutu.setPlaceholderText("Adet")
        self.ekle_btn = QPushButton("Ekle")

        self.islem_isbn = QLineEdit()
        self.islem_isbn.setPlaceholderText("İşlem yapılacak ISBN")
        self.uye_kutu = QLineEdit()
        self.uye_kutu.setPlaceholderText("Üye Adı")
        self.odunc_btn = QPushButton("Ödünç Al")
        self.iade_btn = QPushButton("İade Et")

        for w in [self.ara_kutu, self.ara_btn, self.listele_btn, self.liste,
                  self.ad_kutu, self.yazar_kutu, self.isbn_kutu, self.adet_kutu, self.ekle_btn,
                  self.islem_isbn, self.uye_kutu, self.odunc_btn, self.iade_btn]:
            layout.addWidget(w)

        self.setLayout(layout)

        self.listele_btn.clicked.connect(self.listele)
        self.ara_btn.clicked.connect(self.ara)
        self.ekle_btn.clicked.connect(self.ekle)
        self.odunc_btn.clicked.connect(self.odunc)
        self.iade_btn.clicked.connect(self.iade)

    def listele(self):
        soket.send_json({"islem": "listele"})
        cevap = soket.recv_json()
        self.liste.clear()
        for k in cevap["kitaplar"]:
            self.liste.addItem(f"{k['isbn']} - {k['ad']} ({k['yazar']}) - Adet: {k['adet']}")

    def ara(self):
        soket.send_json({"islem": "ara", "aranan": self.ara_kutu.text()})
        cevap = soket.recv_json()
        self.liste.clear()
        for k in cevap["kitaplar"]:
            self.liste.addItem(f"{k['isbn']} - {k['ad']} ({k['yazar']}) - Adet: {k['adet']}")

    def ekle(self):
        soket.send_json({
            "islem": "ekle",
            "ad": self.ad_kutu.text(),
            "yazar": self.yazar_kutu.text(),
            "isbn": self.isbn_kutu.text(),
            "adet": self.adet_kutu.text()
        })
        cevap = soket.recv_json()
        QMessageBox.information(self, "Durum", cevap["mesaj"])

    def odunc(self):
        soket.send_json({"islem": "odunc", "isbn": self.islem_isbn.text(), "uye": self.uye_kutu.text()})
        cevap = soket.recv_json()
        QMessageBox.information(self, "Durum", cevap["mesaj"])

    def iade(self):
        soket.send_json({"islem": "iade", "isbn": self.islem_isbn.text(), "uye": self.uye_kutu.text()})
        cevap = soket.recv_json()
        QMessageBox.information(self, "Durum", cevap["mesaj"])

app = QApplication(sys.argv)
p = Pencere()
p.show()
sys.exit(app.exec_())