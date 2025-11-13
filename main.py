import sys

from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from pegawai import Pegawai
from jabatan import Jabatan
from pasien import Pasien
from wilayah import Wilayah
from pemeriksaanAwal import PemeriksaanAwal
from pemeriksaanLanjutan import PemeriksaanLanjutan

class halamanUtama(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        # variabel untuk menampung file main.ui
        fileformutama = QFile("form.ui")
        # setelah menampung main.ui dibuka dan tidak bisa di edit
        fileformutama.open(QFile.ReadOnly)
        # membuat objek loader Ui
        formloader = QUiLoader()
        self.formutama = formloader.load(fileformutama,self)
        self.setMenuBar(self.formutama.menuBar())
        self.resize(self.formutama.size())
        self.formutama.actPegawai.triggered.connect(self.bukapegawai)
        self.formutama.actJabatan.triggered.connect(self.bukajabatan)
        self.formutama.actPasien.triggered.connect(self.bukapasien)
        self.formutama.actWilayah.triggered.connect(self.bukawilayah)
        self.formutama.actPemeriksaanAwal.triggered.connect(self.bukapemeriksaanawal)
        self.formutama.actPemeriksaanLanjutan.triggered.connect(self.bukapemeriksaanlanjutan)

    def bukapegawai(self):
        self.formpegawai = Pegawai()
        self.formpegawai.show()

    def bukajabatan(self):
        self.formjabatan = Jabatan()
        self.formjabatan.show()

    def bukapasien(self):
        self.formpasien = Pasien()
        self.formpasien.show()

    def bukawilayah(self):
        self.formwilayah = Wilayah()
        self.formwilayah.show()

    def bukapemeriksaanawal(self):
        self.formpemeriksaanawal = PemeriksaanAwal()
        self.formpemeriksaanawal.show()

    def bukapemeriksaanlanjutan(self):
        self.formpemeriksaanlanjutan = PemeriksaanLanjutan()
        self.formpemeriksaanlanjutan.show()



if __name__ == "__main__":
    app = QApplication(sys.argv)
    widget = halamanUtama()
    widget.show()
    sys.exit(app.exec())
