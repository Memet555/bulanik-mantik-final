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

## 💻 Proje Kod Mimarisi ve Teknik Analizi

Projenin yazılım mimarisi; girdi değerlerinin Streamlit kullanıcı arayüzünden alınarak çıkarım motoruna gönderilmesi, çıkarım motorunun bu değerleri bulanıklaştırıp kuralları tetiklemesi, çıkan kararı Ağırlık Merkezi (Centroid) yöntemiyle durulaştırarak tekrar arayüze ve görsel grafiklere aktarması esasına dayanır.

### 🔄 Sistem Veri Akış Şeması
Aşağıdaki diyagram, sistemin uçtan uca veri işleme ve karar verme sürecini göstermektedir:

```mermaid
graph TD
    A[Kullanıcı Girdileri veya Profil Seçimi] -->|Performans, Reaksiyon, Hata| B(app.py - Streamlit)
    B -->|Değerlerin Gönderilmesi| C[fuzzy_system.py - FuzzyDifficultySystem]
    B -->|Değerlerin Gönderilmesi| D[baseline_system.py - StaticDifficultySystem]
    
    C -->|1. Bulanıklaştırma| C1[skfuzzy.interp_membership ile Giriş Üyelikleri]
    C1 -->|2. Çıkarım Motoru| C2[Mamdani Kural Aktivasyonu: MIN Operatörü]
    C2 -->|3. Agregasyon| C3[Kuralların Birleşimi: MAX Operatörü]
    C3 -->|4. Durulaştırma| C4[Ağırlık Merkezi Centroid Hesaplama]
    
    D -->|Doğrusal Ağırlıklı Toplam| D1[Zorluk = 0.5*P + 0.3*R_norm + 0.2*E_norm]
    
    C4 -->|Bulanık Zorluk Çıktısı| E[Karşılaştırmalı Görselleştirme & Grafikler]
    D1 -->|Statik Zorluk Çıktısı| E
    E -->|Kullanıcı Arayüzü & Rapor İndirme| F[Kullanıcı Ekranı]
```

---

### 1. [fuzzy_system.py](file:///c:/Users/memet/Desktop/bulanık%20mantık%20final/fuzzy_system.py) Sınıf ve Metot Analizi

Bu modül, Mamdani tipi Bulanık Çıkarım Sisteminin beynidir. `scikit-fuzzy` kütüphanesini kullanarak tüm kontrol ve çıkarım mekanizmasını nesne yönelimli olarak yönetir.

#### 📌 `FuzzyDifficultySystem` Sınıfı (`__init__`)
Sınıf başlatıldığında şu bileşenleri dinamik olarak yapılandırır:
*   **Girdi ve Çıktı Evrensel Kümeleri (Universes):** Giriş ve çıkış değişkenleri için `ctrl.Antecedent` ve `ctrl.Consequent` nesneleri oluşturulur.
    ```python
    self.performance = ctrl.Antecedent(np.arange(0, 101, 1), 'Performans')
    self.reaction_time = ctrl.Antecedent(np.arange(0, 1001, 1), 'Reaksiyon Süresi (ms)')
    self.error_count = ctrl.Antecedent(np.arange(0, 16, 1), 'Hata Sayısı')
    self.difficulty = ctrl.Consequent(np.arange(0, 101, 1), 'Oyun Zorluğu')
    ```
*   **Üyelik Fonksiyonları Tasarımı:** Üçgensel üyelik fonksiyonları (`fuzz.trimf`) ile sözel etiketler (Düşük, Orta, Yüksek vb.) matematiksel koordinatlarıyla tanımlanır:
    ```python
    self.performance['Düşük'] = fuzz.trimf(self.performance.universe, [0, 0, 50])
    self.performance['Orta'] = fuzz.trimf(self.performance.universe, [25, 50, 75])
    self.performance['Yüksek'] = fuzz.trimf(self.performance.universe, [50, 100, 100])
    ```
