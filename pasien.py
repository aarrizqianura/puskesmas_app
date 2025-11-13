# This Python file uses the following encoding: utf-8
import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QTableWidgetItem, QMessageBox
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from crudDb import CrudDb

class Pasien(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        file_ui = QFile("pasien.ui")
        file_ui.open(QFile.ReadOnly)
        loader = QUiLoader()
        self.formPasien = loader.load(file_ui, self)
        self.setCentralWidget(self.formPasien)
        file_ui.close()

        self.crud = CrudDb()

        self.isiWilayahComboBox()
        self.isiPegawaiComboBox()
        self.isiJKComboBox()

        self.formPasien.btnSimpan.clicked.connect(self.doSimpanPasien)
        self.formPasien.btnUbah.clicked.connect(self.doUbahPasien)
        self.formPasien.btnHapus.clicked.connect(self.doHapusPasien)
        self.tampilData()
        self.formPasien.txtCari.textChanged.connect(self.doCariPasien)

    def isiJKComboBox(self):
            """Populates the Jenis Kelamin combobox."""
            self.formPasien.cmbJK.clear()
            self.formPasien.cmbJK.addItem("Laki-laki")
            self.formPasien.cmbJK.addItem("Perempuan")

    def isiWilayahComboBox(self):
            """Fetches Wilayah data (ID and Name) and populates the cmbWilayah combobox."""
            try:
                wilayah_data = self.crud.dataWilayah()
                self.formPasien.cmbWilayah.clear()
                for r in wilayah_data:
                    # Add ID as display text and use Nama_Kelurahan as userData for description
                    display_text = str(r["ID_Wilayah"])
                    self.formPasien.cmbWilayah.addItem(display_text, r["Nama_Kelurahan"])
            except Exception as e:
                print(f"Error loading Wilayah data: {e}")

    def isiPegawaiComboBox(self):
            """Fetches Pegawai data (ID and Name) and populates the cmbPegawai combobox."""
            try:
                pegawai_data = self.crud.dataPegawai()
                self.formPasien.cmbPegawai.clear()
                for r in pegawai_data:
                    # Add ID as display text and use Nama_Pegawai as userData for description
                    display_text = str(r["ID_Pegawai"])
                    self.formPasien.cmbPegawai.addItem(display_text, r["Nama_Pegawai"])
            except Exception as e:
                print(f"Error loading Pegawai data: {e}")


    def doSimpanPasien(self):
        if not self.formPasien.txtID.text().strip():
            QMessageBox.information(None,"Informasi","ID Pasien belum di isi")
            self.formPasien.txtID.setFocus()
        elif not self.formPasien.cmbWilayah.currentText().strip():
            QMessageBox.information(None,"Informasi","Wilayah belum di isi")
            self.formPasien.cmbWilayah.setFocus()
        elif not self.formPasien.cmbPegawai.currentText().strip():
            QMessageBox.information(None,"Informasi","Pegawai belum di isi")
            self.formPasien.cmbPegawai.setFocus()
        elif not self.formPasien.txtNamaIbu.text().strip():
            QMessageBox.information(None,"Informasi","Nama Ibu belum di isi")
            self.formPasien.txtNamaIbu.setFocus()
        elif not self.formPasien.txtNamaSuami.text().strip():
            QMessageBox.information(None,"Informasi","Nama Suami belum di isi")
            self.formPasien.txtNamaSuami.setFocus()
        elif not self.formPasien.txtNamaAnak.text().strip():
            QMessageBox.information(None,"Informasi","Nama Anak belum di isi")
            self.formPasien.txtNamaAnak.setFocus()
        elif not self.formPasien.txtAlamat.text().strip():
            QMessageBox.information(None,"Informasi","Alamat belum di isi")
            self.formPasien.txtAlamat.setFocus()
        elif not self.formPasien.cmbJK.currentText().strip():
            QMessageBox.information(None,"Informasi","Jenis Kelamin belum di isi")
            self.formPasien.cmbJK.setFocus()
        elif not self.formPasien.spnBBL.value().strip():
            QMessageBox.information(None,"Informasi","Berat Badan Lahir belum di isi")
            self.formPasien.spnBBL.setFocus()
        elif not self.formPasien.txtKtpIbu.text().strip():
            QMessageBox.information(None,"Informasi","KTP Ibu belum di isi")
            self.formPasien.txtKtpIbu.setFocus()
        elif not self.formPasien.txtKtpSuami.text().strip():
            QMessageBox.information(None,"Informasi","KTP Suami belum di isi")
            self.formPasien.txtKtpSuami.setFocus()
        elif not self.formPasien.txtTglLahir.text().strip():
            QMessageBox.information(None,"Informasi","Tanggal Lahir belum di isi")
            self.formPasien.txtTglLahir.setFocus()
        else:
            pesan = QMessageBox.information(None, "Informasi","Apakah Anda Yakin Menyimpan Data Ini?",
            QMessageBox.Yes | QMessageBox.No)

            if pesan == QMessageBox.Yes:
                tempID = self.formPasien.txtID.text()
                tempWilayah = self.formPasien.cmbWilayah.currentText()
                tempPegawai = self.formPasien.cmbPegawai.currentText()
                tempIbu = self.formPasien.txtNamaIbu.text()
                tempSuami = self.formPasien.txtNamaSuami.text()
                tempAnak = self.formPasien.txtNamaAnak.text()
                tempAlamat = self.formPasien.txtAlamat.text()
                tempJK = self.formPasien.cmbJK.currentText()
                tempBBL = self.formPasien.spnBBL.value()
                tempKtpIbu = self.formPasien.txtKtpIbu.text()
                tempKtpSuami = self.formPasien.txtKtpSuami.text()
                tempTglLahir = self.formPasien.txtTglLahir.text()
                self.crud.simpanPasien(tempID, tempWilayah, tempPegawai, tempIbu, tempSuami, tempAnak, tempAlamat, tempJK, tempBBL, tempKtpIbu, tempKtpSuami, tempTglLahir)
                self.tampilData()
                QMessageBox.information(None,"Informasi","Data Berhasil di Simpan")
            else:
                pass

    def doUbahPasien(self):
        tempID = self.formPasien.txtID.text()
        tempWilayah = self.formPasien.cmbWilayah.currentText()
        tempPegawai = self.formPasien.cmbPegawai.currentText()
        tempIbu = self.formPasien.txtNamaIbu.text()
        tempSuami = self.formPasien.txtNamaSuami.text()
        tempAnak = self.formPasien.txtNamaAnak.text()
        tempAlamat = self.formPasien.txtAlamat.text()
        tempJK = self.formPasien.cmbJK.currentText()
        tempBBL = self.formPasien.spnBBL.value()
        tempKtpIbu = self.formPasien.txtKtpIbu.text()
        tempKtpSuami = self.formPasien.txtKtpSuami.text()
        tempTglLahir = self.formPasien.txtTglLahir.text()
        self.crud.simpanPasien(tempID, tempWilayah, tempPegawai, tempAlamat, tempBBL, tempJK, tempKtpSuami, tempAnak, tempIbu, tempSuami, tempKtpIbu, tempTglLahir)

    def doHapusPasien(self):
        tempID = self.formPasien.txtID.text()
        self.crud.hapusPasien(tempID)

    def tampilData(self):
        """Fetches all patient data and populates the QTableWidget."""
        baris = self.crud.dataPasien()

        # Clear previous rows
        self.formPasien.tabelPasien.setRowCount(0)

        for r in baris:
            i = self.formPasien.tabelPasien.rowCount()
            self.formPasien.tabelPasien.insertRow(i)

            # Populate columns (12 columns)
            self.formPasien.tabelPasien.setItem(i, 0, QTableWidgetItem(str(r["ID_Pasien"])))
            self.formPasien.tabelPasien.setItem(i, 1, QTableWidgetItem(str(r["ID_Wilayah"])))
            self.formPasien.tabelPasien.setItem(i, 2, QTableWidgetItem(str(r["ID_Pegawai"])))
            self.formPasien.tabelPasien.setItem(i, 3, QTableWidgetItem(r["Nama_Ibu"]))
            self.formPasien.tabelPasien.setItem(i, 4, QTableWidgetItem(r["Nama_Suami"]))
            self.formPasien.tabelPasien.setItem(i, 5, QTableWidgetItem(r["Nama_Anak"]))
            self.formPasien.tabelPasien.setItem(i, 6, QTableWidgetItem(r["Alamat_Pasien"]))
            self.formPasien.tabelPasien.setItem(i, 7, QTableWidgetItem(r["Jenis_Kelamin_Bayi"]))
            self.formPasien.tabelPasien.setItem(i, 8, QTableWidgetItem(str(r["BBL"])))
            self.formPasien.tabelPasien.setItem(i, 9, QTableWidgetItem(r["KTP_IBU"]))
            self.formPasien.tabelPasien.setItem(i, 10, QTableWidgetItem(r["KTP_Suami"]))
            self.formPasien.tabelPasien.setItem(i, 11, QTableWidgetItem(r["Tgl_Lahir"]))

    def doCariPasien(self):
        cari = self.formPasien.txtCari.text()
        baris = self.crud.CariPasien(cari)
        self.formPasien.tabelPasien.setRowCount(0)
        for r in baris:
            i = self.formPasien.tabelPasien.rowCount()
            self.formPasien.tabelPasien.insertRow(i)
            self.formPasien.tabelPasien.setItem(i, 0, QTableWidgetItem(str(r["ID_Pasien"])))
            self.formPasien.tabelPasien.setItem(i, 1, QTableWidgetItem(str(r["ID_Wilayah"])))
            self.formPasien.tabelPasien.setItem(i, 2, QTableWidgetItem(str(r["ID_Pegawai"])))
            self.formPasien.tabelPasien.setItem(i, 3, QTableWidgetItem(r["Nama_Ibu"]))
            self.formPasien.tabelPasien.setItem(i, 4, QTableWidgetItem(r["Nama_Suami"]))
            self.formPasien.tabelPasien.setItem(i, 5, QTableWidgetItem(r["Nama_Anak"]))
            self.formPasien.tabelPasien.setItem(i, 6, QTableWidgetItem(r["Alamat_Pasien"]))
            self.formPasien.tabelPasien.setItem(i, 7, QTableWidgetItem(r["Jenis_Kelamin_Bayi"]))
            self.formPasien.tabelPasien.setItem(i, 8, QTableWidgetItem(str(r["BBL"])))
            self.formPasien.tabelPasien.setItem(i, 9, QTableWidgetItem(r["KTP_IBU"]))
            self.formPasien.tabelPasien.setItem(i, 10, QTableWidgetItem(r["KTP_Suami"]))
            self.formPasien.tabelPasien.setItem(i, 11, QTableWidgetItem(r["Tgl_Lahir"]))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Pasien()
    window.show()
    sys.exit(app.exec())
