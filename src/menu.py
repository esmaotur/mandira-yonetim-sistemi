from menuui import *
import sys
from PyQt5 import QtWidgets
from PyQt5.QtWidgets import *
from hayvanbilgigiris import *
from hayvankesim import *
from suttakip import *
import sqlite3

class MENU(QtWidgets.QDialog):
    def __init__(self,kullanici_id):
        super().__init__()
        self.ui = Ui_menu()
        self.ui.setupUi(self)
        self.kullanici_id = kullanici_id
        self.ui.btnhayvanbilgi.clicked.connect(self.hayvan_bilgi)
        self.ui.btnsuttakip.clicked.connect(self.sut_takip)
        self.ui.btnhayvankesim.clicked.connect(self.hayvan_kesim)
        self.ui.btncikis.clicked.connect(self.cikis_yap)
    
    def hayvan_bilgi(self):
        self.hayvanbilgi = bilgigiris()
        self.hide()
        self.hayvanbilgi.set_kullanici_id(self.kullanici_id)
        self.hayvanbilgi.exec_()
        
        
    def sut_takip(self):
        self.takip = suttakip()
        self.hide()
        self.takip.set_kullanici_id(self.kullanici_id)
        self.takip.exec_()
        
    
    def hayvan_kesim(self):
        self.kesim = hayvankesim()
        self.hide()
        self.kesim.set_kullanici_id(self.kullanici_id)
        self.kesim.exec_()
        
        
    def cikis_yap(self):  
        self.close() 


