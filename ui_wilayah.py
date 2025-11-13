# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'wilayah.ui'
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
from PySide6.QtWidgets import (QApplication, QGridLayout, QHeaderView, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QSpinBox,
    QTableWidget, QTableWidgetItem, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(886, 285)
        self.gridLayout = QGridLayout(Form)
        self.gridLayout.setObjectName(u"gridLayout")
        self.txtKelurahan = QLineEdit(Form)
        self.txtKelurahan.setObjectName(u"txtKelurahan")

        self.gridLayout.addWidget(self.txtKelurahan, 2, 1, 1, 2)

        self.label_2 = QLabel(Form)
        self.label_2.setObjectName(u"label_2")

        self.gridLayout.addWidget(self.label_2, 1, 0, 1, 1)

        self.label = QLabel(Form)
        self.label.setObjectName(u"label")

        self.gridLayout.addWidget(self.label, 0, 0, 1, 1)

        self.tabelWilayah = QTableWidget(Form)
        if (self.tabelWilayah.columnCount() < 3):
            self.tabelWilayah.setColumnCount(3)
        __qtablewidgetitem = QTableWidgetItem()
        self.tabelWilayah.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tabelWilayah.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tabelWilayah.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        self.tabelWilayah.setObjectName(u"tabelWilayah")

        self.gridLayout.addWidget(self.tabelWilayah, 5, 0, 1, 3)

        self.btnSimpan = QPushButton(Form)
        self.btnSimpan.setObjectName(u"btnSimpan")

        self.gridLayout.addWidget(self.btnSimpan, 3, 0, 1, 1)

        self.btnUbah = QPushButton(Form)
        self.btnUbah.setObjectName(u"btnUbah")

        self.gridLayout.addWidget(self.btnUbah, 3, 1, 1, 1)

        self.spnRW = QSpinBox(Form)
        self.spnRW.setObjectName(u"spnRW")

        self.gridLayout.addWidget(self.spnRW, 1, 1, 1, 2)

        self.btnHapus = QPushButton(Form)
        self.btnHapus.setObjectName(u"btnHapus")

        self.gridLayout.addWidget(self.btnHapus, 3, 2, 1, 1)

        self.label_3 = QLabel(Form)
        self.label_3.setObjectName(u"label_3")

        self.gridLayout.addWidget(self.label_3, 2, 0, 1, 1)

        self.txtID = QLineEdit(Form)
        self.txtID.setObjectName(u"txtID")

        self.gridLayout.addWidget(self.txtID, 0, 1, 1, 2)

        self.txtCari = QLineEdit(Form)
        self.txtCari.setObjectName(u"txtCari")

        self.gridLayout.addWidget(self.txtCari, 4, 0, 1, 3)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"Nomor RW", None))
        self.label.setText(QCoreApplication.translate("Form", u"ID Wilayah", None))
        ___qtablewidgetitem = self.tabelWilayah.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"ID_Wilayah", None));
        ___qtablewidgetitem1 = self.tabelWilayah.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"nomor_RW", None));
        ___qtablewidgetitem2 = self.tabelWilayah.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"Nama_Kelurahan", None));
        self.btnSimpan.setText(QCoreApplication.translate("Form", u"Simpan", None))
        self.btnUbah.setText(QCoreApplication.translate("Form", u"Ubah", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"Hapus", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"Nama Kelurahan", None))
    # retranslateUi

