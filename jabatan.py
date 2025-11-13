# This Python file uses the following encoding: utf-8
import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QTableWidgetItem, QMessageBox
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from crudDb import CrudDb

class Jabatan(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        file_ui = QFile("jabatan.ui")
        file_ui.open(QFile.ReadOnly)
        loader = QUiLoader()
        self.formJabatan = loader.load(file_ui, self)
        self.setCentralWidget(self.formJabatan)
        file_ui.close()
        self.crud = CrudDb()
        self.formJabatan.btnSimpan.clicked.connect(self.doSimpanJabatan)
        self.formJabatan.btnUbah.clicked.connect(self.doUbahJabatan)
        self.formJabatan.btnHapus.clicked.connect(self.doHapusJabatan)
        self.tampilData()
        self.formJabatan.txtCari.textChanged.connect(self.doCariJabatan)

    def doSimpanJabatan(self):
        if not self.formJabatan.txtID.text().strip():
            QMessageBox.information(None,"Informasi","ID Jabatan belum di isi")
            self.formJabatan.editID.setFocus()
        elif not self.formJabatan.txtNama.text().strip():
            QMessageBox.information(None,"Informasi","Nama Jabatan belum di isi")
            self.formJabatan.editNama.setFocus()
        elif not self.formJabatan.txtLevel.text().strip():
            QMessageBox.information(None,"Informasi","level Jabatan belum di isi")
            self.formJabatan.comboStatus.setFocus()
        else:
            pesan = QMessageBox.information(None, "Informasi","Apakah Anda Yakin Menyimpan Data Ini?",
            QMessageBox.Yes | QMessageBox.No)

            if pesan == QMessageBox.Yes:

                tempID = self.formJabatan.txtID.text()
                tempNama = self.formJabatan.txtNama.text()
                tempLevel = self.formJabatan.txtLevel.text()
                self.crud.simpanJabatan(tempID, tempNama, tempLevel)
                self.tampilData()
                QMessageBox.information(None,"Informasi","Data Berhasil di Simpan")
            else:
                pass

    def doUbahJabatan(self):
        tempID = self.formJabatan.txtID.text()
        tempNama = self.formJabatan.txtNama.text()
        tempLevel = self.formJabatan.txtLevel.text()
        self.crud.ubahJabatan(tempID, tempNama, tempLevel)
        self.tampilData()

    def doHapusJabatan(self):
        tempID = self.formJabatan.txtID.text()
        self.crud.hapusJabatan(tempID)
        self.tampilData()

    def tampilData(self):
        """Fetches all position data and populates the QTableWidget."""
        baris = self.crud.dataJabatan()

        # Clear previous rows
        self.formJabatan.tabelJabatan.setRowCount(0)

        for r in baris:
            i = self.formJabatan.tabelJabatan.rowCount()
            self.formJabatan.tabelJabatan.insertRow(i)

            # Populate columns
            self.formJabatan.tabelJabatan.setItem(i, 0, QTableWidgetItem(str(r["ID_Jabatan"])))
            self.formJabatan.tabelJabatan.setItem(i, 1, QTableWidgetItem(r["Nama_Jabatan"]))
            self.formJabatan.tabelJabatan.setItem(i, 2, QTableWidgetItem(str(r["Level_Jabatan"])))

    def doCariJabatan(self):
        cari = self.formJabatan.txtCari.text()
        baris = self.crud.CariJabatan(cari)
        self.formJabatan.tabelJabatan.setRowCount(0)
        for r in baris:
            i = self.formJabatan.tabelJabatan.rowCount()
            self.formJabatan.tabelJabatan.insertRow(i)
            self.formJabatan.tabelJabatan.setItem(i, 0, QTableWidgetItem(str(r["ID_Jabatan"])))
            self.formJabatan.tabelJabatan.setItem(i, 1, QTableWidgetItem(r["Nama_Jabatan"]))
            self.formJabatan.tabelJabatan.setItem(i, 2, QTableWidgetItem(str(r["Level_Jabatan"])))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Jabatan()
    window.show()
    sys.exit(app.exec())
