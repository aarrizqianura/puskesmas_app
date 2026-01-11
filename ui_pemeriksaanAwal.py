# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'pemeriksaanAwal.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QGridLayout, QHeaderView,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QSpinBox, QTableWidget, QTableWidgetItem, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(498, 1039)
        self.gridLayout = QGridLayout(Form)
        self.gridLayout.setObjectName(u"gridLayout")
        self.label = QLabel(Form)
        self.label.setObjectName(u"label")

        self.gridLayout.addWidget(self.label, 0, 0, 1, 1)

        self.spnUmur = QSpinBox(Form)
        self.spnUmur.setObjectName(u"spnUmur")

        self.gridLayout.addWidget(self.spnUmur, 27, 1, 1, 2)

        self.label_6 = QLabel(Form)
        self.label_6.setObjectName(u"label_6")

        self.gridLayout.addWidget(self.label_6, 12, 0, 1, 1)

        self.btnHapus = QPushButton(Form)
        self.btnHapus.setObjectName(u"btnHapus")

        self.gridLayout.addWidget(self.btnHapus, 30, 2, 1, 1)

        self.txtHB = QLineEdit(Form)
        self.txtHB.setObjectName(u"txtHB")

        self.gridLayout.addWidget(self.txtHB, 15, 1, 1, 2)

        self.txtGolDarah = QLineEdit(Form)
        self.txtGolDarah.setObjectName(u"txtGolDarah")

        self.gridLayout.addWidget(self.txtGolDarah, 12, 1, 1, 2)

        self.label_21 = QLabel(Form)
        self.label_21.setObjectName(u"label_21")

        self.gridLayout.addWidget(self.label_21, 23, 0, 1, 1)

        self.label_15 = QLabel(Form)
        self.label_15.setObjectName(u"label_15")

        self.gridLayout.addWidget(self.label_15, 15, 0, 1, 1)

        self.label_4 = QLabel(Form)
        self.label_4.setObjectName(u"label_4")

        self.gridLayout.addWidget(self.label_4, 6, 0, 1, 1)

        self.txtKunjunganBalita = QLineEdit(Form)
        self.txtKunjunganBalita.setObjectName(u"txtKunjunganBalita")

        self.gridLayout.addWidget(self.txtKunjunganBalita, 21, 1, 1, 2)

        self.txtTanggal = QLineEdit(Form)
        self.txtTanggal.setObjectName(u"txtTanggal")

        self.gridLayout.addWidget(self.txtTanggal, 6, 1, 1, 2)

        self.cmbPegawai = QComboBox(Form)
        self.cmbPegawai.setObjectName(u"cmbPegawai")

        self.gridLayout.addWidget(self.cmbPegawai, 3, 1, 1, 2)

        self.label_16 = QLabel(Form)
        self.label_16.setObjectName(u"label_16")

        self.gridLayout.addWidget(self.label_16, 16, 0, 1, 1)

        self.label_18 = QLabel(Form)
        self.label_18.setObjectName(u"label_18")

        self.gridLayout.addWidget(self.label_18, 18, 0, 1, 1)

        self.label_23 = QLabel(Form)
        self.label_23.setObjectName(u"label_23")

        self.gridLayout.addWidget(self.label_23, 21, 0, 1, 1)

        self.label_13 = QLabel(Form)
        self.label_13.setObjectName(u"label_13")

        self.gridLayout.addWidget(self.label_13, 8, 0, 1, 1)

        self.txt4T = QLineEdit(Form)
        self.txt4T.setObjectName(u"txt4T")

        self.gridLayout.addWidget(self.txt4T, 8, 1, 1, 2)

        self.txtTensi = QLineEdit(Form)
        self.txtTensi.setObjectName(u"txtTensi")

        self.gridLayout.addWidget(self.txtTensi, 26, 1, 1, 2)

        self.txtID = QLineEdit(Form)
        self.txtID.setObjectName(u"txtID")

        self.gridLayout.addWidget(self.txtID, 0, 1, 1, 2)

        self.txtLanjutanID = QLineEdit(Form)
        self.txtLanjutanID.setObjectName(u"txtLanjutanID")

        self.gridLayout.addWidget(self.txtLanjutanID, 1, 1, 1, 2)

        self.label_24 = QLabel(Form)
        self.label_24.setObjectName(u"label_24")

        self.gridLayout.addWidget(self.label_24, 20, 0, 1, 1)

        self.btnUbah = QPushButton(Form)
        self.btnUbah.setObjectName(u"btnUbah")

        self.gridLayout.addWidget(self.btnUbah, 30, 1, 1, 1)

        self.btnSimpan = QPushButton(Form)
        self.btnSimpan.setObjectName(u"btnSimpan")

        self.gridLayout.addWidget(self.btnSimpan, 30, 0, 1, 1)

        self.label_22 = QLabel(Form)
        self.label_22.setObjectName(u"label_22")

        self.gridLayout.addWidget(self.label_22, 22, 0, 1, 1)

        self.txtImunisasiT = QLineEdit(Form)
        self.txtImunisasiT.setObjectName(u"txtImunisasiT")

        self.gridLayout.addWidget(self.txtImunisasiT, 17, 1, 1, 2)

        self.label_2 = QLabel(Form)
        self.label_2.setObjectName(u"label_2")

        self.gridLayout.addWidget(self.label_2, 2, 0, 1, 1)

        self.txtGakin = QLineEdit(Form)
        self.txtGakin.setObjectName(u"txtGakin")

        self.gridLayout.addWidget(self.txtGakin, 28, 1, 1, 2)

        self.label_19 = QLabel(Form)
        self.label_19.setObjectName(u"label_19")

        self.gridLayout.addWidget(self.label_19, 1, 0, 1, 1)

        self.spnHamilKe = QSpinBox(Form)
        self.spnHamilKe.setObjectName(u"spnHamilKe")

        self.gridLayout.addWidget(self.spnHamilKe, 14, 1, 1, 2)

        self.spnAnak = QSpinBox(Form)
        self.spnAnak.setObjectName(u"spnAnak")

        self.gridLayout.addWidget(self.spnAnak, 19, 1, 1, 2)

        self.cmbPasien = QComboBox(Form)
        self.cmbPasien.setObjectName(u"cmbPasien")

        self.gridLayout.addWidget(self.cmbPasien, 2, 1, 1, 2)

        self.label_9 = QLabel(Form)
        self.label_9.setObjectName(u"label_9")

        self.gridLayout.addWidget(self.label_9, 19, 0, 1, 1)

        self.txtKBPasca = QLineEdit(Form)
        self.txtKBPasca.setObjectName(u"txtKBPasca")

        self.gridLayout.addWidget(self.txtKBPasca, 20, 1, 1, 2)

        self.txtLILAIMT = QLineEdit(Form)
        self.txtLILAIMT.setObjectName(u"txtLILAIMT")

        self.gridLayout.addWidget(self.txtLILAIMT, 23, 1, 1, 2)

        self.txtKunjunganBayi = QLineEdit(Form)
        self.txtKunjunganBayi.setObjectName(u"txtKunjunganBayi")

        self.gridLayout.addWidget(self.txtKunjunganBayi, 22, 1, 1, 2)

        self.label_17 = QLabel(Form)
        self.label_17.setObjectName(u"label_17")

        self.gridLayout.addWidget(self.label_17, 17, 0, 1, 1)

        self.label_14 = QLabel(Form)
        self.label_14.setObjectName(u"label_14")

        self.gridLayout.addWidget(self.label_14, 9, 0, 1, 1)

        self.label_10 = QLabel(Form)
        self.label_10.setObjectName(u"label_10")

        self.gridLayout.addWidget(self.label_10, 11, 0, 1, 1)

        self.label_8 = QLabel(Form)
        self.label_8.setObjectName(u"label_8")

        self.gridLayout.addWidget(self.label_8, 14, 0, 1, 1)

        self.label_20 = QLabel(Form)
        self.label_20.setObjectName(u"label_20")

        self.gridLayout.addWidget(self.label_20, 24, 0, 1, 1)

        self.label_3 = QLabel(Form)
        self.label_3.setObjectName(u"label_3")

        self.gridLayout.addWidget(self.label_3, 3, 0, 1, 1)

        self.label_5 = QLabel(Form)
        self.label_5.setObjectName(u"label_5")

        self.gridLayout.addWidget(self.label_5, 7, 0, 1, 1)

        self.label_7 = QLabel(Form)
        self.label_7.setObjectName(u"label_7")

        self.gridLayout.addWidget(self.label_7, 27, 0, 1, 1)

        self.label_12 = QLabel(Form)
        self.label_12.setObjectName(u"label_12")

        self.gridLayout.addWidget(self.label_12, 28, 0, 1, 1)

        self.txtResiko = QLineEdit(Form)
        self.txtResiko.setObjectName(u"txtResiko")

        self.gridLayout.addWidget(self.txtResiko, 24, 1, 1, 2)

        self.txtIbuNifas = QLineEdit(Form)
        self.txtIbuNifas.setObjectName(u"txtIbuNifas")

        self.gridLayout.addWidget(self.txtIbuNifas, 16, 1, 1, 2)

        self.txtKriteria = QLineEdit(Form)
        self.txtKriteria.setObjectName(u"txtKriteria")

        self.gridLayout.addWidget(self.txtKriteria, 7, 1, 1, 2)

        self.label_11 = QLabel(Form)
        self.label_11.setObjectName(u"label_11")

        self.gridLayout.addWidget(self.label_11, 26, 0, 1, 1)

        self.txtJarakKehamilan = QLineEdit(Form)
        self.txtJarakKehamilan.setObjectName(u"txtJarakKehamilan")

        self.gridLayout.addWidget(self.txtJarakKehamilan, 18, 1, 1, 2)

        self.txtCari = QLineEdit(Form)
        self.txtCari.setObjectName(u"txtCari")

        self.gridLayout.addWidget(self.txtCari, 31, 0, 1, 3)

        self.txtBBTB = QLineEdit(Form)
        self.txtBBTB.setObjectName(u"txtBBTB")

        self.gridLayout.addWidget(self.txtBBTB, 11, 1, 1, 2)

        self.txtALKI = QLineEdit(Form)
        self.txtALKI.setObjectName(u"txtALKI")

        self.gridLayout.addWidget(self.txtALKI, 9, 1, 1, 2)

        self.tabelPemeriksaanAwal = QTableWidget(Form)
        if (self.tabelPemeriksaanAwal.columnCount() < 24):
            self.tabelPemeriksaanAwal.setColumnCount(24)
        __qtablewidgetitem = QTableWidgetItem()
        self.tabelPemeriksaanAwal.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tabelPemeriksaanAwal.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tabelPemeriksaanAwal.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tabelPemeriksaanAwal.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tabelPemeriksaanAwal.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.tabelPemeriksaanAwal.setHorizontalHeaderItem(5, __qtablewidgetitem5)
        __qtablewidgetitem6 = QTableWidgetItem()
        self.tabelPemeriksaanAwal.setHorizontalHeaderItem(6, __qtablewidgetitem6)
        __qtablewidgetitem7 = QTableWidgetItem()
        self.tabelPemeriksaanAwal.setHorizontalHeaderItem(7, __qtablewidgetitem7)
        __qtablewidgetitem8 = QTableWidgetItem()
        self.tabelPemeriksaanAwal.setHorizontalHeaderItem(8, __qtablewidgetitem8)
        __qtablewidgetitem9 = QTableWidgetItem()
        self.tabelPemeriksaanAwal.setHorizontalHeaderItem(9, __qtablewidgetitem9)
        __qtablewidgetitem10 = QTableWidgetItem()
        self.tabelPemeriksaanAwal.setHorizontalHeaderItem(10, __qtablewidgetitem10)
        __qtablewidgetitem11 = QTableWidgetItem()
        self.tabelPemeriksaanAwal.setHorizontalHeaderItem(11, __qtablewidgetitem11)
        __qtablewidgetitem12 = QTableWidgetItem()
        self.tabelPemeriksaanAwal.setHorizontalHeaderItem(12, __qtablewidgetitem12)
        __qtablewidgetitem13 = QTableWidgetItem()
        self.tabelPemeriksaanAwal.setHorizontalHeaderItem(13, __qtablewidgetitem13)
        __qtablewidgetitem14 = QTableWidgetItem()
        self.tabelPemeriksaanAwal.setHorizontalHeaderItem(14, __qtablewidgetitem14)
        __qtablewidgetitem15 = QTableWidgetItem()
        self.tabelPemeriksaanAwal.setHorizontalHeaderItem(15, __qtablewidgetitem15)
        __qtablewidgetitem16 = QTableWidgetItem()
        self.tabelPemeriksaanAwal.setHorizontalHeaderItem(16, __qtablewidgetitem16)
        __qtablewidgetitem17 = QTableWidgetItem()
        self.tabelPemeriksaanAwal.setHorizontalHeaderItem(17, __qtablewidgetitem17)
        __qtablewidgetitem18 = QTableWidgetItem()
        self.tabelPemeriksaanAwal.setHorizontalHeaderItem(18, __qtablewidgetitem18)
        __qtablewidgetitem19 = QTableWidgetItem()
        self.tabelPemeriksaanAwal.setHorizontalHeaderItem(19, __qtablewidgetitem19)
        __qtablewidgetitem20 = QTableWidgetItem()
        self.tabelPemeriksaanAwal.setHorizontalHeaderItem(20, __qtablewidgetitem20)
        __qtablewidgetitem21 = QTableWidgetItem()
        self.tabelPemeriksaanAwal.setHorizontalHeaderItem(21, __qtablewidgetitem21)
        __qtablewidgetitem22 = QTableWidgetItem()
        self.tabelPemeriksaanAwal.setHorizontalHeaderItem(22, __qtablewidgetitem22)
        __qtablewidgetitem23 = QTableWidgetItem()
        self.tabelPemeriksaanAwal.setHorizontalHeaderItem(23, __qtablewidgetitem23)
        self.tabelPemeriksaanAwal.setObjectName(u"tabelPemeriksaanAwal")

        self.gridLayout.addWidget(self.tabelPemeriksaanAwal, 32, 0, 1, 3)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.label.setText(QCoreApplication.translate("Form", u"ID Pemeriksaan", None))
        self.label_6.setText(QCoreApplication.translate("Form", u"Golongan Darah", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"Hapus", None))
        self.label_21.setText(QCoreApplication.translate("Form", u"LILA dan IMT", None))
        self.label_15.setText(QCoreApplication.translate("Form", u"HB", None))
        self.label_4.setText(QCoreApplication.translate("Form", u"Tanggal Pemeriksaan", None))
        self.label_16.setText(QCoreApplication.translate("Form", u"Status Ibu Nifas", None))
        self.label_18.setText(QCoreApplication.translate("Form", u"Jarak Kehamilan", None))
        self.label_23.setText(QCoreApplication.translate("Form", u"Kunjungan Balita", None))
        self.label_13.setText(QCoreApplication.translate("Form", u"Pemeriksaan 4T", None))
        self.label_24.setText(QCoreApplication.translate("Form", u"KB Pasca Persalinan", None))
        self.btnUbah.setText(QCoreApplication.translate("Form", u"Ubah", None))
        self.btnSimpan.setText(QCoreApplication.translate("Form", u"Simpan", None))
        self.label_22.setText(QCoreApplication.translate("Form", u"Kunjungan Bayi", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"Pasien", None))
        self.label_19.setText(QCoreApplication.translate("Form", u"Pemeriksaan Lanjutan", None))
        self.label_9.setText(QCoreApplication.translate("Form", u"Jumlah Anak", None))
        self.label_17.setText(QCoreApplication.translate("Form", u"Imunisasi tetanus", None))
        self.label_14.setText(QCoreApplication.translate("Form", u"Pemeriksaan ALKI", None))
        self.label_10.setText(QCoreApplication.translate("Form", u"BB & TB", None))
        self.label_8.setText(QCoreApplication.translate("Form", u"Hamil Ke", None))
        self.label_20.setText(QCoreApplication.translate("Form", u"Pendeteksi Faktor Resiko", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"Pegawai", None))
        self.label_5.setText(QCoreApplication.translate("Form", u"Kriteria Pasien", None))
        self.label_7.setText(QCoreApplication.translate("Form", u"Umur Kehamilan", None))
        self.label_12.setText(QCoreApplication.translate("Form", u"Status Gakin", None))
        self.label_11.setText(QCoreApplication.translate("Form", u"Tensi/ROT/MAP", None))
        ___qtablewidgetitem = self.tabelPemeriksaanAwal.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"ID PEMERIKSAAN LANJUTAN", None));
        ___qtablewidgetitem1 = self.tabelPemeriksaanAwal.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"PEMERIKSAAN AWAL", None));
        ___qtablewidgetitem2 = self.tabelPemeriksaanAwal.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"PASIEN", None));
        ___qtablewidgetitem3 = self.tabelPemeriksaanAwal.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Form", u"PEGAWAI", None));
        ___qtablewidgetitem4 = self.tabelPemeriksaanAwal.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("Form", u"TANGGAL PEMERIKSAAN", None));
        ___qtablewidgetitem5 = self.tabelPemeriksaanAwal.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("Form", u"KRITERIA PASIEN", None));
        ___qtablewidgetitem6 = self.tabelPemeriksaanAwal.horizontalHeaderItem(6)
        ___qtablewidgetitem6.setText(QCoreApplication.translate("Form", u"PEMERIKSAAN 4T", None));
        ___qtablewidgetitem7 = self.tabelPemeriksaanAwal.horizontalHeaderItem(7)
        ___qtablewidgetitem7.setText(QCoreApplication.translate("Form", u"PEMERIKSAAN ALKI", None));
        ___qtablewidgetitem8 = self.tabelPemeriksaanAwal.horizontalHeaderItem(8)
        ___qtablewidgetitem8.setText(QCoreApplication.translate("Form", u"BB&TB", None));
        ___qtablewidgetitem9 = self.tabelPemeriksaanAwal.horizontalHeaderItem(9)
        ___qtablewidgetitem9.setText(QCoreApplication.translate("Form", u"GOLONGAN DARAH", None));
        ___qtablewidgetitem10 = self.tabelPemeriksaanAwal.horizontalHeaderItem(10)
        ___qtablewidgetitem10.setText(QCoreApplication.translate("Form", u"HAMIL KE", None));
        ___qtablewidgetitem11 = self.tabelPemeriksaanAwal.horizontalHeaderItem(11)
        ___qtablewidgetitem11.setText(QCoreApplication.translate("Form", u"HB", None));
        ___qtablewidgetitem12 = self.tabelPemeriksaanAwal.horizontalHeaderItem(12)
        ___qtablewidgetitem12.setText(QCoreApplication.translate("Form", u"STATUS IBU NIFAS", None));
        ___qtablewidgetitem13 = self.tabelPemeriksaanAwal.horizontalHeaderItem(13)
        ___qtablewidgetitem13.setText(QCoreApplication.translate("Form", u"IMUNISASI TETANUS", None));
        ___qtablewidgetitem14 = self.tabelPemeriksaanAwal.horizontalHeaderItem(14)
        ___qtablewidgetitem14.setText(QCoreApplication.translate("Form", u"JARAK KEHAMILAN", None));
        ___qtablewidgetitem15 = self.tabelPemeriksaanAwal.horizontalHeaderItem(15)
        ___qtablewidgetitem15.setText(QCoreApplication.translate("Form", u"JUMLAH ANAK", None));
        ___qtablewidgetitem16 = self.tabelPemeriksaanAwal.horizontalHeaderItem(16)
        ___qtablewidgetitem16.setText(QCoreApplication.translate("Form", u"KB PASCA PERSALINAN", None));
        ___qtablewidgetitem17 = self.tabelPemeriksaanAwal.horizontalHeaderItem(17)
        ___qtablewidgetitem17.setText(QCoreApplication.translate("Form", u"KUNJUNGAN BALITA", None));
        ___qtablewidgetitem18 = self.tabelPemeriksaanAwal.horizontalHeaderItem(18)
        ___qtablewidgetitem18.setText(QCoreApplication.translate("Form", u"KUNJUNGAN BAYI", None));
        ___qtablewidgetitem19 = self.tabelPemeriksaanAwal.horizontalHeaderItem(19)
        ___qtablewidgetitem19.setText(QCoreApplication.translate("Form", u"LILA&IMT", None));
        ___qtablewidgetitem20 = self.tabelPemeriksaanAwal.horizontalHeaderItem(20)
        ___qtablewidgetitem20.setText(QCoreApplication.translate("Form", u"PENDETEKSI FAKTOR RESIKO", None));
        ___qtablewidgetitem21 = self.tabelPemeriksaanAwal.horizontalHeaderItem(21)
        ___qtablewidgetitem21.setText(QCoreApplication.translate("Form", u"TENSI/ROT/MAP", None));
        ___qtablewidgetitem22 = self.tabelPemeriksaanAwal.horizontalHeaderItem(22)
        ___qtablewidgetitem22.setText(QCoreApplication.translate("Form", u"UMUR KEHAMILAN", None));
        ___qtablewidgetitem23 = self.tabelPemeriksaanAwal.horizontalHeaderItem(23)
        ___qtablewidgetitem23.setText(QCoreApplication.translate("Form", u"STATUS GAKIN", None));
    # retranslateUi

