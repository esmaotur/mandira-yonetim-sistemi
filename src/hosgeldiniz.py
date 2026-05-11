import sys
from PyQt5 import QtWidgets
from PyQt5.QtWidgets import *
from hosgeldinizui import *
from giris import *
from kayitol import *
from hayvanbilgigiris import *
from suttakip import *
from hayvankesim import *
from menu import *
import sqlite3

class hosgeldiniz(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        self.ui = Ui_hosgeldiniz()
        self.ui.setupUi(self)
        self.ui.btnkayitol.clicked.connect(self.kayit)
        self.ui.btngirisyap.clicked.connect(self.giris)

    def kayit(self):
        self.kayit_olmak=kayitol()
        self.hide()
        self.kayit_olmak.exec()
        self.close()
    
    def giris(self):
        self.giris_yap=giris()
        self.hide()
        self.giris_yap.exec()
        self.close()

if __name__== "__main__":
    app = QtWidgets.QApplication(sys.argv)
    dialog = hosgeldiniz()
    dialog.show()
    sys.exit(app.exec_())