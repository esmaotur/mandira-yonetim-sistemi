import sys
from PyQt5 import QtWidgets
from PyQt5.QtWidgets import *
import sqlite3
from kayitolui import *
from giris import *

class kayitol(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        self.ui = Ui_kayitol()
        self.ui.setupUi(self)
        self.ui.btnkayitol1.clicked.connect(self.kayit_ol)
    
    def kayit_ol(self):
        isim = self.ui.leisim.text()
        soyisim = self.ui.lesoyisim.text()
        kullaniciadi = self.ui.lefindkullaniciadi.text()
        sifre = self.ui.lefindsifre.text()
        if isim == "" or soyisim == "" or kullaniciadi == "" or sifre == "":
            QMessageBox.warning(self, "Uyarı", "Lütfen tüm alanları doldurun.")
            return
        conn = sqlite3.connect("veriler.db")
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM KullaniciKayit WHERE kullaniciadi=?", (kullaniciadi,))
        kullanici = cursor.fetchone()

        if kullanici:
            QMessageBox.warning(self, "Uyarı", "Bu kullanıcı adı zaten alınmış. Lütfen başka bir kullanıcı adı seçin.")
            return
        cursor.execute("INSERT INTO KullaniciKayit (isim, soyisim, kullaniciadi, sifre) VALUES (?, ?, ?, ?)", (isim, soyisim, kullaniciadi, sifre))
        conn.commit()
        conn.close()
        
        QMessageBox.information(self, "Bilgilendirme", "Kaydınız oluşturuldu.")
        self.close()
        self.giris_yap()
        
    def giris_yap(self):
        self.giris_yapmak = giris()
        self.hide()
        self.giris_yapmak.exec_()
        self.close()



