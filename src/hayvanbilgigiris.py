from hayvanbilgigirisui import *
import sys
from PyQt5 import QtWidgets
from PyQt5.QtWidgets import *
from menu import *
import sqlite3

class bilgigiris(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        self.ui = Ui_hayvanbilgileri()
        self.ui.setupUi(self)
        self.kullanici_id = None
        self.currow = 0
        self.conn=sqlite3.Connection("veriler.db") 
        self.curs=self.conn.cursor()
        
        
        self.ui.btnkayitet.clicked.connect(self.KAYIT)
        self.ui.btnduzenle.clicked.connect(self.DUZELT)
        self.ui.btnkayitsil_2.clicked.connect(self.SIL)
        self.ui.cmbkategori.currentIndexChanged.connect(self.ARA)
        self.ui.btnanamenu.clicked.connect(self.ANAMENU)
        self.ui.btncikis.clicked.connect(self.CIKIS)
        self.ui.tableWidget.itemSelectionChanged.connect(self.itemSelectionChanged) 
        
        self.BOLUMLERI_DOLDUR()
        self.BOLUMLERI_DOLDUR2()
        
    def set_kullanici_id(self, kullanici_id):
        self.kullanici_id = kullanici_id
        self.sqlgenel = "SELECT SeriNo, Yas, Kg, Kategori FROM HayvanBilgileri WHERE kullanici_id = ?"
        self.TableWidgettaGoster(self.sqlgenel, [self.kullanici_id])
        
    def BOLUMLERI_DOLDUR(self):
        self.ui.cmbkategori.addItem("Hepsini Göster")
        self.ui.cmbkategori.addItem("Süt")
        self.ui.cmbkategori.addItem("Kesim")
        
    
    def BOLUMLERI_DOLDUR2(self):
        self.ui.comboBoxkategori.addItem("Süt")
        self.ui.comboBoxkategori.addItem("Kesim")
        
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
            if len(selectedrows) >= 2:  # Seçilen öğelerin sayısını kontrol ediyoruz
                self.ui.leserino.setText(selectedrows[0].text())
                self.ui.leyas.setText(selectedrows[1].text())
                self.ui.lekg.setText(selectedrows[2].text())
                self.ui.comboBoxkategori.setCurrentText(selectedrows[3].text())
    
    def itemSelectionChanged(self):
        indeks=self.ui.tableWidget.currentIndex() 
        self.currow=indeks.row()
        self.TabletoForm()
    
    def KAYIT(self):
        
        _seriNo = self.ui.leserino.text()
        _yas = self.ui.leyas.text()
        _kg = self.ui.lekg.text()
        _kategori = self.ui.comboBoxkategori.currentText()
        if not _seriNo or not _yas or not _kg or not _kategori:
                QMessageBox().warning(self, "Uyarı", "Lütfen tüm alanları doldurunuz.")
                return
        self.curs.execute("SELECT COUNT(*) FROM HayvanBilgileri WHERE SeriNo = ? AND kullanici_id = ?", (_seriNo, self.kullanici_id))
        if self.curs.fetchone()[0] > 0:
            QMessageBox().warning(self, "Uyarı", "Aynı seri numarasına sahip bir kayıt zaten mevcut.")
            return
        sql = "INSERT INTO HayvanBilgileri (SeriNo, Yas, Kg, Kategori, kullanici_id) VALUES (?, ?, ?, ?, ?)"
        parameter = [_seriNo, _yas, _kg, _kategori, self.kullanici_id]
        self.curs.execute(sql,parameter)
    
        self.conn.commit()
        self.TableWidgettaGoster(self.sqlgenel, [self.kullanici_id])
        QMessageBox().information(self, "Bilgilendirme", "Kaydınız Eklendi")
        
        self.ui.leserino.setText("") 
        self.ui.leyas.setText("") 
        self.ui.lekg.setText("") 
        
    
    def DUZELT(self):
        duzeltsql = "UPDATE HayvanBilgileri SET SeriNo=?, Yas=?, Kg=?, Kategori=? WHERE SeriNo=? AND kullanici_id=?"
        selectedrow=self.ui.tableWidget.selectedItems()
        if not selectedrow:
                QMessageBox().warning(self, "Uyarı", "Lütfen düzeltmek istediğiniz kaydı seçiniz.")
                return
        _SeriNo = selectedrow[0].text()
        _yas = self.ui.leyas.text()
        _kg = self.ui.lekg.text()
        _kategori = self.ui.comboBoxkategori.currentText()
        if not _SeriNo or not _yas or not _kg or not _kategori:
                QMessageBox().warning(self, "Uyarı", "Lütfen tüm alanları doldurunuz.")
                return
        parameter = [_SeriNo, _yas, _kg, _kategori,_SeriNo, self.kullanici_id]
        
        self.curs.execute(duzeltsql,parameter)
        self.conn.commit()
        self.TableWidgettaGoster(self.sqlgenel, [self.kullanici_id])
        QMessageBox().information(self,"Bilgilendirme","Kaydınız Düzeltildi")
        
        
    def SIL(self):
        response=QMessageBox().question(self,"Silme Onay","Seçili kaydı silmek istediğinize emin misin?",QMessageBox().Yes| QMessageBox().No)
        if response==QMessageBox().Yes:
            selectedrow=self.ui.tableWidget.selectedItems()
            if not selectedrow:
                    QMessageBox().warning(self, "Uyarı", "Lütfen silmek istediğiniz kaydı seçiniz.")
                    return
            silinecek=selectedrow[0].text()
            sql = "DELETE FROM HayvanBilgileri WHERE SeriNo=? AND kullanici_id=?"
            parameter = [silinecek, self.kullanici_id]
            self.curs.execute(sql,parameter)
            self.conn.commit()
            QMessageBox().information(self,"Bilgilendirme","Kaydınız Silindi")
            self.TableWidgettaGoster(self.sqlgenel, [self.kullanici_id])
    
    def ARA(self):
        secilen_kategori = self.ui.cmbkategori.currentText()
        if secilen_kategori == "Hepsini Göster":
            sql = "SELECT SeriNo, Yas, Kg, Kategori FROM HayvanBilgileri WHERE kullanici_id = ?"
            self.TableWidgettaGoster(sql, [self.kullanici_id])
        else:
            sql = "SELECT SeriNo, Yas, Kg, Kategori FROM HayvanBilgileri WHERE Kategori = ? AND kullanici_id = ?"
            parameter = [secilen_kategori, self.kullanici_id]
            self.TableWidgettaGoster(sql, parameter)
            
            
    def ANAMENU(self):
        from menu import MENU
        self.anamenu = MENU(self.kullanici_id)  
        self.hide()
        self.anamenu.exec_()
       
        
    def CIKIS(self):
        self.close()
        


