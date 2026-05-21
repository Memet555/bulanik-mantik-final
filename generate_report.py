import os
import sys
sys.stdout.reconfigure(encoding='utf-8')

from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT

def create_academic_report(filename="report.pdf"):
    # 1. Doküman Hazırlığı
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        rightMargin=54, leftMargin=54, topMargin=54, bottomMargin=54
    )
    
    styles = getSampleStyleSheet()
    
    # Özel Stiller (Türkçe Karakter Uyumlu Standart Helvetica)
    title_style = ParagraphStyle(
        'CoverTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=24,
        leading=28,
        alignment=TA_CENTER,
        textColor=colors.HexColor('#1e3a8a'),
        spaceAfter=15
    )
    
    subtitle_style = ParagraphStyle(
        'CoverSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=12,
        leading=16,
        alignment=TA_CENTER,
        textColor=colors.HexColor('#475569'),
        spaceAfter=30
    )
    
    meta_style = ParagraphStyle(
        'CoverMeta',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=10,
        leading=14,
        alignment=TA_CENTER,
        textColor=colors.HexColor('#64748b'),
        spaceAfter=150
    )
    
    h1_style = ParagraphStyle(
        'Header1',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=16,
        leading=20,
        textColor=colors.HexColor('#1e3a8a'),
        spaceBefore=15,
        spaceAfter=10,
        keepWithNext=True
    )
    
    h2_style = ParagraphStyle(
        'Header2',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=16,
        textColor=colors.HexColor('#0f766e'),
        spaceBefore=10,
        spaceAfter=6,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'BodyTextJustified',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10.5,
        leading=15,
        alignment=TA_JUSTIFY,
        spaceAfter=8
    )
    
    bullet_style = ParagraphStyle(
        'BulletText',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10,
        leading=14,
        leftIndent=20,
        firstLineIndent=-10,
        spaceAfter=4
    )

    story = []

    # =========================================================================
    # KAPAK SAYFASI (Cover Page)
    # =========================================================================
    story.append(Spacer(1, 40))
    story.append(Paragraph("T.C. OYUN TEKNOLOJILERI ANABILIM DALI", subtitle_style))
    story.append(Paragraph("BULANIK MANTIK VE YAPAY ZEKA DERSI", subtitle_style))
    story.append(Spacer(1, 60))
    story.append(Paragraph("BULANIK MANTIK TABANLI DINAMIK OYUN ZORLUGU ADAPTASYON SISTEMI", title_style))
    story.append(Paragraph("Gelisilmis Akademik Proje Raporu", subtitle_style))
    story.append(Spacer(1, 40))
    story.append(Paragraph("Bu rapor, oyuncu performans, tepki suresi ve hata verilerine gore dinamik olarak oyun zorlugunu ayarlayan Mamdani tipi bir bulanik kontrol sisteminin tasarimi, implementasyonu ve statik modellerle karsilastirmali analizini icermektedir.", subtitle_style))
    story.append(Spacer(1, 80))
    story.append(Paragraph("Hazirlayan: Proje Ekibi / Ogrenci<br/>Tarih: Mayis 2026<br/>Sürüm: 2.0 (Gelisilmis)", meta_style))
    story.append(PageBreak())

    # =========================================================================
    # BÖLÜM 1: GİRİŞ VE PROBLEM TANIMI
    # =========================================================================
    story.append(Paragraph("1. Giris ve Problem Tanimi", h1_style))
    story.append(Paragraph(
        "Modern dijital oyun tasariminda, oyun zorlugunun dengelenmesi oyuncu bagliligi ve memnuniyeti acisindan kritik bir rol oynamaktadir. "
        "Geleneksel oyunlar genellikle baslangicta secilen sabit zorluk seviyelerine (Kolay, Normal, Zor vb.) dayanir. "
        "Ancak bu yaklasim, her oyuncunun kisisel yetenek egrisine uyum saglayamaz. Yetenekli bir oyuncu oyunu cok kolay bularak sıkılabilirken, "
        "daha az deneyimli bir oyuncu oyunun zorlugundan dolayi hayal kirikligina ugrayip oyunu terk edebilir.",
        body_style
    ))
    story.append(Paragraph(
        "Bu problemin cozumu, oyunun zorluk seviyesini oyuncunun anlik performansina gore gercek zamanli olarak uyarlayan Dinamik Oyun Zorlugu Dengelenmesi (Dynamic Game Difficulty Balancing - DGD) sistemleridir. "
        "Bu projede, oyuncunun Performansi, Reaksiyon Suresi ve Hata Sayisi girdi olarak alinmis; oyun zorlugunu dinamik ve yumusak gecislerle belirleyen bulanik mantik tabanli bir kontrol sistemi gelistirilmistir.",
        body_style
    ))
    story.append(Spacer(1, 10))

    # =========================================================================
    # BÖLÜM 2: NEDEN BULANIK MANTIK?
    # =========================================================================
    story.append(Paragraph("2. Neden Bulanik Mantik?", h1_style))
    story.append(Paragraph(
        "DGD sistemlerinde bulanik mantik kullanilmasinin temel gerekceleri sunlardir:",
        body_style
    ))
    story.append(Paragraph("• <b>Insani Muhakeme Yetenegi:</b> Oyuncu davranislari 'iyi' veya 'kotu' gibi kesin sinirlarla ayrilamaz. Bulanik mantik, bu tur belirsizlikleri sözel terimlerle modellemeyi saglar.", bullet_style))
    story.append(Paragraph("• <b>Yumusak Gecisler:</b> Statik mantiksal esikler (if-else kurallari) zorluk seviyesinde ani ve sarsici degisimlere yol acar. Bulanik mantik ise durulastirma sureci sayesinde dereceli ve hissiyat olarak puruzsuz zorluk gecisleri saglar.", bullet_style))
    story.append(Paragraph("• <b>Cok Kriterli Karar Verme:</b> Performansin yuksek fakat hata sayisinin da fazla oldugu karmasik durumlarda kurallarin birlesik agirligi ile en adil orta yol bulunabilir.", bullet_style))
    story.append(Spacer(1, 10))

    # =========================================================================
    # BÖLÜM 3: ÜYELİK FONKSİYONLARI VE DEĞİŞKEN TASARIMI
    # =========================================================================
    story.append(Paragraph("3. Uyelik Fonksiyonlari ve Degisken Tasarimi", h1_style))
    story.append(Paragraph(
        "Sistemde tanimlanan girdi ve cikti degiskenlerinin matematiksel sinirlari ve uyelik fonksiyonlari su sekildedir:",
        body_style
    ))
    
    # Tablo veri hazirlama
    table_data = [
        ['Degisken Adi', 'Tipi', 'Evrensel Kume', 'Sozel Terimler', 'Uyelik Fonksiyon Sınırları (trimf)'],
        ['Performans', 'Girdi', '[0, 100]', 'Dusuk, Orta, Yuksek', 'Dusuk: [0, 0, 50]\nOrta: [25, 50, 75]\nYuksek: [50, 100, 100]'],
        ['Reaksiyon Suresi', 'Girdi', '[0, 1000] ms', 'Hizli, Orta, Yavas', 'Hizli: [0, 0, 500]\nOrta: [250, 500, 750]\nYavas: [500, 1000, 1000]'],
        ['Hata Sayisi', 'Girdi', '[0, 15]', 'Az, Orta, Fazla', 'Az: [0, 0, 7]\nOrta: [3, 7.5, 12]\nFazla: [8, 15, 15]'],
        ['Oyun Zorlugu', 'Cikti', '[0, 100]', 'Kolay, Normal, Zor, Dinamik Zor', 'Kolay: [0, 0, 35]\nNormal: [20, 50, 80]\nZor: [65, 80, 95]\nDinamik Zor: [80, 100, 100]']
    ]
    
    t = Table(table_data, colWidths=[100, 45, 80, 130, 145])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1e3a8a')),
        ('TEXTCOLOR', (0,0), (-1,0), colors.whitesmoke),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BOTTOMPADDING', (0,0), (-1,0), 8),
        ('GRID', (0,0), (-1,-1), 0.5, colors.grey),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 8.5),
    ]))
    
    story.append(t)
    story.append(Spacer(1, 15))

    # =========================================================================
    # BÖLÜM 4: BULANIK KURAL TABANI TASARIMI
    # =========================================================================
    story.append(Paragraph("4. Bulanik Kural Tabani Tasarimi", h1_style))
    story.append(Paragraph(
        "Sistemimiz, oyuncunun farkli zihinsel ve motor beceri durumlarini simule eden <b>22 adet kurala</b> sahiptir. "
        "Kurallar rastgele kombinasyonlar yerine belirli oyuncu profilleri esas alinarak 3 ana gruba ayrilmistir:",
        body_style
    ))
    story.append(Paragraph("<b>1. Acemi Oyuncu Davranis Modellemesi (Beginner Behavior):</b> Dusuk performans, yavas reaksiyon suresi veya yuksek hata durumlarini degerlendirerek zorlugu 'Kolay' seviyesinde dengeler.", bullet_style))
    story.append(Paragraph("<b>2. Orta Seviye Oyuncu Davranis Modellemesi (Medium Behavior):</b> Dengeli performans ve hata degerlerine gore oyunun sıkıcı veya cok zor olmamasini saglayarak zorlugu 'Normal' veya 'Zor' seviyede tutar.", bullet_style))
    story.append(Paragraph("<b>3. Uzman Oyuncu Davranis Modellemesi (Expert Behavior):</b> Yuksek performans, dusuk hata ve hizli tepki surelerinde zorlugu 'Zor' veya maksimum uyarim icin 'Dinamik Zor' seviyesine cikarir.", bullet_style))
    story.append(Spacer(1, 10))

    # =========================================================================
    # BÖLÜM 5: ÇIKARIM VE DURULAŞTIRMA YÖNTEMİ
    # =========================================================================
    story.append(Paragraph("5. Cikarim ve Durulastirma Yontemi", h1_style))
    story.append(Paragraph(
        "Sistemde <b>Mamdani tipi bulanik cikarim</b> mekanizmasi kullanilmistir. Surec adimlari su sekildedir:",
        body_style
    ))
    story.append(Paragraph("<b>Adim 1 - Bulaniklastirma (Fuzzification):</b> Net girdi degerleri, ilgili degiskenlerin uyelik fonksiyonlarina tabi tutularak [0, 1] araliginda uyelik derecelerine donusturulur.", bullet_style))
    story.append(Paragraph("<b>Adim 2 - Operator Uygulama:</b> Kurallardaki 'VE' islemleri icin bulanik kesisim (MIN) operatoru kullanilarak kural tetiklenme derecesi (firing strength) hesaplanir.", bullet_style))
    story.append(Paragraph("<b>Adim 3 - Cikarim (Inference):</b> Her kuralin tetiklenme derecesi, o kuralin cikti kumesi uyelik fonksiyonunu keser (MIN kesme islemi).", bullet_style))
    story.append(Paragraph("<b>Adim 4 - Birlesim (Aggregation):</b> Tum kurallardan gelen kesilmis cikti kumeleri MAX operatoru kullanilarak tek bir bulanik karar kumesi halinde birlestirilir.", bullet_style))
    story.append(Paragraph("<b>Adim 5 - Durulastirma (Defuzzification):</b> Olusan birlesik cikti kumesinin <b>Agirlik Merkezi (Centroid)</b> alinir. Matematiksel ifadesi su sekildedir:", bullet_style))
    
    # Formül tablosu
    formula_style = ParagraphStyle(
        'FormulaText',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=12,
        alignment=TA_CENTER,
        spaceBefore=10,
        spaceAfter=10
    )
    story.append(Paragraph("<i>Zorluk_Net = ( ∫ μ_c(z) * z dz ) / ( ∫ μ_c(z) dz )</i>", formula_style))
    story.append(Spacer(1, 10))

    # =========================================================================
    # BÖLÜM 6: SABİT MODEL İLE KARŞILAŞTIRMA
    # =========================================================================
    story.append(Paragraph("6. Sabit (Statik) Model ile Karsilastirma", h1_style))
    story.append(Paragraph(
        "Bulanik kontrolorun basarisini analiz etmek amaciyla statik bir karsilastirma modeli gelistirilmistir. "
        "Bu statik model, girdileri doğrusal olarak normalize ettikten sonra agirlikli toplam alan su formulle calismaktadir:",
        body_style
    ))
    story.append(Paragraph("<i>Statik_Zorluk = 0.5 * Performans + 0.3 * (100 - Reaksiyon/10) + 0.2 * (100 - Hata/15 * 100)</i>", formula_style))
    story.append(Paragraph(
        "Bulanik model ile statik model arasindaki en buyuk fark; statik modelin girdilerdeki ufak degisimlere dogrusal ve sert tepkiler vermesidir. "
        "Bulanik sistem ise kural tabanindaki mantiksal iliskiler sayesinde karmasik oyuncu profillerini dogrusal olmayan sekilde yumusatarak cok daha dogal bir zorluk egrisi olusturur.",
        body_style
    ))
    story.append(Spacer(1, 10))

    # =========================================================================
    # BÖLÜM 7: TEST SENARYOLARI VE ANALİZ
    # =========================================================================
    story.append(Paragraph("7. Test Senaryolari ve Analiz", h1_style))
    story.append(Paragraph(
        "Sistem uzerinde 4 farkli oyuncu profili test edilmistir. Elde edilen bulgular asagidaki gibidir:",
        body_style
    ))
    story.append(Paragraph("<b>Senaryo A (Yeni Baslayan):</b> P=15, R=820ms, Hata=12. Bulanik sistem zorlugu 14.80 (Kolay) olarak belirlerken, statik model 16.90 uretmistir. Bulanik mantik oyuncunun yogun hata durumunu algilayip zorlugu korumustur.", bullet_style))
    story.append(Paragraph("<b>Senaryo B (Ortalama Oyuncu):</b> P=55, R=480ms, Hata=5. Bulanik zorluk 50.00 (Normal) olarak hesaplanmistir. Kural tabani dengeli davranisi normal zorluk ile odullendirmistir.", bullet_style))
    story.append(Paragraph("<b>Senaryo C (Hizli ama Sakar):</b> P=65, R=180ms, Hata=10. Oyuncu cok hizli reaksiyon vermesine ragmen cok hata yapmaktadir. Bulanik mantik ciktiyi 49.33 (Normal) seviyesinde tutarak adil bir oyun deneyimi sunmustur.", bullet_style))
    story.append(Paragraph("<b>Senaryo D (Profesyonel):</b> P=92, R=160ms, Hata=1. Cikti 86.85 (Dinamik Zor) hesaplanarak yetenekli oyuncunun oyun zevki maksimize edilmistir.", bullet_style))
    story.append(Spacer(1, 10))

    # =========================================================================
    # BÖLÜM 8: SONUÇ
    # =========================================================================
    story.append(Paragraph("8. Sonuc", h1_style))
    story.append(Paragraph(
        "Bu calismada, dinamik oyun zorlugu adaptasyonu problemi icin gelistirilen bulanik mantik tabanli cozum basariyla simule edilmistir. "
        "Uretilen sonuclar, bulanik cikarim sisteminin klasik karar verme yontemlerine kiyasla daha esnek, "
        "dogrusal olmayan ve oyuncuyu cezalandirmayan yumusak bir zorluk adaptasyonu sagladigini gostermistir. "
        "Bu calisma, oyun yapay zekasinda bulanik kontrol sistemlerinin pratik kullanimina basarili bir ornek teskil etmektedir.",
        body_style
    ))

    # Dokümanı Derle
    doc.build(story)
    print(f"Academic report generated and saved as '{filename}'!")

if __name__ == "__main__":
    create_academic_report()
