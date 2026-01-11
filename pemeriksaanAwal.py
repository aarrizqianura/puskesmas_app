import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QTableWidgetItem, QMessageBox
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

        # Koneksi Button
        self.formPemeriksaanAwal.btnSimpan.clicked.connect(self.doSimpanPemeriksaanAwal)
        self.formPemeriksaanAwal.btnUbah.clicked.connect(self.doUbahPemeriksaanAwal)
        self.formPemeriksaanAwal.btnHapus.clicked.connect(self.doHapusPemeriksaanAwal)

        # Tampilkan data awal
        self.tampilData()

        # Koneksi Pencarian
        self.formPemeriksaanAwal.txtCari.textChanged.connect(self.doCariPemeriksaanAwal)

    def doSimpanPemeriksaanAwal(self):
        # Validasi Input (Mengikuti pola pegawai.py)
        if not self.formPemeriksaanAwal.txtID.text().strip():
            QMessageBox.information(None, "Informasi", "ID Pemeriksaan belum diisi")
            self.formPemeriksaanAwal.txtID.setFocus()
        elif not self.formPemeriksaanAwal.txtLanjutanID.text().strip():
            QMessageBox.information(None, "Informasi", "ID Lanjutan belum diisi")
            self.formPemeriksaanAwal.txtLanjutanID.setFocus()
        # ... (Anda bisa menambah validasi kolom lain di sini jika perlu)
        else:
            pesan = QMessageBox.information(None, "Informasi", "Apakah Anda Yakin Menyimpan Data Ini?",
                                            QMessageBox.Yes | QMessageBox.No)

            if pesan == QMessageBox.Yes:
                tempID = self.formPemeriksaanAwal.txtID.text()
                tempLanjutan = self.formPemeriksaanAwal.txtLanjutanID.text()
                tempPasien = self.formPemeriksaanAwal.cmbPasien.currentText()
                tempPegawai = self.formPemeriksaanAwal.cmbPegawai.currentText()
                tempTglPeriksa = self.formPemeriksaanAwal.txtTanggal.text()
                tempKriteria = self.formPemeriksaanAwal.txtKriteria.text()
                temp4T = self.formPemeriksaanAwal.txt4T.text()
                tempALKI = self.formPemeriksaanAwal.txtALKI.text()
                tempBBTB = self.formPemeriksaanAwal.txtBBTB.text()
                tempGolDarah = self.formPemeriksaanAwal.txtGolDarah.text()
                tempHamilKe = self.formPemeriksaanAwal.spnHamilKe.text()
                tempHB = self.formPemeriksaanAwal.txtHB.text()
                tempNifas = self.formPemeriksaanAwal.txtIbuNifas.text()
                tempImunisasiT = self.formPemeriksaanAwal.txtImunisasiT.text()
                tempJarakHamil = self.formPemeriksaanAwal.txtJarakKehamilan.text()
                tempJumlahAnak = self.formPemeriksaanAwal.spnAnak.text()
                tempKBPasca = self.formPemeriksaanAwal.txtKBPasca.text()
                tempKunjunganBalita = self.formPemeriksaanAwal.txtKunjunganBalita.text()
                tempKunjunganBayi = self.formPemeriksaanAwal.txtKunjunganBayi.text()
                tempLILAIMT = self.formPemeriksaanAwal.txtLILAIMT.text()
                tempResiko = self.formPemeriksaanAwal.txtResiko.text()
                tempTensi = self.formPemeriksaanAwal.txtTensi.text()
                tempUmurHamil = self.formPemeriksaanAwal.spnUmur.text()
                tempGakin = self.formPemeriksaanAwal.txtGakin.text()

                self.crud.simpanPemeriksaanAwal(
                    tempID, tempLanjutan, tempPasien, tempPegawai, tempTglPeriksa,
                    tempKriteria, temp4T, tempALKI, tempGolDarah, tempHamilKe,
                    tempHB, tempNifas, tempImunisasiT, tempJarakHamil, tempJumlahAnak,
                    tempKBPasca, tempKunjunganBalita, tempKunjunganBayi, tempLILAIMT,
                    tempResiko, tempBBTB, tempTensi, tempUmurHamil, tempGakin
                )
                self.tampilData()
                QMessageBox.information(None, "Informasi", "Data Berhasil di Simpan")

    def doUbahPemeriksaanAwal(self):
        tempID = self.formPemeriksaanAwal.txtID.text()
        tempLanjutan = self.formPemeriksaanAwal.txtLanjutanID.text()
        tempPasien = self.formPemeriksaanAwal.cmbPasien.currentText()
        tempPegawai = self.formPemeriksaanAwal.cmbPegawai.currentText()
        tempTglPeriksa = self.formPemeriksaanAwal.txtTanggal.text()
        tempKriteria = self.formPemeriksaanAwal.txtKriteria.text()
        temp4T = self.formPemeriksaanAwal.txt4T.text()
        tempALKI = self.formPemeriksaanAwal.txtALKI.text()
        tempBBTB = self.formPemeriksaanAwal.txtBBTB.text()
        tempGolDarah = self.formPemeriksaanAwal.txtGolDarah.text()
        tempHamilKe = self.formPemeriksaanAwal.spnHamilKe.text()
        tempHB = self.formPemeriksaanAwal.txtHB.text()
        tempNifas = self.formPemeriksaanAwal.txtIbuNifas.text()
        tempImunisasiT = self.formPemeriksaanAwal.txtImunisasiT.text()
        tempJarakHamil = self.formPemeriksaanAwal.txtJarakKehamilan.text()
        tempJumlahAnak = self.formPemeriksaanAwal.spnAnak.text()
        tempKBPasca = self.formPemeriksaanAwal.txtKBPasca.text()
        tempKunjunganBalita = self.formPemeriksaanAwal.txtKunjunganBalita.text()
        tempKunjunganBayi = self.formPemeriksaanAwal.txtKunjunganBayi.text()
        tempLILAIMT = self.formPemeriksaanAwal.txtLILAIMT.text()
        tempResiko = self.formPemeriksaanAwal.txtResiko.text()
        tempTensi = self.formPemeriksaanAwal.txtTensi.text()
        tempUmurHamil = self.formPemeriksaanAwal.spnUmur.text()
        tempGakin = self.formPemeriksaanAwal.txtGakin.text()

        self.crud.ubahPemeriksaanAwal(
            tempID, tempLanjutan, tempPasien, tempPegawai, tempTglPeriksa,
            tempKriteria, temp4T, tempALKI, tempGolDarah, tempHamilKe,
            tempHB, tempNifas, tempImunisasiT, tempJarakHamil, tempJumlahAnak,
            tempKBPasca, tempKunjunganBalita, tempKunjunganBayi, tempLILAIMT,
            tempResiko, tempBBTB, tempTensi, tempUmurHamil, tempGakin
        )
        self.tampilData()
        QMessageBox.information(None, "Informasi", "Data Berhasil di Ubah")

    def doHapusPemeriksaanAwal(self):
        tempID = self.formPemeriksaanAwal.txtID.text()
        self.crud.hapusPemeriksaanAwal(tempID)
        self.tampilData()
        QMessageBox.information(None, "Informasi", "Data Berhasil di Hapus")

    def tampilData(self):
        baris = self.crud.dataPemeriksaanAwal()
        self.formPemeriksaanAwal.tabelPemeriksaanAwal.setRowCount(0)
        for r in baris:
            i = self.formPemeriksaanAwal.tabelPemeriksaanAwal.rowCount()
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.insertRow(i)
            # Mengisi data berdasarkan nama field di database
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 0, QTableWidgetItem(str(r["ID_Pemeriksaan_Lanjutan"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 1, QTableWidgetItem(str(r["ID_Pemeriksaan"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 2, QTableWidgetItem(str(r["ID_Pasien"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 3, QTableWidgetItem(str(r["ID_Pegawai"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 4, QTableWidgetItem(str(r["Tgl_Pemeriksaan"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 5, QTableWidgetItem(str(r["Kriteria_Pasien"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 6, QTableWidgetItem(str(r["Pemeriksaan_4T"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 7, QTableWidgetItem(str(r["Pemeriksaan_ALKI"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 8, QTableWidgetItem(str(r["BB_TB"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 9, QTableWidgetItem(str(r["Golongan_Darah"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 10, QTableWidgetItem(str(r["Hamil_Ke"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 11, QTableWidgetItem(str(r["HB"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 12, QTableWidgetItem(str(r["Status_Ibu_Nifas"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 13, QTableWidgetItem(str(r["Imunisasi_Tetanus"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 14, QTableWidgetItem(str(r["Jarak_Kehamilan"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 15, QTableWidgetItem(str(r["Jumlah_Anak"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 16, QTableWidgetItem(str(r["KB_Pasca_Persalinan"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 17, QTableWidgetItem(str(r["Kunjungan_Balita"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 18, QTableWidgetItem(str(r["Kunjungan_Bayi"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 19, QTableWidgetItem(str(r["LILA_IMT"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 20, QTableWidgetItem(str(r["Pendeteksi_Resiko"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 21, QTableWidgetItem(str(r["Tensi_ROT_MAP"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 22, QTableWidgetItem(str(r["Umur_Kehamilan"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 23, QTableWidgetItem(str(r["Status_Gakin"])))

    def doCariPemeriksaanAwal(self):
        cari = self.formPemeriksaanAwal.txtCari.text()
        baris = self.crud.CariPemeriksaanAwal(cari)
        self.formPemeriksaanAwal.tabelPemeriksaanAwal.setRowCount(0)
        for r in baris:
            i = self.formPemeriksaanAwal.tabelPemeriksaanAwal.rowCount()
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.insertRow(i)
            # Isi data hasil pencarian
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 0, QTableWidgetItem(str(r["ID_Pemeriksaan_Lanjutan"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 1, QTableWidgetItem(str(r["ID_Pemeriksaan"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 2, QTableWidgetItem(str(r["ID_Pasien"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 3, QTableWidgetItem(str(r["ID_Pegawai"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 4, QTableWidgetItem(str(r["Tgl_Pemeriksaan"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 5, QTableWidgetItem(str(r["Kriteria_Pasien"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 6, QTableWidgetItem(str(r["Pemeriksaan_4T"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 7, QTableWidgetItem(str(r["Pemeriksaan_ALKI"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 8, QTableWidgetItem(str(r["BB_TB"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 9, QTableWidgetItem(str(r["Golongan_Darah"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 10, QTableWidgetItem(str(r["Hamil_Ke"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 11, QTableWidgetItem(str(r["HB"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 12, QTableWidgetItem(str(r["Status_Ibu_Nifas"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 13, QTableWidgetItem(str(r["Imunisasi_Tetanus"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 14, QTableWidgetItem(str(r["Jarak_Kehamilan"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 15, QTableWidgetItem(str(r["Jumlah_Anak"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 16, QTableWidgetItem(str(r["KB_Pasca_Persalinan"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 17, QTableWidgetItem(str(r["Kunjungan_Balita"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 18, QTableWidgetItem(str(r["Kunjungan_Bayi"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 19, QTableWidgetItem(str(r["LILA_IMT"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 20, QTableWidgetItem(str(r["Pendeteksi_Resiko"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 21, QTableWidgetItem(str(r["Tensi_ROT_MAP"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 22, QTableWidgetItem(str(r["Umur_Kehamilan"])))
            self.formPemeriksaanAwal.tabelPemeriksaanAwal.setItem(i, 23, QTableWidgetItem(str(r["Status_Gakin"])))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PemeriksaanAwal()
    window.show()
    sys.exit(app.exec())
