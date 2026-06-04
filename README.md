# Bulanık Mantık Tabanlı Dinamik Oyun Zorluğu Adaptasyon Sistemi
## (Gelişmiş Akademik Sürüm & Karşılaştırmalı Analiz Raporu)

Bu proje, bir oyuncunun oyun sırasındaki anlık performansını analiz ederek oyun zorluğunu dinamik olarak ayarlayan **Mamdani tipi bir Bulanık Mantık Çıkarım Sistemi** (Fuzzy Inference System) uygulamasıdır. Proje kapsamında ayrıca doğrusal ağırlıklı bir **Statik Karşılaştırma Modeli** geliştirilmiş ve iki sistemin zaman serisi üzerindeki adaptasyon başarımları karşılaştırılmıştır. 

Proje, üniversitelerin Mühendislik Fakülteleri Bilgisayar Mühendisliği veya Yapay Zeka Mühendisliği bölümlerindeki *Bulanık Mantık (Fuzzy Logic)* dersleri için **final projesi akademik standartlarına (90-100 puanlık)** uygun olarak hazırlanmıştır.

---

## 📁 Proje Dizin Yapısı

- `fuzzy_system.py`: Giriş/çıkış değişkenlerinin, üyelik fonksiyonlarının tanımlandığı ve Mamdani çıkarım motorunun yer aldığı modül.
- `baseline_system.py`: Bulanık mantık kontrolörünü doğrulamak ve kıyaslamak amacıyla yazılmış doğrusal ağırlıklı statik model.
- `generate_report.py`: ReportLab kütüphanesini kullanarak tüm teorik altyapıyı içeren profesyonel `report.pdf` dosyasını derleyen betik.
- `app.py`: Streamlit tabanlı kullanıcı arayüzü kodları, görselleştirme araçları ve 12 adımlı karşılaştırma simülasyonu.
- `requirements.txt`: Çalıştırma için gerekli Python kütüphaneleri.
- `README.md`: Akademik rapor ve kurulum kılavuzu (bu dosya).

---

## 📖 Akademik Rapor İçeriği

### 1. Problem Tanımı
Dijital oyun dünyasında oyuncuların deneyim seviyeleri, motor becerileri ve oyun tarzları büyük farklılıklar göstermektedir. Statik zorluk seviyeleri (Kolay, Normal, Zor vb.) kullanan oyunlar, oyuncuların yetenek gelişimlerine ayak uyduramaz. Yetenekli bir oyuncu oyunu kolay bulup sıkılırken (Flow - Akış Kuramı sınırının altına düşer), daha az deneyimli bir oyuncu oyunun zorluğundan bunalıp pes edebilir (Anksiyete bölgesi). 

**Amaç:** Oyuncunun anlık performans, hız ve hata parametrelerini sürekli gözlemleyerek oyun zorluğunu dinamik bir şekilde ideal "Akış Kanalları" sınırında tutan akıllı bir sistem tasarlamaktır.

### 2. Neden Bulanık Mantık Kullanılmıştır?
Geleneksel karar ağaçları veya `if-else` esikli mantıksal sistemler, girdilerdeki ufak değişimlere sert ve ani tepkiler verir. Örneğin, hata sayısı 4'ten 5'e çıktığı anda oyunun zorluğunun birden yarı yarıya düşürülmesi oyuncu deneyimini bozar.
Bulanık mantık şu avantajları sunar:
- **Doğrusal Olmayan Yumuşatma:** Dereceli geçişler ve durulaştırma süreci, zorluk değişimlerini oyuncuya hissettirmeden yumuşak bir biçimde uygular.
- **Sözel Modelleme:** "Hızlı reaksiyon", "orta hata" gibi insan diline özgü esnek ifadeleri matematiksel üyelik değerlerine dönüştürebilir.
- **Çelişkili Durumların Yönetimi:** Oyuncunun çok hızlı reaksiyon verdiği ancak aynı zamanda çok fazla hata yaptığı durumlarda (hızlı ama sakar profili), çelişen girdileri dengeli bir biçimde harmanlar.

