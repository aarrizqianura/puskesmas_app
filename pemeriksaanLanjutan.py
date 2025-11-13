# This Python file uses the following encoding: utf-8
import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from crudDb import CrudDb

class PemeriksaanLanjutan(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        file_ui = QFile("pemeriksaanLanjutan.ui")
        file_ui.open(QFile.ReadOnly)
        loader = QUiLoader()
        self.formPemeriksaanLanjutan = loader.load(file_ui, self)
        self.setCentralWidget(self.formPemeriksaanLanjutan)
        file_ui.close()
        self.crud = CrudDb()
        self.formPemeriksaanLanjutan.btnSimpan.clicked.connect(self.doSimpanPemeriksaanLanjutan)
        self.formPemeriksaanLanjutan.btnUbah.clicked.connect(self.doUbahPemeriksaanLanjutan)
        self.formPemeriksaanLanjutan.btnHapus.clicked.connect(self.doHapusPemeriksaanLanjutan)

    def doSimpanPemeriksaanLanjutan(self):
        tempID = self.formPemeriksaanLanjutan.txtID.text()
        tempPegawai = self.formPemeriksaanLanjutan.cmbPegawai.currentData()
        tempPAwal = self.formPemeriksaanLanjutan.cmbPAwal.currentData()
        tempKunjungan = self.formPemeriksaanLanjutan.txtKunjunganIbu.text()
        tempPenolong = self.formPemeriksaanLanjutan.txtPenolong.text()
        tempStatus = self.formPemeriksaanLanjutan.txtStatus.text()
        tempBBL = self.formPemeriksaanLanjutan.spnBB.text()
        tempJK = self.formPemeriksaanLanjutan.cmbJK.currentText()
        tempNifas = self.formPemeriksaanLanjutan.dtNifas.text()
        tempKetHamil = self.formPemeriksaanLanjutan.txtKetKehamilan.text()
        tempTimbang = self.formPemeriksaanLanjutan.txtTimbang.text()
        tempImunisasi = self.formPemeriksaanLanjutan.txtImunisasi.text()
        tempKetMeninggal = self.formPemeriksaanLanjutan.txtMeninggal()
        tempKetBayi = self.formPemeriksaanLanjutan.txtKetBayi.text()
        tempTumbuhBalita = self.formPemeriksaanLanjutan.txtPertumbuhan.text()
        tempKetBalita = self.formPemeriksaanLanjutan.txtKetBalita.text()
        tempKunjunganKB = self.formPemeriksaanLanjutan.spnKunjunganKB()
        tempKetKb = self.formPemeriksaanLanjutan.txtKetKB.text()
        self.crud.simpanPemeriksaanLanjutan(tempID, tempPegawai,tempPAwal, tempKunjungan, tempPenolong,tempStatus,tempBBL,tempJK,tempNifas,tempImunisasi,tempKetMeninggal,tempKetHamil,tempTimbang,tempKetBayi,tempTumbuhBalita,tempKetBalita,tempKunjunganKB,tempKetKb)

    def doUbahPemeriksaanLanjutan(self):
        tempID = self.formPemeriksaanLanjutan.txtID.text()
        tempPegawai = self.formPemeriksaanLanjutan.cmbPegawai.currentData()
        tempPAwal = self.formPemeriksaanLanjutan.cmbPAwal.currentData()
        tempKunjungan = self.formPemeriksaanLanjutan.txtKunjunganIbu.text()
        tempPenolong = self.formPemeriksaanLanjutan.txtPenolong.text()
        tempStatus = self.formPemeriksaanLanjutan.txtStatus.text()
        tempBBL = self.formPemeriksaanLanjutan.spnBB.text()
        tempJK = self.formPemeriksaanLanjutan.cmbJK.currentText()
        tempNifas = self.formPemeriksaanLanjutan.dtNifas.text()
        tempKetHamil = self.formPemeriksaanLanjutan.txtKetKehamilan.text()
        tempTimbang = self.formPemeriksaanLanjutan.txtTimbang.text()
        tempImunisasi = self.formPemeriksaanLanjutan.txtImunisasi.text()
        tempKetMeninggal = self.formPemeriksaanLanjutan.txtMeninggal()
        tempKetBayi = self.formPemeriksaanLanjutan.txtKetBayi.text()
        tempTumbuhBalita = self.formPemeriksaanLanjutan.txtPertumbuhan.text()
        tempKetBalita = self.formPemeriksaanLanjutan.txtKetBalita.text()
        tempKunjunganKB = self.formPemeriksaanLanjutan.spnKunjunganKB()
        tempKetKb = self.formPemeriksaanLanjutan.txtKetKB.text()
        self.crud.ubahPemeriksaanLanjutan(tempID, tempPegawai,tempPAwal, tempKunjungan, tempPenolong,tempStatus,tempBBL,tempJK,tempNifas,tempImunisasi,tempKetMeninggal,tempKetHamil,tempTimbang,tempKetBayi,tempTumbuhBalita,tempKetBalita,tempKunjunganKB,tempKetKb)

    def doHapusPemeriksaanLanjutan(self):
        tempID = self.formPemeriksaanLanjutan.txtID.text()
        self.crud.hapusPemeriksaanLanjutan(tempID)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PemeriksaanLanjutan()
    window.show()
    sys.exit(app.exec())