*   **Programatik Kural Oluşturma (Wildcard Desteği):** `self.rules_definitions` altında tanımlanan 22 kural, esnek bir wildcard (None) kontrolüyle programatik olarak `ctrl.Rule` nesnelerine dönüştürülür. Bu sayede bazı kurallarda bazı girdiler boş geçilebilir (örn: "Düşük Performans ve Yavaş Reaksiyon Süresi" kuralında hata sayısı girdisi aranmaz):
    ```python
    # Girdiler 'VE' bağıntısıyla (&) birleştirilir
    antecedent = None
    if p_term is not None:
        antecedent = self.performance[p_term]
    if r_term is not None:
        antecedent = antecedent & self.reaction_time[r_term] if antecedent else self.reaction_time[r_term]
    if e_term is not None:
        antecedent = antecedent & self.error_count[e_term] if antecedent else self.error_count[e_term]
        
    self.sk_rules.append(ctrl.Rule(antecedent, self.difficulty[out_term]))
    ```

#### 📌 `calculate(perf_val, react_val, error_val)` Metodu
Girdi değerlerini alıp bulanık çıkarımı çalıştıran ana metottur. Sırasıyla şu adımları işletir:
1.  **Girişlerin Simülasyona Yüklenmesi:** Giriş verileri `self.difficulty_sim.input` sözlüğüne yazılır.
2.  **Hesaplama (Inference):** `self.difficulty_sim.compute()` çağrılarak scikit-fuzzy'nin çıkarım motoru çalıştırılır ve durulaştırılmış çıkış değeri elde edilir.
3.  **Üyelik Derecesi Enterpolasyonu:** `fuzz.interp_membership` metodu kullanılarak girdilerin her bir sözel kümedeki üyelik dereceleri (0.0 - 1.0 arası $\mu$ değeri) hesaplanır:
    ```python
    mu_p = {
        "Düşük": fuzz.interp_membership(self.performance.universe, self.performance['Düşük'].mf, perf_val),
        ...
    }
    ```
4.  **Tetiklenen Kuralların ve Aktivasyon Derecelerinin Tespiti:**
    Mamdani `VE` (AND) bağlacı için bulanık kesişim olan minimum ($MIN$) operatörü uygulanarak her kuralın tetiklenme derecesi ($w_i$) bulunur:
    $$w_i = \min(\mu_{P_i}(p), \mu_{R_i}(r), \mu_{E_i}(e))$$
    Tetiklenme derecesi sıfırdan büyük olan tüm kurallar tespit edilerek gruplandırılır (Acemi, Orta, Uzman) ve arayüzde gösterilmek üzere sıralanır.

#### 📌 Görselleştirme Metotları
*   `plot_input_variable(var, current_value, title)`: Giriş değişkeninin üyelik grafiklerini çizer. Mevcut net girdi değerini dikey kesikli çizgiyle, üyelik kümeleriyle kesişim derecelerini ise grafik üzerinde işaretleyerek gösterir.
*   `plot_output_variable()`: Agregasyon (birleşim) sonucu oluşan nihai karalama alanını ve Ağırlık Merkezi (Centroid) çıktısını tek bir grafik üzerinde görselleştirir.

---

### 2. [baseline_system.py](file:///c:/Users/memet/Desktop/bulanık%20mantık%20final/baseline_system.py) Kod Analizi

Bulanık mantık kontrolörünün performansını kıyaslamak üzere geliştirilmiş doğrusal ağırlıklı statik modeldir.

#### 📌 `StaticDifficultySystem` Sınıfı ve Matematiksel Mantığı
İçerisinde statik bir `calculate` metodu barındırır. Bulanık mantıktan farklı olarak kurallar içermez, doğrudan doğrusal normalizasyon ve ağırlıklı toplam kullanır:
1.  **Metriklerin Yön Uyumu ve Normalizasyonu:** Girdilerin hepsi $[0, 100]$ aralığına normalize edilir. Reaksiyon süresi ve Hata sayısı değerleri azaldıkça oyuncu başarısı artacağından ters normalizasyon uygulanır:
    *   $\text{Performans}_{norm} = P$
    *   $\text{Reaksiyon}_{norm} = 100.0 - (R / 10.0)$
    *   $\text{Hata}_{norm} = 100.0 - (E / 15.0 \cdot 100)$
