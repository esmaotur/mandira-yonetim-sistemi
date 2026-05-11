import sys
from PyQt5 import QtWidgets
from PyQt5.QtWidgets import *
import sqlite3
from girisui import *
from menu import *

class giris(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        self.ui = Ui_girisyap()
        self.ui.setupUi(self)
        self.ui.btngiris.clicked.connect(self.giris_kontrol)
        
        self.ui.lefindsifre.setEchoMode(QtWidgets.QLineEdit.Password)
        
    def giris_kontrol(self):
        kullaniciadi = self.ui.lefindkullancad.text()
        sifre = self.ui.lefindsifre.text()
        conn = sqlite3.connect("veriler.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM KullaniciKayit WHERE kullaniciadi=? AND sifre=?", (kullaniciadi, sifre))
        kullanici = cursor.fetchone()
        conn.close()
            
        if kullanici:
            QMessageBox.information(self, "Bilgi", "Giriş başarılı.")
            # self.menuac()
            self.menuac(kullanici[0])
            self.close()
        else:
            QMessageBox.warning(self, "Uyarı", "Kullanıcı adı veya şifre yanlış.")
        
    def menuac(self,kullanici_id):
        self.menu_ac = MENU(kullanici_id)
        self.hide()
        self.menu_ac.exec_()
        

        



