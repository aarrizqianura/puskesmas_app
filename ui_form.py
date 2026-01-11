# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QMainWindow, QMenu, QMenuBar,
    QSizePolicy, QStackedWidget, QStatusBar, QVBoxLayout,
    QWidget)

class Ui_main(object):
    def setupUi(self, main):
        if not main.objectName():
            main.setObjectName(u"main")
        main.resize(800, 600)
        self.actPegawai = QAction(main)
        self.actPegawai.setObjectName(u"actPegawai")
        self.actJabatan = QAction(main)
        self.actJabatan.setObjectName(u"actJabatan")
        self.actPasien = QAction(main)
        self.actPasien.setObjectName(u"actPasien")
        self.actWilayah = QAction(main)
        self.actWilayah.setObjectName(u"actWilayah")
        self.actPemeriksaanAwal = QAction(main)
        self.actPemeriksaanAwal.setObjectName(u"actPemeriksaanAwal")
        self.actPemeriksaanLanjutan = QAction(main)
        self.actPemeriksaanLanjutan.setObjectName(u"actPemeriksaanLanjutan")
        self.actionBayar = QAction(main)
        self.actionBayar.setObjectName(u"actionBayar")
        self.centralwidget = QWidget(main)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.stackedWidget = QStackedWidget(self.centralwidget)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.page = QWidget()
        self.page.setObjectName(u"page")
        self.stackedWidget.addWidget(self.page)
        self.page_2 = QWidget()
        self.page_2.setObjectName(u"page_2")
        self.stackedWidget.addWidget(self.page_2)

        self.verticalLayout.addWidget(self.stackedWidget)

        main.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(main)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 800, 25))
        self.menuForm_Pendataan = QMenu(self.menubar)
        self.menuForm_Pendataan.setObjectName(u"menuForm_Pendataan")
        main.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(main)
        self.statusbar.setObjectName(u"statusbar")
        main.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuForm_Pendataan.menuAction())
        self.menuForm_Pendataan.addAction(self.actPegawai)
        self.menuForm_Pendataan.addAction(self.actJabatan)
        self.menuForm_Pendataan.addAction(self.actPasien)
        self.menuForm_Pendataan.addAction(self.actWilayah)

        self.retranslateUi(main)

        QMetaObject.connectSlotsByName(main)
    # setupUi

    def retranslateUi(self, main):
        main.setWindowTitle(QCoreApplication.translate("main", u"main", None))
        self.actPegawai.setText(QCoreApplication.translate("main", u"Data Pegawai", None))
        self.actJabatan.setText(QCoreApplication.translate("main", u"Data Jabatan", None))
        self.actPasien.setText(QCoreApplication.translate("main", u"Data Pasien", None))
        self.actWilayah.setText(QCoreApplication.translate("main", u"Data Wilayah", None))
        self.actPemeriksaanAwal.setText(QCoreApplication.translate("main", u"Pemeriksaan Awal", None))
        self.actPemeriksaanLanjutan.setText(QCoreApplication.translate("main", u"Pemeriksaan Lanjutan", None))
        self.actionBayar.setText(QCoreApplication.translate("main", u"Bayar", None))
        self.menuForm_Pendataan.setTitle(QCoreApplication.translate("main", u"Form Pendataan", None))
    # retranslateUi