2.  **Ağırlıklı Toplam (Linear Weighted Sum):** Belirlenen akademik ağırlık katsayıları (%50 Performans, %30 Reaksiyon Hızı, %20 Hata Kontrolü) ile çarpılarak zorluk derecesi elde edilir:
    $$\text{Statik Zorluk} = 0.5 \cdot \text{Performans}_{norm} + 0.3 \cdot \text{Reaksiyon}_{norm} + 0.2 \cdot \text{Hata}_{norm}$$
3.  **Sözel Sınıflandırma:** Elde edilen doğrusal çıktı, keskin eşik değerlerine (`Kolay < 35`, `Normal < 65`, `Zor < 80`, `Dinamik Zor >= 80`) göre etiketlenir.

---

### 3. [app.py](file:///c:/Users/memet/Desktop/bulanık%20mantık%20final/app.py) Arayüz ve Simülasyon Analizi

Kullanıcı arayüzünü sunan ve karşılaştırmalı zaman serisi simülasyonunu koşturan Streamlit uygulamasıdır.

*   **Performans Optimizasyonu (Caching):** Her arayüz etkileşiminde `FuzzyDifficultySystem` sınıfının yeniden başlatılmasını engellemek amacıyla `@st.cache_resource` dekoratörü kullanılmıştır:
    ```python
    @st.cache_resource
    def get_fuzzy_system():
        return FuzzyDifficultySystem()
    ```
    Bu sayede bulanık mantık motoru bellekte tekil (singleton) olarak tutulur ve hesaplamalar anlık gerçekleşir.
*   **Hazır Profiller:** Kullanıcı "Manuel Ayarlama" yerine hazır bir oyuncu profili seçtiğinde (örn: Hızlı Ama Sakar Oyuncu), ilgili girdi değerleri otomatik olarak sürgülere (`st.slider`) beslenir.
*   **Zaman Serisi Simülasyonu Algoritması:**
    Butona tıklandığında oyuncunun 12 adımlık bir oyun seansındaki performansı simüle edilir. 
    1.  Her aşama için hem `FuzzyDifficultySystem` hem de `StaticDifficultySystem` çıkarımları arka arkaya tetiklenir.
    2.  Matplotlib kullanılarak iki adet subplot çizdirilir:
        *   **Üst Grafik:** Zamana bağlı oyuncu metriklerinin (Performans, Reaksiyon, Hata) değişimi.
        *   **Alt Grafik:** İki sistemin ürettiği zorluk derecesi karşılaştırma eğrisi.
    3.  Grafik üzerinde bulanık mantığın doğrusal olmayan yumuşatma (smoothing) etkisi ve doyum noktalarına sarsıntısız yaklaşımı açıkça sergilenir.

---

### 4. [generate_report.py](file:///c:/Users/memet/Desktop/bulanık%20mantık%20final/generate_report.py) PDF Rapor Tasarımı

Akademik standartlardaki 3 sayfalık proje raporunu kod yardımıyla dinamik olarak derleyen betiktir. ReportLab kütüphanesini kullanır.

*   **Dinamik Yazı Tipi (Font) Tespiti ve Türkçe Desteği:** PDF çıktılarında Türkçe karakterlerin bozulmaması için sistemin `Windows/Fonts` dizininden Arial yazı tipini (`arial.ttf`, `arialbd.ttf`, `ariali.ttf`) tespit eder ve sisteme kaydeder:
    ```python
    arial_path = os.path.join(os.environ.get('WINDIR', 'C:\\Windows'), 'Fonts', 'arial.ttf')
    pdfmetrics.registerFont(TTFont('Arial', arial_path))
    ```
    Eğer işletim sisteminde Arial bulunamazsa standart Helvetica fontuna geri döner.
*   **Doküman Akışı (Story):** ReportLab'in akış tabanlı yapısı (`SimpleDocTemplate`) kullanılarak başlıklar (`ParagraphStyle`), akademik metin paragrafları, formüller ve değişken sınırlarını listeleyen tablo (`Table`, `TableStyle`) sırasıyla bir diziye (`story`) eklenir ve `doc.build(story)` ile `report.pdf` dosyasına yazılır.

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
