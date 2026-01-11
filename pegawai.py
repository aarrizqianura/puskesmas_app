import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QTableWidgetItem, QMessageBox
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from crudDb import CrudDb

class Pegawai(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        file_ui = QFile("pegawai.ui")
        file_ui.open(QFile.ReadOnly)
        loader = QUiLoader()
        self.formPegawai = loader.load(file_ui, self)
        self.setCentralWidget(self.formPegawai)
        file_ui.close()

        self.crud = CrudDb()

        self.isiJabatanComboBox()

        self.formPegawai.btnSimpan.clicked.connect(self.doSimpanPegawai)
        self.formPegawai.btnUbah.clicked.connect(self.doUbahPegawai)
        self.formPegawai.btnHapus.clicked.connect(self.doHapusPegawai)
        self.tampilData()
        self.formPegawai.txtCari.textChanged.connect(self.doCariPegawai)

    def isiJabatanComboBox(self):
        """Fetches Jabatan data and populates the cmbJabatan combobox."""
        try:
            jabatan_data = self.crud.dataJabatan()
            self.formPegawai.cmbJabatan.clear()
            for r in jabatan_data:
                # Assuming the cmbJabatan value should be ID_Jabatan
                self.formPegawai.cmbJabatan.addItem(str(r["ID_Jabatan"]), r["ID_Jabatan"])
        except Exception as e:
            print(f"Error loading Jabatan data: {e}")

    def doSimpanPegawai(self):
        if not self.formPegawai.txtID.text().strip():
            QMessageBox.information(None,"Informasi","ID Pegawai belum di isi")
            self.formPegawai.txtID.setFocus()
        elif not self.formPegawai.txtNama.text().strip():
            QMessageBox.information(None,"Informasi","Nama Pegawai belum di isi")
            self.formPegawai.txtNama.setFocus()
        elif not self.formPegawai.txtTelp.text().strip():
            QMessageBox.information(None,"Informasi","No Telepon belum di isi")
            self.formPegawai.txtTelp.setFocus()
        elif not self.formPegawai.txtAlamat.text().strip():
            QMessageBox.information(None,"Informasi","Alamat belum di isi")
            self.formPegawai.txtAlamat.setFocus()
        elif not self.formPegawai.cmbJabatan.currentText().strip():
            QMessageBox.information(None,"Informasi","Jabatan belum di isi")
            self.formPegawai.cmbJabatan.setFocus()
        elif not self.formPegawai.txtPassword.text().strip():
            QMessageBox.information(None,"Informasi","Password belum di isi")
            self.formPegawai.txtPassword.setFocus()
        else:
            pesan = QMessageBox.information(None, "Informasi","Apakah Anda Yakin Menyimpan Data Ini?",
            QMessageBox.Yes | QMessageBox.No)

            if pesan == QMessageBox.Yes:
                tempID = self.formPegawai.txtID.text()
                tempNama = self.formPegawai.txtNama.text()
                tempTelp = self.formPegawai.txtTelp.text()
                tempAlamat = self.formPegawai.txtAlamat.text()
                tempJabatan = self.formPegawai.cmbJabatan.currentText()
                tempPass = self.formPegawai.txtPassword.text()
                self.crud.simpanPegawai(tempID, tempNama, tempTelp, tempAlamat, tempJabatan, tempPass)
                self.tampilData()
                QMessageBox.information(None,"Informasi","Data Berhasil di Simpan")
            else:
                pass

    def doUbahPegawai(self):
        tempID = self.formPegawai.txtID.text()
        tempNama = self.formPegawai.txtNama.text()
        tempTelp = self.formPegawai.txtTelp.text()
        tempAlamat = self.formPegawai.txtAlamat.text()
        tempJabatan = self.formPegawai.cmbJabatan.currentText()
        tempPass = self.formPegawai.txtPassword.text()
        self.crud.ubahPegawai(tempID, tempNama, tempTelp, tempAlamat, tempJabatan, tempPass)
        self.tampilData()

    def doHapusPegawai(self):
        tempID = self.formPegawai.txtID.text()
        self.crud.hapusPegawai(tempID)
        self.tampilData()

    def tampilData(self):
        """Fetches all employee data and populates the QTableWidget."""
        baris = self.crud.dataPegawai()

        # Clear previous rows
        self.formPegawai.tabelPegawai.setRowCount(0)

        for r in baris:
            i = self.formPegawai.tabelPegawai.rowCount()
            self.formPegawai.tabelPegawai.insertRow(i)

            # Populate columns
            self.formPegawai.tabelPegawai.setItem(i, 0, QTableWidgetItem(str(r["ID_Pegawai"])))
            self.formPegawai.tabelPegawai.setItem(i, 1, QTableWidgetItem(r["Nama_Pegawai"]))
            self.formPegawai.tabelPegawai.setItem(i, 2, QTableWidgetItem(r["No_Telp_Pegawai"]))
            self.formPegawai.tabelPegawai.setItem(i, 3, QTableWidgetItem(r["Alamat_Peg"]))
            self.formPegawai.tabelPegawai.setItem(i, 4, QTableWidgetItem(str(r["ID_Jabatan"])))
            # Note: We display the password here, but in a real app, this should be masked or omitted.
            self.formPegawai.tabelPegawai.setItem(i, 5, QTableWidgetItem(r["Password"]))

    def doCariPegawai(self):
        cari = self.formPegawai.txtCari.text()
        baris = self.crud.CariPegawai(cari)
        self.formPegawai.tabelPegawai.setRowCount(0)
        for r in baris:
            i = self.formPegawai.tabelPegawai.rowCount()
            self.formPegawai.tabelPegawai.insertRow(i)
            self.formPegawai.tabelPegawai.setItem(i, 0, QTableWidgetItem(str(r["ID_Pegawai"])))
            self.formPegawai.tabelPegawai.setItem(i, 1, QTableWidgetItem(r["Nama_Pegawai"]))
            self.formPegawai.tabelPegawai.setItem(i, 2, QTableWidgetItem(r["No_Telp_Pegawai"]))
            self.formPegawai.tabelPegawai.setItem(i, 3, QTableWidgetItem(r["Alamat_Peg"]))
            self.formPegawai.tabelPegawai.setItem(i, 4, QTableWidgetItem(str(r["ID_Jabatan"])))
            self.formPegawai.tabelPegawai.setItem(i, 5, QTableWidgetItem(r["Password"]))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Pegawai()
    window.show()
    sys.exit(app.exec())
