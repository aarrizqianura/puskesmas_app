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
from PySide6.QtWidgets import (QApplication, QComboBox, QGridLayout, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QSpinBox,
    QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(498, 894)
        self.gridLayout = QGridLayout(Form)
        self.gridLayout.setObjectName(u"gridLayout")
        self.label = QLabel(Form)
        self.label.setObjectName(u"label")

        self.gridLayout.addWidget(self.label, 0, 0, 1, 1)

        self.label_15 = QLabel(Form)
        self.label_15.setObjectName(u"label_15")

        self.gridLayout.addWidget(self.label_15, 15, 0, 1, 1)

        self.label_3 = QLabel(Form)
        self.label_3.setObjectName(u"label_3")

        self.gridLayout.addWidget(self.label_3, 3, 0, 1, 1)

        self.label_20 = QLabel(Form)
        self.label_20.setObjectName(u"label_20")

        self.gridLayout.addWidget(self.label_20, 24, 0, 1, 1)

        self.label_10 = QLabel(Form)
        self.label_10.setObjectName(u"label_10")

        self.gridLayout.addWidget(self.label_10, 11, 0, 1, 1)

        self.label_18 = QLabel(Form)
        self.label_18.setObjectName(u"label_18")

        self.gridLayout.addWidget(self.label_18, 18, 0, 1, 1)

        self.label_2 = QLabel(Form)
        self.label_2.setObjectName(u"label_2")

        self.gridLayout.addWidget(self.label_2, 2, 0, 1, 1)

        self.label_17 = QLabel(Form)
        self.label_17.setObjectName(u"label_17")

        self.gridLayout.addWidget(self.label_17, 17, 0, 1, 1)

        self.label_9 = QLabel(Form)
        self.label_9.setObjectName(u"label_9")

        self.gridLayout.addWidget(self.label_9, 19, 0, 1, 1)

        self.btnSimpan = QPushButton(Form)
        self.btnSimpan.setObjectName(u"btnSimpan")

        self.gridLayout.addWidget(self.btnSimpan, 30, 0, 1, 1)

        self.cmbPegawai = QComboBox(Form)
        self.cmbPegawai.setObjectName(u"cmbPegawai")

        self.gridLayout.addWidget(self.cmbPegawai, 3, 3, 1, 2)

        self.cmbPasien = QComboBox(Form)
        self.cmbPasien.setObjectName(u"cmbPasien")

        self.gridLayout.addWidget(self.cmbPasien, 2, 3, 1, 2)

        self.btnUbah = QPushButton(Form)
        self.btnUbah.setObjectName(u"btnUbah")

        self.gridLayout.addWidget(self.btnUbah, 30, 3, 1, 1)

        self.txtBBTB = QLineEdit(Form)
        self.txtBBTB.setObjectName(u"txtBBTB")

        self.gridLayout.addWidget(self.txtBBTB, 11, 3, 1, 2)

        self.spnAnak = QSpinBox(Form)
        self.spnAnak.setObjectName(u"spnAnak")

        self.gridLayout.addWidget(self.spnAnak, 19, 3, 1, 2)

        self.label_11 = QLabel(Form)
        self.label_11.setObjectName(u"label_11")

        self.gridLayout.addWidget(self.label_11, 26, 0, 1, 1)

        self.label_19 = QLabel(Form)
        self.label_19.setObjectName(u"label_19")

        self.gridLayout.addWidget(self.label_19, 1, 0, 1, 1)

        self.btnHapus = QPushButton(Form)
        self.btnHapus.setObjectName(u"btnHapus")

        self.gridLayout.addWidget(self.btnHapus, 30, 4, 1, 1)

        self.label_23 = QLabel(Form)
        self.label_23.setObjectName(u"label_23")

        self.gridLayout.addWidget(self.label_23, 21, 0, 1, 1)

        self.label_6 = QLabel(Form)
        self.label_6.setObjectName(u"label_6")

        self.gridLayout.addWidget(self.label_6, 12, 0, 1, 1)

        self.label_8 = QLabel(Form)
        self.label_8.setObjectName(u"label_8")

        self.gridLayout.addWidget(self.label_8, 14, 0, 1, 1)

        self.txtTanggal = QLineEdit(Form)
        self.txtTanggal.setObjectName(u"txtTanggal")

        self.gridLayout.addWidget(self.txtTanggal, 6, 3, 1, 2)

        self.label_16 = QLabel(Form)
        self.label_16.setObjectName(u"label_16")

        self.gridLayout.addWidget(self.label_16, 16, 0, 1, 1)

        self.spnHamilKe = QSpinBox(Form)
        self.spnHamilKe.setObjectName(u"spnHamilKe")

        self.gridLayout.addWidget(self.spnHamilKe, 14, 3, 1, 2)

        self.txtTensi = QLineEdit(Form)
        self.txtTensi.setObjectName(u"txtTensi")

        self.gridLayout.addWidget(self.txtTensi, 26, 3, 1, 2)

        self.txtGolDarah = QLineEdit(Form)
        self.txtGolDarah.setObjectName(u"txtGolDarah")

        self.gridLayout.addWidget(self.txtGolDarah, 12, 3, 1, 2)

        self.label_13 = QLabel(Form)
        self.label_13.setObjectName(u"label_13")

        self.gridLayout.addWidget(self.label_13, 8, 0, 1, 1)

        self.label_22 = QLabel(Form)
        self.label_22.setObjectName(u"label_22")

        self.gridLayout.addWidget(self.label_22, 22, 0, 1, 1)

        self.label_7 = QLabel(Form)
        self.label_7.setObjectName(u"label_7")

        self.gridLayout.addWidget(self.label_7, 27, 0, 1, 1)

        self.label_24 = QLabel(Form)
        self.label_24.setObjectName(u"label_24")

        self.gridLayout.addWidget(self.label_24, 20, 0, 1, 1)

        self.label_12 = QLabel(Form)
        self.label_12.setObjectName(u"label_12")

        self.gridLayout.addWidget(self.label_12, 28, 0, 1, 1)

        self.label_5 = QLabel(Form)
        self.label_5.setObjectName(u"label_5")

        self.gridLayout.addWidget(self.label_5, 7, 0, 1, 1)

        self.txtGakin = QLineEdit(Form)
        self.txtGakin.setObjectName(u"txtGakin")

        self.gridLayout.addWidget(self.txtGakin, 28, 3, 1, 2)

        self.label_14 = QLabel(Form)
        self.label_14.setObjectName(u"label_14")

        self.gridLayout.addWidget(self.label_14, 9, 0, 1, 1)

        self.label_21 = QLabel(Form)
        self.label_21.setObjectName(u"label_21")

        self.gridLayout.addWidget(self.label_21, 23, 0, 1, 1)

        self.txtKriteria = QLineEdit(Form)
        self.txtKriteria.setObjectName(u"txtKriteria")

        self.gridLayout.addWidget(self.txtKriteria, 7, 3, 1, 2)

        self.txtID = QLineEdit(Form)
        self.txtID.setObjectName(u"txtID")

        self.gridLayout.addWidget(self.txtID, 0, 3, 1, 2)

        self.label_4 = QLabel(Form)
        self.label_4.setObjectName(u"label_4")

        self.gridLayout.addWidget(self.label_4, 6, 0, 1, 1)

        self.spnUmur = QSpinBox(Form)
        self.spnUmur.setObjectName(u"spnUmur")

        self.gridLayout.addWidget(self.spnUmur, 27, 3, 1, 2)

        self.txtResiko = QLineEdit(Form)
        self.txtResiko.setObjectName(u"txtResiko")

        self.gridLayout.addWidget(self.txtResiko, 24, 3, 1, 2)

        self.txtLILAIMT = QLineEdit(Form)
        self.txtLILAIMT.setObjectName(u"txtLILAIMT")

        self.gridLayout.addWidget(self.txtLILAIMT, 23, 3, 1, 2)

        self.txtKunjunganBayi = QLineEdit(Form)
        self.txtKunjunganBayi.setObjectName(u"txtKunjunganBayi")

        self.gridLayout.addWidget(self.txtKunjunganBayi, 22, 3, 1, 2)

        self.txtKunjunganBalita = QLineEdit(Form)
        self.txtKunjunganBalita.setObjectName(u"txtKunjunganBalita")

        self.gridLayout.addWidget(self.txtKunjunganBalita, 21, 3, 1, 2)

        self.txtKBPasca = QLineEdit(Form)
        self.txtKBPasca.setObjectName(u"txtKBPasca")

        self.gridLayout.addWidget(self.txtKBPasca, 20, 3, 1, 2)

        self.txtJarakKehamilan = QLineEdit(Form)
        self.txtJarakKehamilan.setObjectName(u"txtJarakKehamilan")

        self.gridLayout.addWidget(self.txtJarakKehamilan, 18, 3, 1, 2)

        self.txtImunisasiT = QLineEdit(Form)
        self.txtImunisasiT.setObjectName(u"txtImunisasiT")

        self.gridLayout.addWidget(self.txtImunisasiT, 17, 3, 1, 2)

        self.txtIbuNifas = QLineEdit(Form)
        self.txtIbuNifas.setObjectName(u"txtIbuNifas")

        self.gridLayout.addWidget(self.txtIbuNifas, 16, 3, 1, 2)

        self.txtHB = QLineEdit(Form)
        self.txtHB.setObjectName(u"txtHB")

        self.gridLayout.addWidget(self.txtHB, 15, 3, 1, 2)

        self.txtALKI = QLineEdit(Form)
        self.txtALKI.setObjectName(u"txtALKI")

        self.gridLayout.addWidget(self.txtALKI, 9, 3, 1, 2)

        self.txt4T = QLineEdit(Form)
        self.txt4T.setObjectName(u"txt4T")

        self.gridLayout.addWidget(self.txt4T, 8, 3, 1, 2)

        self.txtLanjutanID = QLineEdit(Form)
        self.txtLanjutanID.setObjectName(u"txtLanjutanID")

        self.gridLayout.addWidget(self.txtLanjutanID, 1, 3, 1, 2)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.label.setText(QCoreApplication.translate("Form", u"ID Pemeriksaan", None))
        self.label_15.setText(QCoreApplication.translate("Form", u"HB", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"Pegawai", None))
        self.label_20.setText(QCoreApplication.translate("Form", u"Pendeteksi Faktor Resiko", None))
        self.label_10.setText(QCoreApplication.translate("Form", u"BB & TB", None))
        self.label_18.setText(QCoreApplication.translate("Form", u"Jarak Kehamilan", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"Pasien", None))
        self.label_17.setText(QCoreApplication.translate("Form", u"Imunisasi tetanus", None))
        self.label_9.setText(QCoreApplication.translate("Form", u"Jumlah Anak", None))
        self.btnSimpan.setText(QCoreApplication.translate("Form", u"Simpan", None))
        self.btnUbah.setText(QCoreApplication.translate("Form", u"Ubah", None))
        self.label_11.setText(QCoreApplication.translate("Form", u"Tensi/ROT/MAP", None))
        self.label_19.setText(QCoreApplication.translate("Form", u"Pemeriksaan Lanjutan", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"Hapus", None))
        self.label_23.setText(QCoreApplication.translate("Form", u"Kunjungan Balita", None))
        self.label_6.setText(QCoreApplication.translate("Form", u"Golongan Darah", None))
        self.label_8.setText(QCoreApplication.translate("Form", u"Hamil Ke", None))
        self.label_16.setText(QCoreApplication.translate("Form", u"Status Ibu Nifas", None))
        self.label_13.setText(QCoreApplication.translate("Form", u"Pemeriksaan 4T", None))
        self.label_22.setText(QCoreApplication.translate("Form", u"Kunjungan Bayi", None))
        self.label_7.setText(QCoreApplication.translate("Form", u"Umur Kehamilan", None))
        self.label_24.setText(QCoreApplication.translate("Form", u"KB Pasca Persalinan", None))
        self.label_12.setText(QCoreApplication.translate("Form", u"Status Gakin", None))
        self.label_5.setText(QCoreApplication.translate("Form", u"Kriteria Pasien", None))
        self.label_14.setText(QCoreApplication.translate("Form", u"Pemeriksaan ALKI", None))
        self.label_21.setText(QCoreApplication.translate("Form", u"LILA dan IMT", None))
        self.label_4.setText(QCoreApplication.translate("Form", u"Tanggal Pemeriksaan", None))
    # retranslateUi

