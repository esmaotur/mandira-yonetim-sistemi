from suttakipui import *
import sys
from PyQt5 import QtWidgets
from datetime import datetime
from PyQt5.QtCore import QDate
from PyQt5.QtWidgets import *
from menu import *
import sqlite3

class suttakip(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        self.ui = Ui_suttakip()
        self.ui.setupUi(self)
        self.kullanici_id = None
        self.currow = 0
        self.conn = sqlite3.Connection("veriler.db")
        self.curs = self.conn.cursor()
        
        self.ui.btnkaydet.clicked.connect(self.KAYIT)
        self.ui.btnduzenle.clicked.connect(self.DUZENLE)
        self.ui.btnkayitsil_2.clicked.connect(self.SIL)
        self.ui.comboBox.currentIndexChanged.connect(self.ARA)
        self.ui.btnanamenu.clicked.connect(self.ANAMENU)
        self.ui.btncikis.clicked.connect(self.CIKIS)     
        self.ui.tableWidget.itemSelectionChanged.connect(self.itemSelectionChanged)
        
        today = QDate.currentDate()
        self.ui.dateEdit.setDate(today)
        
    def set_kullanici_id(self, kullanici_id):
        self.kullanici_id = kullanici_id
        self.sqlgenel = "SELECT SeriNo, GunlukSutMiktari, Tarih FROM SütUretimi WHERE kullanici_id = ?"
        self.TableWidgettaGoster(self.sqlgenel, [self.kullanici_id])
        self.BOLUMLERI_DOLDUR()
        self.BOLUMLERI_DOLDUR2()
        self.Toplamsutmiktari()
        
    def BOLUMLERI_DOLDUR(self):
        select_sql = "SELECT SeriNo FROM HayvanBilgileri WHERE Kategori=? AND kullanici_id=?"
        self.curs.execute(select_sql, ["Süt", self.kullanici_id])
        seri_numaralari = self.curs.fetchall()
        self.ui.cmbserino.clear()
        for seri_no in seri_numaralari:
            self.ui.cmbserino.addItem(str(seri_no[0]))

    def BOLUMLERI_DOLDUR2(self):
        self.ui.comboBox.clear()  
        self.ui.comboBox.addItem("Hepsini Göster")
        select_sql = "SELECT DISTINCT SeriNo FROM SütUretimi WHERE kullanici_id = ?"
        self.curs.execute(select_sql, [self.kullanici_id])
        seri_numaralari = self.curs.fetchall()
        for seri_no in seri_numaralari:
            self.ui.comboBox.addItem(str(seri_no[0]))
            
    def TableWidgettaGoster(self, sql, parameter=None):
        if parameter is None:
            result = list(self.curs.execute(sql))
        else:
            result = list(self.curs.execute(sql, parameter))
        rowcount = len(result)
        self.ui.tableWidget.setRowCount(rowcount)
        for rowindex, rowdata in enumerate(result):
            for colindex, coldata in enumerate(rowdata):
                self.ui.tableWidget.setItem(rowindex, colindex, QTableWidgetItem(str(coldata)))
                self.ui.tableWidget.setCurrentCell(self.currow, 0)
    
    def TabletoForm(self):
        selectedrows = self.ui.tableWidget.selectedItems()
        if selectedrows:
            if len(selectedrows) >= 3:
                self.ui.cmbserino.setCurrentText(selectedrows[0].text())
                self.ui.lekg.setText(selectedrows[1].text())
                self.ui.dateEdit.setDate(QDate.fromString(selectedrows[2].text(), "dd.MM.yyyy"))
            
    def itemSelectionChanged(self):
        indeks = self.ui.tableWidget.currentIndex()  
        self.currow = indeks.row()
        self.TabletoForm()
        
    def KAYIT(self):
        _seriNo = self.ui.cmbserino.currentText()
        _kg = self.ui.lekg.text()
        _date = self.ui.dateEdit.date().toString("dd.MM.yyyy")
        if not _seriNo or not _date or not _kg:
            QMessageBox().warning(self, "Uyarı", "Lütfen tüm alanları doldurunuz.")
            return
    
        sql = "INSERT INTO SütUretimi (SeriNo, GunlukSutMiktari, Tarih, kullanici_id) VALUES (?, ?, ?, ?)"
        parameter = [_seriNo, _kg, _date, self.kullanici_id]
        self.curs.execute(sql, parameter)
        self.conn.commit()
        QMessageBox().information(self, "Bilgilendirme", "Kaydınız Eklendi")
    
        self.ui.cmbserino.setCurrentIndex(-1) 
        self.ui.lekg.setText("")
        self.ui.dateEdit.setDate(QDate.currentDate())
        
        self.BOLUMLERI_DOLDUR2()
        self.ARA()
        
    def DUZENLE(self):
        duzeltsql = "UPDATE SütUretimi SET SeriNo=?, GunlukSutMiktari=?, Tarih=? WHERE SeriNo=? AND kullanici_id=?"
        selectedrow = self.ui.tableWidget.selectedItems()
        if not selectedrow:
            QMessageBox().warning(self, "Uyarı", "Lütfen düzeltmek istediğiniz kaydı seçiniz.")
            return
        _SeriNo = selectedrow[0].text()
        _kg = self.ui.lekg.text()
        _date = self.ui.dateEdit.date().toString("dd.MM.yyyy")
        if not _SeriNo or not _date or not _kg:
            QMessageBox().warning(self, "Uyarı", "Lütfen tüm alanları doldurunuz.")
            return
        parameter = [_SeriNo, _kg, _date, _SeriNo, self.kullanici_id]
        
        self.curs.execute(duzeltsql, parameter)
        self.conn.commit()
        self.TableWidgettaGoster(self.sqlgenel, [self.kullanici_id])
        QMessageBox().information(self, "Bilgilendirme", "Kaydınız Düzeltildi")
        self.Toplamsutmiktari()
        
    def SIL(self):
        response = QMessageBox().question(self, "Silme Onay", "Seçili kaydı silmek istediğinize emin misiniz?", QMessageBox.Yes | QMessageBox.No)
        if response == QMessageBox.Yes:
            selectedrow = self.ui.tableWidget.selectedItems()
            if not selectedrow:
                QMessageBox().warning(self, "Uyarı", "Lütfen silmek istediğiniz kaydı seçiniz.")
                return
            silinecek = selectedrow[0].text()
            sql = "DELETE FROM SütUretimi WHERE SeriNo=? AND kullanici_id=?"
            parameter = [silinecek, self.kullanici_id]
            self.curs.execute(sql, parameter)
            self.conn.commit()
            QMessageBox().information(self, "Bilgilendirme", "Kaydınız Silindi")
            self.TableWidgettaGoster(self.sqlgenel, [self.kullanici_id])
            self.BOLUMLERI_DOLDUR2()
            self.ARA()
        
    def ARA(self):
        secilen_kategori = self.ui.comboBox.currentText()
        if secilen_kategori == "Hepsini Göster":
            sql = "SELECT SeriNo, GunlukSutMiktari, Tarih FROM SütUretimi WHERE kullanici_id=?"
            parameter = [self.kullanici_id]
        else:
            sql = "SELECT SeriNo, GunlukSutMiktari, Tarih FROM SütUretimi WHERE SeriNo = ? AND kullanici_id=?"
            parameter = [secilen_kategori, self.kullanici_id]
        self.TableWidgettaGoster(sql, parameter)
        self.Toplamsutmiktari()
        
    def Toplamsutmiktari(self):
        secilen_kategori = self.ui.comboBox.currentText()
        if secilen_kategori == "Hepsini Göster":
            sql = "SELECT GunlukSutMiktari FROM SütUretimi WHERE kullanici_id=?"
            parameter = [self.kullanici_id]
        else:
            sql = "SELECT GunlukSutMiktari FROM SütUretimi WHERE SeriNo = ? AND kullanici_id=?"
            parameter = [secilen_kategori, self.kullanici_id]
    
        self.curs.execute(sql, parameter)
        sut_miktarlari = self.curs.fetchall()
    
        toplam_sut_miktari = sum(float(sut_miktar[0]) for sut_miktar in sut_miktarlari)
    
        self.ui.labeltoplamsut.setText(str(toplam_sut_miktari))
        
    def ANAMENU(self):
        from menu import MENU
        self.anamenu = MENU(self.kullanici_id)  
        self.hide()
        self.anamenu.exec_()
       
        
    def CIKIS(self):
        self.close()

