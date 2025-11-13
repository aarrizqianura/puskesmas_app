# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'pegawai.ui'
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
    QTableWidget, QTableWidgetItem, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(881, 356)
        self.gridLayout = QGridLayout(Form)
        self.gridLayout.setObjectName(u"gridLayout")
        self.txtAlamat = QLineEdit(Form)
        self.txtAlamat.setObjectName(u"txtAlamat")

        self.gridLayout.addWidget(self.txtAlamat, 3, 1, 1, 2)

        self.txtID = QLineEdit(Form)
        self.txtID.setObjectName(u"txtID")

        self.gridLayout.addWidget(self.txtID, 0, 1, 1, 2)

        self.tabelPegawai = QTableWidget(Form)
        if (self.tabelPegawai.columnCount() < 6):
            self.tabelPegawai.setColumnCount(6)
        __qtablewidgetitem = QTableWidgetItem()
        self.tabelPegawai.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tabelPegawai.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tabelPegawai.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tabelPegawai.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tabelPegawai.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.tabelPegawai.setHorizontalHeaderItem(5, __qtablewidgetitem5)
        self.tabelPegawai.setObjectName(u"tabelPegawai")

        self.gridLayout.addWidget(self.tabelPegawai, 8, 0, 1, 3)

        self.label = QLabel(Form)
        self.label.setObjectName(u"label")

        self.gridLayout.addWidget(self.label, 0, 0, 1, 1)

        self.cmbJabatan = QComboBox(Form)
        self.cmbJabatan.setObjectName(u"cmbJabatan")

        self.gridLayout.addWidget(self.cmbJabatan, 4, 1, 1, 2)

        self.txtPassword = QLineEdit(Form)
        self.txtPassword.setObjectName(u"txtPassword")

        self.gridLayout.addWidget(self.txtPassword, 5, 1, 1, 2)

        self.label_5 = QLabel(Form)
        self.label_5.setObjectName(u"label_5")

        self.gridLayout.addWidget(self.label_5, 4, 0, 1, 1)

        self.label_4 = QLabel(Form)
        self.label_4.setObjectName(u"label_4")

        self.gridLayout.addWidget(self.label_4, 3, 0, 1, 1)

        self.label_3 = QLabel(Form)
        self.label_3.setObjectName(u"label_3")

        self.gridLayout.addWidget(self.label_3, 2, 0, 1, 1)

        self.btnUbah = QPushButton(Form)
        self.btnUbah.setObjectName(u"btnUbah")

        self.gridLayout.addWidget(self.btnUbah, 6, 1, 1, 1)

        self.txtNama = QLineEdit(Form)
        self.txtNama.setObjectName(u"txtNama")

        self.gridLayout.addWidget(self.txtNama, 1, 1, 1, 2)

        self.btnHapus = QPushButton(Form)
        self.btnHapus.setObjectName(u"btnHapus")

        self.gridLayout.addWidget(self.btnHapus, 6, 2, 1, 1)

        self.label_6 = QLabel(Form)
        self.label_6.setObjectName(u"label_6")

        self.gridLayout.addWidget(self.label_6, 5, 0, 1, 1)

        self.label_2 = QLabel(Form)
        self.label_2.setObjectName(u"label_2")

        self.gridLayout.addWidget(self.label_2, 1, 0, 1, 1)

        self.txtTelp = QLineEdit(Form)
        self.txtTelp.setObjectName(u"txtTelp")

        self.gridLayout.addWidget(self.txtTelp, 2, 1, 1, 2)

        self.btnSimpan = QPushButton(Form)
        self.btnSimpan.setObjectName(u"btnSimpan")

        self.gridLayout.addWidget(self.btnSimpan, 6, 0, 1, 1)

        self.txtCari = QLineEdit(Form)
        self.txtCari.setObjectName(u"txtCari")

        self.gridLayout.addWidget(self.txtCari, 7, 0, 1, 3)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        ___qtablewidgetitem = self.tabelPegawai.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"ID_Pegawai", None));
        ___qtablewidgetitem1 = self.tabelPegawai.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"Nama_Pegawai", None));
        ___qtablewidgetitem2 = self.tabelPegawai.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"No_Telp_Pegawai", None));
        ___qtablewidgetitem3 = self.tabelPegawai.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Form", u"Alamat_Peg", None));
        ___qtablewidgetitem4 = self.tabelPegawai.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("Form", u"ID_Jabatan", None));
        ___qtablewidgetitem5 = self.tabelPegawai.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("Form", u"Password", None));
        self.label.setText(QCoreApplication.translate("Form", u"ID Pegawai", None))
        self.label_5.setText(QCoreApplication.translate("Form", u"Jabatan", None))
        self.label_4.setText(QCoreApplication.translate("Form", u"Alamat", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"No. Telepon", None))
        self.btnUbah.setText(QCoreApplication.translate("Form", u"Ubah", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"Hapus", None))
        self.label_6.setText(QCoreApplication.translate("Form", u"Password", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"Nama pegawai", None))
        self.btnSimpan.setText(QCoreApplication.translate("Form", u"Simpan", None))
    # retranslateUi

