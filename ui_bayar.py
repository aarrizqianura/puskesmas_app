# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'bayar.ui'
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
    QLineEdit, QPushButton, QSizePolicy, QTableWidget,
    QTableWidgetItem, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(400, 440)
        self.gridLayout = QGridLayout(Form)
        self.gridLayout.setObjectName(u"gridLayout")
        self.tabelBayar = QTableWidget(Form)
        if (self.tabelBayar.columnCount() < 5):
            self.tabelBayar.setColumnCount(5)
        __qtablewidgetitem = QTableWidgetItem()
        self.tabelBayar.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tabelBayar.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tabelBayar.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tabelBayar.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tabelBayar.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        self.tabelBayar.setObjectName(u"tabelBayar")

        self.gridLayout.addWidget(self.tabelBayar, 6, 0, 1, 4)

        self.label_4 = QLabel(Form)
        self.label_4.setObjectName(u"label_4")

        self.gridLayout.addWidget(self.label_4, 3, 1, 1, 1)

        self.label = QLabel(Form)
        self.label.setObjectName(u"label")

        self.gridLayout.addWidget(self.label, 0, 1, 1, 1)

        self.label_3 = QLabel(Form)
        self.label_3.setObjectName(u"label_3")

        self.gridLayout.addWidget(self.label_3, 2, 1, 1, 1)

        self.btnSimpan = QPushButton(Form)
        self.btnSimpan.setObjectName(u"btnSimpan")

        self.gridLayout.addWidget(self.btnSimpan, 5, 1, 1, 1)

        self.label_5 = QLabel(Form)
        self.label_5.setObjectName(u"label_5")

        self.gridLayout.addWidget(self.label_5, 4, 1, 1, 1)

        self.label_2 = QLabel(Form)
        self.label_2.setObjectName(u"label_2")

        self.gridLayout.addWidget(self.label_2, 1, 1, 1, 1)

        self.btnUbah = QPushButton(Form)
        self.btnUbah.setObjectName(u"btnUbah")

        self.gridLayout.addWidget(self.btnUbah, 5, 2, 1, 1)

        self.txtTotal = QLineEdit(Form)
        self.txtTotal.setObjectName(u"txtTotal")
        self.txtTotal.setEnabled(False)
        self.txtTotal.setReadOnly(True)

        self.gridLayout.addWidget(self.txtTotal, 4, 2, 1, 1)

        self.txtJumlah = QLineEdit(Form)
        self.txtJumlah.setObjectName(u"txtJumlah")

        self.gridLayout.addWidget(self.txtJumlah, 3, 2, 1, 1)

        self.txtHarga = QLineEdit(Form)
        self.txtHarga.setObjectName(u"txtHarga")

        self.gridLayout.addWidget(self.txtHarga, 2, 2, 1, 1)

        self.txtNama = QLineEdit(Form)
        self.txtNama.setObjectName(u"txtNama")

        self.gridLayout.addWidget(self.txtNama, 1, 2, 1, 1)

        self.txtKode = QLineEdit(Form)
        self.txtKode.setObjectName(u"txtKode")

        self.gridLayout.addWidget(self.txtKode, 0, 2, 1, 1)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        ___qtablewidgetitem = self.tabelBayar.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"KODE", None));
        ___qtablewidgetitem1 = self.tabelBayar.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"NAMA BARANG", None));
        ___qtablewidgetitem2 = self.tabelBayar.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"HARGA", None));
        ___qtablewidgetitem3 = self.tabelBayar.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Form", u"JUMLAH", None));
        ___qtablewidgetitem4 = self.tabelBayar.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("Form", u"TOTAL", None));
        self.label_4.setText(QCoreApplication.translate("Form", u"Jumlah", None))
        self.label.setText(QCoreApplication.translate("Form", u"Kode", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"Harga", None))
        self.btnSimpan.setText(QCoreApplication.translate("Form", u"Simpan", None))
        self.label_5.setText(QCoreApplication.translate("Form", u"Total", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"Nama Barang", None))
        self.btnUbah.setText(QCoreApplication.translate("Form", u"Ubah", None))
    # retranslateUi

