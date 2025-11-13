# This Python file uses the following encoding: utf-8
import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from crudDb import CrudDb

class PemeriksaanAwal(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        file_ui = QFile("pemeriksaanAwal.ui")
        file_ui.open(QFile.ReadOnly)
        loader = QUiLoader()
        self.formPemeriksaanAwal = loader.load(file_ui, self)
        self.setCentralWidget(self.formPemeriksaanAwal)
        file_ui.close()
        self.crud = CrudDb()
        self.formPemeriksaanAwal.btnSimpan.clicked.connect(self.doSimpanPemeriksaanAwal)
        self.formPemeriksaanAwal.btnUbah.clicked.connect(self.doUbahPemeriksaanAwal)
        self.formPemeriksaanAwal.btnHapus.clicked.connect(self.doHapusPemeriksaanAwal)

    def doSimpanPemeriksaanAwal(self):
        tempID = self.formPemeriksaanAwal.txtID.text()
        tempLanjutan = self.formPemeriksaanAwal.txtLanjutanID.text()
        tempPasien = self.formPemeriksaanAwal.cmbPasien.currentData()
        tempPegawai = self.formPemeriksaanAwal.cmbPegawai.currentData()
        tempTglPeriksa = self.formPemeriksaanAwal.txtTanggal.text()
        tempKriteria = self.formPemeriksaanAwal.txtKriteria.text()
        temp4T = self.formPemeriksaanAwal.txt4T.text()
        tempALKI = self.formPemeriksaanAwal.txtALKI.text()
        tempBBTB = self.formPemeriksaanAwal.txtBBTB.text()
        tempGolDarah = self.formPemeriksaanAwal.txtGolDarah.text()
        tempHamilKe = self.formPemeriksaanAwal.spnHamilKe.text()
        tempHB = self.formPemeriksaanAwal.txtHB.text()
        tempNifas = self.formPemeriksaanAwal.txtIbuNifas()
        tempImunisasiT = self.formPemeriksaanAwal.txtImunisasiT.text()
        tempJarakHamil = self.formPemeriksaanAwal.txtJarakHamil.text()
        tempJumlahAnak = self.formPemeriksaanAwal.spnAnak.text()
        tempKBPasca = self.formPemeriksaanAwal.txtKBPasca.text()
        tempKunjunganBalita = self.formPemeriksaanAwal.txtKunjunganBalita.text()
        tempKunjunganBayi = self.formPemeriksaanAwal.txtKunjunganBayi.text()
        tempLILAIMT = self.formPemeriksaanAwal.txtLILAIMT.text()
        tempResiko = self.formPemeriksaanAwal.txtResiko.text()
        tempTensi = self.formPemeriksaanAwal.txtTensi.text()
        tempUmurHamil = self.formPemeriksaanAwal.spnUmur.text()
        tempGakin = self.formPemeriksaanAwal.txtGakin.text()
        self.crud.simpanPemeriksaanAwal(tempID,tempLanjutan, tempPasien,tempPegawai,tempTglPeriksa, tempKriteria, temp4T, tempALKI, tempGolDarah,tempHamilKe,tempHB, tempNifas, tempImunisasiT, tempJarakHamil, tempJumlahAnak, tempKBPasca, tempKunjunganBalita, tempKunjunganBayi, tempLILAIMT, tempResiko, tempBBTB, tempTensi, tempUmurHamil, tempGakin)

    def doUbahPemeriksaanAwal(self):
        tempID = self.formPemeriksaanAwal.txtID.text()
        tempLanjutan = self.formPemeriksaanAwal.txtLanjutanID.text()
        tempPasien = self.formPemeriksaanAwal.cmbPasien.currentData()
        tempPegawai = self.formPemeriksaanAwal.cmbPegawai.currentData()
        tempTglPeriksa = self.formPemeriksaanAwal.txtTanggal.text()
        tempKriteria = self.formPemeriksaanAwal.txtKriteria.text()
        temp4T = self.formPemeriksaanAwal.txt4T.text()
        tempALKI = self.formPemeriksaanAwal.txtALKI.text()
        tempBBTB = self.formPemeriksaanAwal.txtBBTB.text()
        tempGolDarah = self.formPemeriksaanAwal.txtGolDarah.text()
        tempHamilKe = self.formPemeriksaanAwal.spnHamilKe.text()
        tempHB = self.formPemeriksaanAwal.txtHB.text()
        tempNifas = self.formPemeriksaanAwal.txtIbuNifas()
        tempImunisasiT = self.formPemeriksaanAwal.txtImunisasiT.text()
        tempJarakHamil = self.formPemeriksaanAwal.txtJarakHamil.text()
        tempJumlahAnak = self.formPemeriksaanAwal.spnAnak.text()
        tempKBPasca = self.formPemeriksaanAwal.txtKBPasca.text()
        tempKunjunganBalita = self.formPemeriksaanAwal.txtKunjunganBalita.text()
        tempKunjunganBayi = self.formPemeriksaanAwal.txtKunjunganBayi.text()
        tempLILAIMT = self.formPemeriksaanAwal.txtLILAIMT.text()
        tempResiko = self.formPemeriksaanAwal.txtResiko.text()
        tempTensi = self.formPemeriksaanAwal.txtTensi.text()
        tempUmurHamil = self.formPemeriksaanAwal.spnUmur.text()
        tempGakin = self.formPemeriksaanAwal.txtGakin.text()
        self.crud.ubahPemeriksaanAwal(tempID,tempLanjutan, tempPasien,tempPegawai,tempTglPeriksa, tempKriteria, temp4T, tempALKI, tempGolDarah,tempHamilKe,tempHB, tempNifas, tempImunisasiT, tempJarakHamil, tempJumlahAnak, tempKBPasca, tempKunjunganBalita, tempKunjunganBayi, tempLILAIMT, tempResiko, tempBBTB, tempTensi, tempUmurHamil, tempGakin)


    def doHapusPemeriksaanAwal(self):
        tempID = self.formPemeriksaanAwal.txtID.text()

        self.crud.hapusPemeriksaanAwal(tempID,)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PemeriksaanAwal()
    window.show()
    sys.exit(app.exec())
