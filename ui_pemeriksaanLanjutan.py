# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'pemeriksaanLanjutan.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QDateEdit, QGridLayout,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QSpinBox, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(525, 668)
        self.gridLayout = QGridLayout(Form)
        self.gridLayout.setObjectName(u"gridLayout")
        self.txtStatus = QLineEdit(Form)
        self.txtStatus.setObjectName(u"txtStatus")

        self.gridLayout.addWidget(self.txtStatus, 5, 1, 1, 2)

        self.spnBB = QSpinBox(Form)
        self.spnBB.setObjectName(u"spnBB")

        self.gridLayout.addWidget(self.spnBB, 6, 1, 1, 2)

        self.txtID = QLineEdit(Form)
        self.txtID.setObjectName(u"txtID")

        self.gridLayout.addWidget(self.txtID, 0, 1, 1, 2)

        self.cmbPegawai = QComboBox(Form)
        self.cmbPegawai.setObjectName(u"cmbPegawai")

        self.gridLayout.addWidget(self.cmbPegawai, 1, 1, 1, 2)

        self.txtKetKB = QLineEdit(Form)
        self.txtKetKB.setObjectName(u"txtKetKB")

        self.gridLayout.addWidget(self.txtKetKB, 21, 1, 1, 2)

        self.label_5 = QLabel(Form)
        self.label_5.setObjectName(u"label_5")

        self.gridLayout.addWidget(self.label_5, 4, 0, 1, 1)

        self.btnSimpan = QPushButton(Form)
        self.btnSimpan.setObjectName(u"btnSimpan")

        self.gridLayout.addWidget(self.btnSimpan, 23, 0, 1, 1)

        self.label_6 = QLabel(Form)
        self.label_6.setObjectName(u"label_6")

        self.gridLayout.addWidget(self.label_6, 5, 0, 1, 1)

        self.label_13 = QLabel(Form)
        self.label_13.setObjectName(u"label_13")

        self.gridLayout.addWidget(self.label_13, 21, 0, 1, 1)

        self.txtImunisasi = QLineEdit(Form)
        self.txtImunisasi.setObjectName(u"txtImunisasi")

        self.gridLayout.addWidget(self.txtImunisasi, 12, 1, 1, 2)

        self.label_16 = QLabel(Form)
        self.label_16.setObjectName(u"label_16")

        self.gridLayout.addWidget(self.label_16, 13, 0, 1, 1)

        self.label_12 = QLabel(Form)
        self.label_12.setObjectName(u"label_12")

        self.gridLayout.addWidget(self.label_12, 18, 0, 1, 1)

        self.label_2 = QLabel(Form)
        self.label_2.setObjectName(u"label_2")

        self.gridLayout.addWidget(self.label_2, 1, 0, 1, 1)

        self.btnUbah = QPushButton(Form)
        self.btnUbah.setObjectName(u"btnUbah")

        self.gridLayout.addWidget(self.btnUbah, 23, 1, 1, 1)

        self.label_4 = QLabel(Form)
        self.label_4.setObjectName(u"label_4")

        self.gridLayout.addWidget(self.label_4, 3, 0, 1, 1)

        self.label_15 = QLabel(Form)
        self.label_15.setObjectName(u"label_15")

        self.gridLayout.addWidget(self.label_15, 11, 0, 1, 1)

        self.cmbJK = QComboBox(Form)
        self.cmbJK.setObjectName(u"cmbJK")

        self.gridLayout.addWidget(self.cmbJK, 7, 1, 1, 2)

        self.label_8 = QLabel(Form)
        self.label_8.setObjectName(u"label_8")

        self.gridLayout.addWidget(self.label_8, 7, 0, 1, 1)

        self.label_3 = QLabel(Form)
        self.label_3.setObjectName(u"label_3")

        self.gridLayout.addWidget(self.label_3, 2, 0, 1, 1)

        self.label_11 = QLabel(Form)
        self.label_11.setObjectName(u"label_11")

        self.gridLayout.addWidget(self.label_11, 14, 0, 1, 1)

        self.label = QLabel(Form)
        self.label.setObjectName(u"label")

        self.gridLayout.addWidget(self.label, 0, 0, 1, 1)

        self.txtKetBalita = QLineEdit(Form)
        self.txtKetBalita.setObjectName(u"txtKetBalita")

        self.gridLayout.addWidget(self.txtKetBalita, 18, 1, 1, 2)

        self.label_17 = QLabel(Form)
        self.label_17.setObjectName(u"label_17")

        self.gridLayout.addWidget(self.label_17, 15, 0, 1, 1)

        self.label_10 = QLabel(Form)
        self.label_10.setObjectName(u"label_10")

        self.gridLayout.addWidget(self.label_10, 10, 0, 1, 1)

        self.txtKetKehamilan = QLineEdit(Form)
        self.txtKetKehamilan.setObjectName(u"txtKetKehamilan")

        self.gridLayout.addWidget(self.txtKetKehamilan, 10, 1, 1, 2)

        self.txtKetBayi = QLineEdit(Form)
        self.txtKetBayi.setObjectName(u"txtKetBayi")

        self.gridLayout.addWidget(self.txtKetBayi, 14, 1, 1, 2)

        self.btnHapus = QPushButton(Form)
        self.btnHapus.setObjectName(u"btnHapus")

        self.gridLayout.addWidget(self.btnHapus, 23, 2, 1, 1)

        self.label_7 = QLabel(Form)
        self.label_7.setObjectName(u"label_7")

        self.gridLayout.addWidget(self.label_7, 6, 0, 1, 1)

        self.label_14 = QLabel(Form)
        self.label_14.setObjectName(u"label_14")

        self.gridLayout.addWidget(self.label_14, 9, 0, 1, 1)

        self.txtKunjunganIbu = QLineEdit(Form)
        self.txtKunjunganIbu.setObjectName(u"txtKunjunganIbu")

        self.gridLayout.addWidget(self.txtKunjunganIbu, 3, 1, 1, 2)

        self.txtPenolong = QLineEdit(Form)
        self.txtPenolong.setObjectName(u"txtPenolong")

        self.gridLayout.addWidget(self.txtPenolong, 4, 1, 1, 2)

        self.label_9 = QLabel(Form)
        self.label_9.setObjectName(u"label_9")

        self.gridLayout.addWidget(self.label_9, 12, 0, 1, 1)

        self.cmbPAwal = QComboBox(Form)
        self.cmbPAwal.setObjectName(u"cmbPAwal")

        self.gridLayout.addWidget(self.cmbPAwal, 2, 1, 1, 2)

        self.label_18 = QLabel(Form)
        self.label_18.setObjectName(u"label_18")

        self.gridLayout.addWidget(self.label_18, 19, 0, 1, 1)

        self.spnKunjunganKB = QSpinBox(Form)
        self.spnKunjunganKB.setObjectName(u"spnKunjunganKB")

        self.gridLayout.addWidget(self.spnKunjunganKB, 19, 1, 1, 2)

        self.txtPertumbuhan = QLineEdit(Form)
        self.txtPertumbuhan.setObjectName(u"txtPertumbuhan")

        self.gridLayout.addWidget(self.txtPertumbuhan, 15, 1, 1, 2)

        self.txtMeninggal = QLineEdit(Form)
        self.txtMeninggal.setObjectName(u"txtMeninggal")

        self.gridLayout.addWidget(self.txtMeninggal, 13, 1, 1, 2)

        self.txtTimbang = QLineEdit(Form)
        self.txtTimbang.setObjectName(u"txtTimbang")

        self.gridLayout.addWidget(self.txtTimbang, 11, 1, 1, 2)

        self.dtNifas = QDateEdit(Form)
        self.dtNifas.setObjectName(u"dtNifas")

        self.gridLayout.addWidget(self.dtNifas, 9, 1, 1, 2)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.label_5.setText(QCoreApplication.translate("Form", u"Penolong Persalinan", None))
        self.btnSimpan.setText(QCoreApplication.translate("Form", u"Simpan", None))
        self.label_6.setText(QCoreApplication.translate("Form", u"Status kelahiran", None))
        self.label_13.setText(QCoreApplication.translate("Form", u"Keterangan KB", None))
        self.label_16.setText(QCoreApplication.translate("Form", u"Keterangan Meninggal", None))
        self.label_12.setText(QCoreApplication.translate("Form", u"Keterangan Balita", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"Pegawai Pemeriksa", None))
        self.btnUbah.setText(QCoreApplication.translate("Form", u"Ubah", None))
        self.label_4.setText(QCoreApplication.translate("Form", u"Kunjungan Ibu", None))
        self.label_15.setText(QCoreApplication.translate("Form", u"Hasil Penimbangan Bayi", None))
        self.cmbJK.setCurrentText("")
        self.label_8.setText(QCoreApplication.translate("Form", u"Jenis Kelamin bayi", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"Pemeriksaan Awal", None))
        self.label_11.setText(QCoreApplication.translate("Form", u"Keterangan Bayi", None))
        self.label.setText(QCoreApplication.translate("Form", u"ID Pemeriksaan Lanjutan", None))
        self.label_17.setText(QCoreApplication.translate("Form", u"Status Pertumbuhan Balita", None))
        self.label_10.setText(QCoreApplication.translate("Form", u"Keterangan Kehamilan", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"Hapus", None))
        self.label_7.setText(QCoreApplication.translate("Form", u"Berat Badan Lahir", None))
        self.label_14.setText(QCoreApplication.translate("Form", u"Kunjungan Nifas", None))
        self.label_9.setText(QCoreApplication.translate("Form", u"Imunisasi Bayi", None))
        self.label_18.setText(QCoreApplication.translate("Form", u"Kunjungan KB", None))
    # retranslateUi