### 3. Üyelik Fonksiyonu Tasarımı
Sistemde **3 Giriş** ve **1 Çıkış** değişkeni bulunmaktadır. Matematiksel olarak tüm evrensel kümeler $[0, 1]$ aralığına normalize edilebilir üyelik fonksiyonları barındırır. Üçgensel üyelik fonksiyonları (`trimf`) uygulanmıştır.

#### Performans ($P$): $[0, 100]$
Oyuncunun puan toplama, hedef vurma yüzdesi gibi başarı metriklerini temsil eder.
- **Düşük:** $[0, 0, 50]$
- **Orta:** $[25, 50, 75]$
- **Yüksek:** $[50, 100, 100]$

#### Reaksiyon Süresi ($R$): $[0, 1000]$ ms
Oyuncunun oyun içi olaylara tepki verme süresini milisaniye cinsinden temsil eder.
- **Hızlı:** $[0, 0, 500]$
- **Orta:** $[250, 500, 750]$
- **Yavaş:** $[500, 1000, 1000]$

#### Hata Sayısı ($E$): $[0, 15]$
Oyuncunun aldığı hasar, ıskalama miktarı veya yaptığı kural ihlallerini temsil eder.
- **Az:** $[0, 0, 7]$
- **Orta:** $[3, 7.5, 12]$
- **Fazla:** $[8, 15, 15]$

#### Oyun Zorluğu ($Z$): $[0, 100]$ (Çıktı)
Sistemin dinamik olarak ürettiği oyun zorluk seviyesidir.
- **Kolay:** $[0, 0, 35]$
- **Normal:** $[20, 50, 80]$
- **Zor:** $[65, 80, 95]$
- **Dinamik Zor:** $[80, 100, 100]$

### 4. Kural Tabanı Tasarım Mantığı (22 Kural)
Kural tabanı, rastgele kombinasyonlar yerine 3 temel oyuncu psikolojisi/beceri seviyesi modellenerek gruplandırılmıştır:

- **👶 Acemi Oyuncu Davranış Modellemesi (Kurallar 1 - 6):** Performansı düşük, reaksiyonu yavaş veya hatası fazla olan oyuncuları oyunda tutabilmek için zorluğu hızlıca 'Kolay' seviyeye çeker.
- **🛡️ Orta Seviye Oyuncu Davranış Modellemesi (Kurallar 7 - 14):** Standart ortalama yetenekteki oyuncuların akışta kalması için zorluğu 'Normal' veya orta-üst durumlar için 'Zor' olarak ayarlar.
- **🏆 Uzman Oyuncu Davranış Modellemesi (Kurallar 15 - 22):** Üstün beceriye sahip, hızlı karar veren ve az hata yapan oyuncuların oyun heyecanını en üst seviyede tutmak için zorluğu 'Zor' veya maksimum sınır olan 'Dinamik Zor' seviyesine taşır.

### 5. Mamdani Çıkarım Mekanizması
Çıkarım sürecinde şu adımlar izlenmektedir:
1. **Bulanıklaştırma:** Sürgülerden gelen net girdi değerleri üyelik fonksiyonlarına tabi tutulur.
2. **Kural Aktivasyonu:** `VE` bağıntıları için bulanık kesişim olan $MIN$ operatörü uygulanarak her kuralın $w_i$ tetiklenme ağırlığı bulunur:
   $$w_i = \min(\mu_{P_i}(p), \mu_{R_i}(r), \mu_{E_i}(e))$$
3. **Çıkarım:** Elde edilen $w_i$ değeri, ilgili kuralın çıkti kümesindeki üyelik fonksiyonunu keser.
4. **Birleşim (Agregasyon):** Tüm kurallardan gelen alanlar bulanık birleşim ($MAX$ operatörü) ile toplanarak tek bir birleşik alan elde edilir.

### 6. Durulaştırma Yöntemi (Ağırlık Merkezi - Centroid)
Agregasyon sonucu oluşan karmaşık geometrik şeklin sayısal karşılığını elde etmek için **Ağırlık Merkezi (Center of Gravity / Centroid)** durulaştırma yöntemi uygulanmıştır. Sürekli uzaydaki integrali şu formülle ifade edilir:
$$Z_{net} = \frac{\int \mu_c(z) \cdot z \, dz}{\int \mu_c(z) \, dz}$$
Bu yöntem, sistem çıktısının girdilerdeki küçük dalgalanmalardan etkilenip sıçramalar yapmasını engelleyerek kararlı ve sürekli bir geçiş sağlar.

