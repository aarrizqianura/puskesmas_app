# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'pasien.ui'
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
        Form.resize(879, 608)
        self.gridLayout = QGridLayout(Form)
        self.gridLayout.setObjectName(u"gridLayout")
        self.label_12 = QLabel(Form)
        self.label_12.setObjectName(u"label_12")

        self.gridLayout.addWidget(self.label_12, 10, 0, 1, 1)

        self.txtAlamat = QLineEdit(Form)
        self.txtAlamat.setObjectName(u"txtAlamat")

        self.gridLayout.addWidget(self.txtAlamat, 6, 1, 1, 2)

        self.label_10 = QLabel(Form)
        self.label_10.setObjectName(u"label_10")

        self.gridLayout.addWidget(self.label_10, 9, 0, 1, 1)

        self.btnUbah = QPushButton(Form)
        self.btnUbah.setObjectName(u"btnUbah")

        self.gridLayout.addWidget(self.btnUbah, 12, 1, 1, 1)

        self.label_8 = QLabel(Form)
        self.label_8.setObjectName(u"label_8")

        self.gridLayout.addWidget(self.label_8, 7, 0, 1, 1)

        self.tabelPasien = QTableWidget(Form)
        if (self.tabelPasien.columnCount() < 12):
            self.tabelPasien.setColumnCount(12)
        __qtablewidgetitem = QTableWidgetItem()
        self.tabelPasien.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tabelPasien.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tabelPasien.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tabelPasien.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tabelPasien.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.tabelPasien.setHorizontalHeaderItem(5, __qtablewidgetitem5)
        __qtablewidgetitem6 = QTableWidgetItem()
        self.tabelPasien.setHorizontalHeaderItem(6, __qtablewidgetitem6)
        __qtablewidgetitem7 = QTableWidgetItem()
        self.tabelPasien.setHorizontalHeaderItem(7, __qtablewidgetitem7)
        __qtablewidgetitem8 = QTableWidgetItem()
        self.tabelPasien.setHorizontalHeaderItem(8, __qtablewidgetitem8)
        __qtablewidgetitem9 = QTableWidgetItem()
        self.tabelPasien.setHorizontalHeaderItem(9, __qtablewidgetitem9)
        __qtablewidgetitem10 = QTableWidgetItem()
        self.tabelPasien.setHorizontalHeaderItem(10, __qtablewidgetitem10)
        __qtablewidgetitem11 = QTableWidgetItem()
        self.tabelPasien.setHorizontalHeaderItem(11, __qtablewidgetitem11)
        self.tabelPasien.setObjectName(u"tabelPasien")

        self.gridLayout.addWidget(self.tabelPasien, 14, 0, 1, 3)

        self.label_13 = QLabel(Form)
        self.label_13.setObjectName(u"label_13")

        self.gridLayout.addWidget(self.label_13, 11, 0, 1, 1)

        self.cmbWilayah = QComboBox(Form)
        self.cmbWilayah.setObjectName(u"cmbWilayah")

        self.gridLayout.addWidget(self.cmbWilayah, 1, 1, 1, 2)

        self.txtTglLahir = QLineEdit(Form)
        self.txtTglLahir.setObjectName(u"txtTglLahir")

        self.gridLayout.addWidget(self.txtTglLahir, 11, 1, 1, 2)

        self.label_3 = QLabel(Form)
        self.label_3.setObjectName(u"label_3")

        self.gridLayout.addWidget(self.label_3, 2, 0, 1, 1)

        self.label_7 = QLabel(Form)
        self.label_7.setObjectName(u"label_7")

        self.gridLayout.addWidget(self.label_7, 6, 0, 1, 1)

        self.label_5 = QLabel(Form)
        self.label_5.setObjectName(u"label_5")

        self.gridLayout.addWidget(self.label_5, 4, 0, 1, 1)

        self.label_2 = QLabel(Form)
        self.label_2.setObjectName(u"label_2")

        self.gridLayout.addWidget(self.label_2, 1, 0, 1, 1)

        self.label = QLabel(Form)
        self.label.setObjectName(u"label")

        self.gridLayout.addWidget(self.label, 0, 0, 1, 1)

        self.label_6 = QLabel(Form)
        self.label_6.setObjectName(u"label_6")

        self.gridLayout.addWidget(self.label_6, 5, 0, 1, 1)

        self.cmbPegawai = QComboBox(Form)
        self.cmbPegawai.setObjectName(u"cmbPegawai")

        self.gridLayout.addWidget(self.cmbPegawai, 2, 1, 1, 2)

        self.txtID = QLineEdit(Form)
        self.txtID.setObjectName(u"txtID")

        self.gridLayout.addWidget(self.txtID, 0, 1, 1, 2)

        self.spnBBL = QSpinBox(Form)
        self.spnBBL.setObjectName(u"spnBBL")

        self.gridLayout.addWidget(self.spnBBL, 8, 1, 1, 2)

        self.cmbJK = QComboBox(Form)
        self.cmbJK.setObjectName(u"cmbJK")

        self.gridLayout.addWidget(self.cmbJK, 7, 1, 1, 2)

        self.txtKtpIbu = QLineEdit(Form)
        self.txtKtpIbu.setObjectName(u"txtKtpIbu")

        self.gridLayout.addWidget(self.txtKtpIbu, 9, 1, 1, 2)

        self.txtKtpSuami = QLineEdit(Form)
        self.txtKtpSuami.setObjectName(u"txtKtpSuami")

        self.gridLayout.addWidget(self.txtKtpSuami, 10, 1, 1, 2)

        self.label_4 = QLabel(Form)
        self.label_4.setObjectName(u"label_4")

        self.gridLayout.addWidget(self.label_4, 3, 0, 1, 1)

        self.txtNamaIbu = QLineEdit(Form)
        self.txtNamaIbu.setObjectName(u"txtNamaIbu")

        self.gridLayout.addWidget(self.txtNamaIbu, 3, 1, 1, 2)

        self.txtNamaAnak = QLineEdit(Form)
        self.txtNamaAnak.setObjectName(u"txtNamaAnak")

        self.gridLayout.addWidget(self.txtNamaAnak, 5, 1, 1, 2)

        self.label_9 = QLabel(Form)
        self.label_9.setObjectName(u"label_9")

        self.gridLayout.addWidget(self.label_9, 8, 0, 1, 1)

        self.btnSimpan = QPushButton(Form)
        self.btnSimpan.setObjectName(u"btnSimpan")

        self.gridLayout.addWidget(self.btnSimpan, 12, 0, 1, 1)

        self.btnHapus = QPushButton(Form)
        self.btnHapus.setObjectName(u"btnHapus")

        self.gridLayout.addWidget(self.btnHapus, 12, 2, 1, 1)

        self.txtNamaSuami = QLineEdit(Form)
        self.txtNamaSuami.setObjectName(u"txtNamaSuami")

        self.gridLayout.addWidget(self.txtNamaSuami, 4, 1, 1, 2)

        self.txtCari = QLineEdit(Form)
        self.txtCari.setObjectName(u"txtCari")

        self.gridLayout.addWidget(self.txtCari, 13, 0, 1, 3)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.label_12.setText(QCoreApplication.translate("Form", u"KTP Suami", None))
        self.label_10.setText(QCoreApplication.translate("Form", u"KTP Ibu", None))
        self.btnUbah.setText(QCoreApplication.translate("Form", u"Ubah", None))
        self.label_8.setText(QCoreApplication.translate("Form", u"Jenis Kelamin Bayi", None))
        ___qtablewidgetitem = self.tabelPasien.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"ID_Pasien", None));
        ___qtablewidgetitem1 = self.tabelPasien.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"ID_Wilayah", None));
        ___qtablewidgetitem2 = self.tabelPasien.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"ID_Pegawai", None));
        ___qtablewidgetitem3 = self.tabelPasien.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Form", u"Nama_Ibu", None));
        ___qtablewidgetitem4 = self.tabelPasien.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("Form", u"Nama_Suami", None));
        ___qtablewidgetitem5 = self.tabelPasien.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("Form", u"Nama_Anak", None));
        ___qtablewidgetitem6 = self.tabelPasien.horizontalHeaderItem(6)
        ___qtablewidgetitem6.setText(QCoreApplication.translate("Form", u"Alamat_Pasien", None));
        ___qtablewidgetitem7 = self.tabelPasien.horizontalHeaderItem(7)
        ___qtablewidgetitem7.setText(QCoreApplication.translate("Form", u"Jenis_Kelamin_Bayi", None));
        ___qtablewidgetitem8 = self.tabelPasien.horizontalHeaderItem(8)
        ___qtablewidgetitem8.setText(QCoreApplication.translate("Form", u"Berat_Badan_Lahir", None));
        ___qtablewidgetitem9 = self.tabelPasien.horizontalHeaderItem(9)
        ___qtablewidgetitem9.setText(QCoreApplication.translate("Form", u"KTP_Ibu", None));
        ___qtablewidgetitem10 = self.tabelPasien.horizontalHeaderItem(10)
        ___qtablewidgetitem10.setText(QCoreApplication.translate("Form", u"KTP_Suami", None));
        ___qtablewidgetitem11 = self.tabelPasien.horizontalHeaderItem(11)
        ___qtablewidgetitem11.setText(QCoreApplication.translate("Form", u"Tanggal_Lahir", None));
        self.label_13.setText(QCoreApplication.translate("Form", u"Tanggal Lahir", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"Pegawai", None))
        self.label_7.setText(QCoreApplication.translate("Form", u"Alamat Pasien", None))
        self.label_5.setText(QCoreApplication.translate("Form", u"Nama Suami", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"Wilayah", None))
        self.label.setText(QCoreApplication.translate("Form", u"ID Pasien", None))
        self.label_6.setText(QCoreApplication.translate("Form", u"Nama Anak", None))
        self.label_4.setText(QCoreApplication.translate("Form", u"Nama Ibu", None))
        self.label_9.setText(QCoreApplication.translate("Form", u"Berat Badan Lahir", None))
        self.btnSimpan.setText(QCoreApplication.translate("Form", u"Simpan", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"Hapus", None))
    # retranslateUi

