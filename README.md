# Mandıra Yönetim Sistemi (Dairy Management System)

Bu proje, bir mandıranın (süt sığırcılığı veya küçükbaş hayvan çiftliği) günlük operasyonlarını kolaylaştırmak amacıyla geliştirilmiş, kullanıcı dostu bir masaüstü otomasyon sistemidir. 1. sınıf öğrencisi projesi olarak Python ve PyQt5 kullanılarak tasarlanmıştır.

## Proje Ne Yapar? Nasıl Çalışır?

Bir çiftlikte hayvanların genel sağlık ve kayıt bilgileri, üretilen süt miktarları ve hayvan kesim süreçleri gibi kritik verilerin manuel olarak takip edilmesi zordur. **Mandıra Yönetim Sistemi**, bu zorluğu aşmak için şu süreçleri dijitalleştirir:

1. **Kullanıcı Yönetimi ve Güvenlik:**
   - Uygulama, her kullanıcının kendine ait bir çalışma alanına sahip olması prensibiyle çalışır. 
   - **Kayıt Ol / Giriş Yap:** Sisteme şifreyle güvenli giriş yapılır. Her veritabanı kaydı (hayvan, süt, kesim), giriş yapan kullanıcının kimliğine (kullanıcı ID) bağlanarak tutulur. Böylece farklı çiftliklerin verileri birbirine karışmaz.

2. **Hayvan Bilgi Sistemi (Kayıt ve Takip):**
   - Çiftlikteki her hayvan, eşsiz bir "Küpe (Seri) Numarası" ile sisteme kaydedilir.
   - **Kaydedilen Detaylar:** Hayvanın türü (Büyükbaş/Küçükbaş), cinsiyeti, doğum tarihi (yaşı), sağım durumu ve hastalık/sağlık geçmişi.
   - **İşlevsellik:** Kullanıcılar yeni doğan veya satın alınan bir hayvanı sisteme anında ekleyebilir, bilgilerini güncelleyebilir veya satılan/ölen hayvanı sistemden silebilir. Ayrıca seri numarasına göre hızlı arama yapılarak hayvanın tüm geçmişine ulaşılabilir.

3. **Süt Takip Sistemi (Üretim Kontrolü):**
   - Mandıranın en önemli gelir kaynağı olan sütün günlük takibini yapar.
   - **Nasıl Çalışır?** Sağım durumundaki ("Süt" kategorisindeki) hayvanların listesi ekrana otomatik düşer. Seçilen hayvanın o günkü süt verimi (kg/litre cinsinden) sisteme girilir.
   - **Raporlama:** Belirli bir hayvanın tarih bazlı süt verim karnesi çıkarılabilir. Sistemin otomatik hesaplama özelliği sayesinde, ekrandaki hayvanların "Toplam Süt Miktarı" tek bir tuşla hesaplanıp ekrana yansıtılır. Bu sayede verimsiz hayvanlar kolayca tespit edilebilir.

4. **Hayvan Kesim ve Satış Takibi:**
   - Kesime veya satışa ayrılan hayvanların takibinin yapıldığı modüldür.
   - Hayvanın hangi tarihte, kaç kilo canlı veya karkas ağırlıkla kesime gittiği kayıt altına alınır. Bu sayede mandıranın et üretimi performansı geriye dönük olarak incelenebilir.

## Teknik Altyapı ve Veritabanı Mimarisi

- **Arayüz (GUI):** Kullanıcı dostu arayüz `PyQt5` kütüphanesi kullanılarak oluşturulmuştur. Ekran tasarımları `Qt Designer` ile yapılıp, `.ui` uzantılı dosyalar olarak kaydedilmiş, ardından Python kodlarına entegre edilmiştir.
- **Veritabanı:** Proje `SQLite3` kullanmaktadır. Veriler yerel bilgisayarda `veriler.db` adlı dosyada tutulur, dolayısıyla internet bağlantısı gerektirmez.
- **Dinamik Veri Akışı:** Uygulama içindeki Tablolar (`QTableWidget`), veritabanından SQL sorgularıyla (örneğin `SELECT * FROM SütUretimi`) okunan verilerle anlık olarak güncellenir. Tıklanan tablodaki satırın bilgileri anında düzenleme ekranlarına (Formlara) düşer.

## Kurulum ve Çalıştırma

Projeyi yerel bilgisayarınızda çalıştırmak için aşağıdaki adımları izleyin:

1. Depoyu klonlayın:
   ```bash
   git clone <repo-url>
   ```
2. Gerekli kütüphaneleri yükleyin:
   ```bash
   pip install -r requirements.txt
   ```
3. Terminal veya komut satırından `src` klasörüne gidin:
   ```bash
   cd src
   ```
4. Uygulamayı başlatın:
   ```bash
   python hosgeldiniz.py
   ```

## Ekran Görüntüleri

*(Projenize ait giriş, menü ve süt takip ekran görüntüsü gibi görselleri buraya ekleyebilirsiniz)*

---
*Geliştirici: Esma Otur*