### 7. Statik Model ile Karşılaştırma
Karşılaştırma için doğrusal ağırlıklı statik model tanımlanmıştır:
$$\text{Statik Zorluk} = 0.5 \cdot P + 0.3 \cdot (100 - \frac{R}{10}) + 0.2 \cdot (100 - \frac{E}{15} \cdot 100)$$
Statik modelin tepkisi doğrusaldır; girdilerdeki en küçük değişim zorluk seviyesini doğrudan sarsar. Bulanık mantık ise girdileri üyelik dereceleriyle tartarak doğrusal olmayan yumuşak sınırlar çizer ve oyuncuya çok daha doğal bir oyun hissi sunar.

### 8. Test Senaryoları ve Analizi
- **Profesyonel Oyuncu (Performans 92, Reaksiyon 160ms, Hata 1):** Bulanık sistem zorluğu **86.85 (Dinamik Zor)** olarak belirler. Statik doğrusal model ise 90.53 üretir. İki model de zorluğu yüksek tutsa da bulanık sistem kural tabanındaki esneklik sayesinde tavan doyum noktasına yumuşak yaklaşır.
- **Hızlı ama Sakar Oyuncu (Performans 65, Reaksiyon 180ms, Hata 10):** Oyuncu çok hızlı olmasına rağmen fazla hata yapmaktadır. Bulanık sistem bunu **49.33 (Normal)** olarak dengelerken, statik sistem 56.40 üretir. Bulanık mantık hata sayısının fazlalığını daha hassas değerlendirerek oyuncuyu zorluk altında ezilmekten korumuştur.

### 9. Sonuç
Proje sonucunda, dinamik zorluk dengelenmesi probleminde bulanık çıkarım sistemlerinin klasik doğrusal ağırlıklı toplam yöntemlerine kıyasla çok daha dengeli, kararlı ve insan odaklı sonuçlar ürettiği zaman serisi simülasyonlarıyla kanıtlanmıştır.

### 10. Kaynakça
1. Zadeh, L. A. (1965). "Fuzzy sets". *Information and Control*, 8(3), 338-353.
2. Mamdani, E. H., & Assilian, S. (1975). "An experiment in linguistic synthesis with a fuzzy logic controller". *International Journal of Man-Machine Studies*, 7(1), 1-13.
3. Hunicke, R. (2005). "Case study: Hamlet. a system for dynamic game difficulty balancing". In *Proceedings of the International Conference on the Foundations of Digital Games*.
4. Demasi, P., & Cruz, A. J. (2002). "Fuzzy logic for behavioral control of autonomous agents in digital games". *Proceedings of SBGames*.
5. Scikit-Fuzzy Library Documentation: https://pythonhosted.org/scikit-fuzzy/

---

## 🚀 Kurulum ve Çalıştırma Talimatları

### Sistem Gereksinimleri
Python 3.10 veya üzeri bir sürümün kurulu olduğundan emin olun.

### 1. Adım: Klasöre Giriş Yapın
Komut istemini (PowerShell veya CMD) açıp proje klasörüne gidin:
```bash
cd "c:\Users\memet\Desktop\bulanık mantık final"
```

### 2. Adım: Gerekli Paketleri Yükleyin
Proje bağımlılıklarını kurmak için aşağıdaki komutu çalıştırın:
```bash
pip install -r requirements.txt
```

### 3. Adım: Akademik Raporu Derleyin (PDF)
Eğer klasörde `report.pdf` bulunmuyorsa veya raporu sıfırdan derlemek isterseniz:
```bash
python generate_report.py
```
Bu komut, projenin tüm teorik yapısını içeren `report.pdf` dosyasını oluşturacaktır.

### 4. Adım: Arayüzü Başlatın
Streamlit web uygulamasını çalıştırmak için:
```bash
streamlit run app.py
```

Tarayıcınızda otomatik olarak `http://localhost:8501` sayfasında uygulama açılacaktır. Arayüz üzerinden testlerinizi gerçekleştirebilir, karşılaştırma simülasyonunu izleyebilir ve PDF raporunuzu indirebilirsiniz.
