# This Python file uses the following encoding: utf-8
import sys
from PySide6.QtWidgets import QApplication, QMainWindow,  QTableWidgetItem, QMessageBox
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from crudDb import CrudDb

class Wilayah(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        file_ui = QFile("wilayah.ui")
        file_ui.open(QFile.ReadOnly)
        loader = QUiLoader()
        self.formWilayah = loader.load(file_ui, self)
        self.setCentralWidget(self.formWilayah)
        file_ui.close()
        self.crud = CrudDb()
        self.formWilayah.btnSimpan.clicked.connect(self.doSimpanWilayah)
        self.formWilayah.btnUbah.clicked.connect(self.doUbahWilayah)
        self.formWilayah.btnHapus.clicked.connect(self.doHapusWilayah)
        self.tampilData()
        self.formWilayah.txtCari.textChanged.connect(self.doCariWilayah)

    def doSimpanWilayah(self):
        if not self.formWilayah.txtID.text().strip():
            QMessageBox.information(None,"Informasi","ID Wilayah belum di isi")
            self.formWilayah.txtID.setFocus()
        elif not self.formWilayah.spnRW.text().strip():
            QMessageBox.information(None,"Informasi","No RW belum di isi")
            self.formWilayah.spnRW.setFocus()
        elif not self.formWilayah.txtKelurahan.text().strip():
            QMessageBox.information(None,"Informasi","Nama Kelurahan belum di isi")
            self.formWilayah.txtKelurahan.setFocus()
        else:
            pesan = QMessageBox.information(None, "Informasi","Apakah Anda Yakin Menyimpan Data Ini?",
            QMessageBox.Yes | QMessageBox.No)

            if pesan == QMessageBox.Yes:
                tempID = self.formWilayah.txtID.text()
                tempRw = self.formWilayah.spnRW.text()
                tempKelurahan = self.formWilayah.txtKelurahan.text()
                self.crud.simpanWilayah(tempID, tempRw, tempKelurahan)
                self.tampilData()
                QMessageBox.information(None,"Informasi","Data Berhasil di Simpan")
            else:
                pass

    def doUbahWilayah(self):
        tempID = self.formWilayah.txtID.text()
        tempRw = self.formWilayah.spnRW.text()
        tempKelurahan = self.formWilayah.txtKelurahan.text()
        self.crud.ubahWilayah(tempID, tempRw, tempKelurahan)
        self.tampilData()

    def doHapusWilayah(self):
        tempID = self.formWilayah.txtID.text()
        self.crud.hapusWilayah(tempID)
        self.tampilData()

    def tampilData(self):
        baris = self.crud.dataWilayah()
        print(baris)
        self.formWilayah.tabelWilayah.setRowCount(0)
        for r in baris:
            i = self.formWilayah.tabelWilayah.rowCount()
            self.formWilayah.tabelWilayah.insertRow(i)
            self.formWilayah.tabelWilayah.setItem(i,0,QTableWidgetItem(r["ID_Wilayah"]))
            self.formWilayah.tabelWilayah.setItem(i,1,QTableWidgetItem(r["nomor_RW"]))
            self.formWilayah.tabelWilayah.setItem(i,2,QTableWidgetItem(r["Nama_Kelurahan"]))

    def doCariWilayah(self):
        cari = self.formWilayah.txtCari.text()
        baris = self.crud.CariWilayah(cari)
        self.formWilayah.tabelWilayah.setRowCount(0)
        for r in baris:
            i = self.formWilayah.tabelWilayah.rowCount()
            self.formWilayah.tabelWilayah.insertRow(i)
            self.formWilayah.tabelWilayah.setItem(i,0,QTableWidgetItem(r["ID_Wilayah"]))
            self.formWilayah.tabelWilayah.setItem(i,1,QTableWidgetItem(r["nomor_RW"]))
            self.formWilayah.tabelWilayah.setItem(i,2,QTableWidgetItem(r["Nama_Kelurahan"]))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Wilayah()
    window.show()
    sys.exit(app.exec())
