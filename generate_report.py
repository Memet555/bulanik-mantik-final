import os
import sys
sys.stdout.reconfigure(encoding='utf-8')

from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

def create_academic_report(filename="report.pdf"):
    # 1. Doküman Hazırlığı
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        rightMargin=54, leftMargin=54, topMargin=54, bottomMargin=54
    )
    
    # Türkçe Karakter Destekli Arial Font Kaydı
    arial_path = os.path.join(os.environ.get('WINDIR', 'C:\\Windows'), 'Fonts', 'arial.ttf')
    arial_bold_path = os.path.join(os.environ.get('WINDIR', 'C:\\Windows'), 'Fonts', 'arialbd.ttf')
    arial_italic_path = os.path.join(os.environ.get('WINDIR', 'C:\\Windows'), 'Fonts', 'ariali.ttf')
    
    if os.path.exists(arial_path):
        pdfmetrics.registerFont(TTFont('Arial', arial_path))
        font_normal = 'Arial'
    else:
        font_normal = 'Helvetica'
        
    if os.path.exists(arial_bold_path):
        pdfmetrics.registerFont(TTFont('Arial-Bold', arial_bold_path))
        font_bold = 'Arial-Bold'
    else:
        font_bold = 'Helvetica-Bold'
        
    if os.path.exists(arial_italic_path):
        pdfmetrics.registerFont(TTFont('Arial-Italic', arial_italic_path))
        font_italic = 'Arial-Italic'
    else:
        font_italic = 'Helvetica-Oblique'

    styles = getSampleStyleSheet()
    
    # Özel Stiller (Türkçe Karakter Uyumlu Standart Arial/Helvetica)
    title_style = ParagraphStyle(
        'CoverTitle',
        parent=styles['Normal'],
        fontName=font_bold,
        fontSize=24,
        leading=28,
        alignment=TA_CENTER,
        textColor=colors.HexColor('#1e3a8a'),
        spaceAfter=15
    )
    
    subtitle_style = ParagraphStyle(
        'CoverSubtitle',
        parent=styles['Normal'],
        fontName=font_normal,
        fontSize=12,
        leading=16,
        alignment=TA_CENTER,
        textColor=colors.HexColor('#475569'),
        spaceAfter=30
    )
    
    meta_style = ParagraphStyle(
        'CoverMeta',
        parent=styles['Normal'],
        fontName=font_italic,
        fontSize=11,
        leading=15,
        alignment=TA_CENTER,
        textColor=colors.HexColor('#64748b'),
        spaceAfter=150
    )
    
    h1_style = ParagraphStyle(
        'Header1',
        parent=styles['Normal'],
        fontName=font_bold,
        fontSize=15,
        leading=19,
        textColor=colors.HexColor('#1e3a8a'),
        spaceBefore=18,
        spaceAfter=10,
        keepWithNext=True
    )
    
    h2_style = ParagraphStyle(
        'Header2',
        parent=styles['Normal'],
        fontName=font_bold,
        fontSize=12,
        leading=16,
        textColor=colors.HexColor('#0f766e'),
        spaceBefore=12,
        spaceAfter=6,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'BodyTextJustified',
        parent=styles['Normal'],
        fontName=font_normal,
        fontSize=10.5,
        leading=15,
        alignment=TA_JUSTIFY,
        spaceAfter=8
    )
    
    bullet_style = ParagraphStyle(
        'BulletText',
        parent=styles['Normal'],
        fontName=font_normal,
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
    story.append(Paragraph("BULANIK MANTIK DERSİ", subtitle_style))
    story.append(Paragraph("DÖNEM PROJESİ RAPORU", subtitle_style))
    story.append(Spacer(1, 60))
    story.append(Paragraph("BULANIK MANTIK TABANLI DİNAMİK OYUN ZORLUĞU ADAPTASYON SİSTEMİ", title_style))
    story.append(Spacer(1, 40))
    story.append(Paragraph("Bu rapor, oyuncu performans, tepki süresi ve hata verilerine göre dinamik olarak oyun zorluğunu ayarlayan Mamdani tipi bir bulanık kontrol sisteminin tasarımı, implementasyonu ve statik modellerle karşılaştırmalı analizini içermektedir.", subtitle_style))
    story.append(Spacer(1, 100))
    story.append(Paragraph("Hazırlayan: Memet Orakci", meta_style))
    story.append(PageBreak())

    # =========================================================================
    # BÖLÜM 1: GİRİŞ VE PROBLEM TANIMI
    # =========================================================================
    story.append(Paragraph("1. Giriş ve Problem Tanımı", h1_style))
    story.append(Paragraph(
        "Modern dijital oyun tasarımında, oyun zorluğunun dengelenmesi oyuncu bağlılığı ve memnuniyeti açısından kritik bir rol oynamaktadır. "
        "Geleneksel oyunlar genellikle başlangıçta seçilen sabit zorluk seviyelerine (Kolay, Normal, Zor vb.) dayanır. "
        "Ancak bu yaklaşım, her oyuncunun kişisel yetenek eğrisine uyum sağlayamaz. Yetenekli bir oyuncu oyunu çok kolay bularak sıkılabilirken, "
        "daha az deneyimli bir oyuncu oyunun zorluğundan dolayı hayal kırıklığına uğrayıp oyunu terk edebilir.",
        body_style
    ))
    story.append(Paragraph(
        "Bu problemin çözümü, oyunun zorluk seviyesini oyuncunun anlık performansına göre gerçek zamanlı olarak uyarlayan Dinamik Oyun Zorluğu Dengelenmesi (Dynamic Game Difficulty Balancing - DGD) sistemleridir. "
        "Bu projede, oyuncunun Performansı, Reaksiyon Süresi ve Hata Sayısı girdi olarak alınmış; oyun zorluğunu dinamik ve yumuşak geçişlerle belirleyen bulanık mantık tabanlı bir kontrol sistemi geliştirilmiştir.",
        body_style
    ))
    story.append(Spacer(1, 10))

    # =========================================================================
    # BÖLÜM 2: NEDEN BULANIK MANTIK?
    # =========================================================================
    story.append(Paragraph("2. Neden Bulanık Mantık?", h1_style))
    story.append(Paragraph(
        "DGD sistemlerinde bulanık mantık kullanılmasının temel gerekçeleri şunlardır:",
        body_style
    ))
    story.append(Paragraph("• <b>İnsani Muhakeme Yeteneği:</b> Oyuncu davranışları 'iyi' veya 'kötü' gibi kesin sınırlarla ayrılamaz. Bulanık mantık, bu tür belirsizlikleri sözel terimlerle modellemeyi sağlar.", bullet_style))
    story.append(Paragraph("• <b>Yumuşak Geçişler:</b> Statik mantıksal eşikler (if-else kuralları) zorluk seviyesinde ani ve sarsıcı değişimlere yol açar. Bulanık mantık ise durulaştırma süreci sayesinde dereceli ve hissiyat olarak pürüzsüz zorluk geçişleri sağlar.", bullet_style))
    story.append(Paragraph("• <b>Çok Kriterli Karar Verme:</b> Performansın yüksek fakat hata sayısının da fazla olduğu karmaşık durumlarda kurallarin birleşik ağırlığı ile en adil orta yol bulunabilir.", bullet_style))
    story.append(Spacer(1, 10))

    # =========================================================================
    # BÖLÜM 3: ÜYELİK FONKSİYONLARI VE DEĞİŞKEN TASARIMI
    # =========================================================================
    story.append(Paragraph("3. Üyelik Fonksiyonları ve Değişken Tasarımı", h1_style))
    story.append(Paragraph(
        "Sistemde tanımlanan girdi ve çıktı değişkenlerinin matematiksel sınırları ve üyelik fonksiyonları şu şekildedir:",
        body_style
    ))
    
    # Tablo veri hazırlama
    table_data = [
        ['Değişken Adı', 'Tipi', 'Evrensel Küme', 'Sözel Terimler', 'Üyelik Fonksiyon Sınırları (trimf)'],
        ['Performans', 'Girdi', '[0, 100]', 'Düşük, Orta, Yüksek', 'Düşük: [0, 0, 50]\nOrta: [25, 50, 75]\nYüksek: [50, 100, 100]'],
        ['Reaksiyon Süresi', 'Girdi', '[0, 1000] ms', 'Hızlı, Orta, Yavaş', 'Hızlı: [0, 0, 500]\nOrta: [250, 500, 750]\nYavaş: [500, 1000, 1000]'],
        ['Hata Sayısı', 'Girdi', '[0, 15]', 'Az, Orta, Fazla', 'Az: [0, 0, 7]\nOrta: [3, 7.5, 12]\nFazla: [8, 15, 15]'],
        ['Oyun Zorluğu', 'Çıktı', '[0, 100]', 'Kolay, Normal, Zor, Dinamik Zor', 'Kolay: [0, 0, 35]\nNormal: [20, 50, 80]\nZor: [65, 80, 95]\nDinamik Zor: [80, 100, 100]']
    ]
    
    t = Table(table_data, colWidths=[95, 45, 85, 125, 150])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1e3a8a')),
        ('TEXTCOLOR', (0,0), (-1,0), colors.whitesmoke),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BOTTOMPADDING', (0,0), (-1,0), 8),
        ('GRID', (0,0), (-1,-1), 0.5, colors.grey),
        ('FONTNAME', (0,0), (-1,0), font_bold),
        ('FONTNAME', (0,1), (-1,-1), font_normal),
        ('FONTSIZE', (0,0), (-1,-1), 8.5),
    ]))
    
    story.append(t)
    story.append(Spacer(1, 15))

    # =========================================================================
    # BÖLÜM 4: BULANIK KURAL TABANI TASARIMI
    # =========================================================================
    story.append(Paragraph("4. Bulanık Kural Tabanı Tasarımı", h1_style))
    story.append(Paragraph(
        "Sistemimiz, oyuncunun farklı zihinsel ve motor beceri durumlarını simüle eden <b>22 adet kurala</b> sahiptir. "
        "Kurallar rastgele kombinasyonlar yerine belirli oyuncu profilleri esas alınarak 3 ana gruba ayrılmıştır:",
        body_style
    ))
    story.append(Paragraph("<b>1. Acemi Oyuncu Davranış Modellemesi (Beginner Behavior):</b> Düşük performans, yavaş reaksiyon süresi veya yüksek hata durumlarını değerlendirerek zorluğu 'Kolay' seviyesinde dengeler.", bullet_style))
    story.append(Paragraph("<b>2. Orta Seviye Oyuncu Davranış Modellemesi (Medium Behavior):</b> Dengeli performans ve hata değerlerine göre oyunun sıkıcı veya çok zor olmamasını sağlayarak zorluğu 'Normal' veya 'Zor' seviyede tutar.", bullet_style))
    story.append(Paragraph("<b>3. Uzman Oyuncu Davranış Modellemesi (Expert Behavior):</b> Yüksek performans, düşük hata ve hızlı tepki sürelerinde zorluğu 'Zor' veya maksimum uyarım için 'Dinamik Zor' seviyesine çıkarır.", bullet_style))
    story.append(Spacer(1, 10))

    # =========================================================================
    # BÖLÜM 5: ÇIKARIM VE DURULAŞTIRMA YÖNTEMİ
    # =========================================================================
    story.append(Paragraph("5. Çıkarım ve Durulaştırma Yöntemi", h1_style))
    story.append(Paragraph(
        "Sistemde <b>Mamdani tipi bulanık çıkarım</b> mekanizması kullanılmıştır. Süreç adımları şu şekildedir:",
        body_style
    ))
    story.append(Paragraph("<b>Adım 1 - Bulanıklaştırma (Fuzzification):</b> Net girdi değerleri, ilgili değişkenlerin üyelik fonksiyonlarına tabi tutularak [0, 1] aralığında üyelik derecelerine dönüştürülür.", bullet_style))
    story.append(Paragraph("<b>Adım 2 - Operatör Uygulama:</b> Kurallardaki 'VE' işlemleri için bulanık kesişim (MIN) operatörü kullanılarak kural tetiklenme derecesi (firing strength) hesaplanır.", bullet_style))
    story.append(Paragraph("<b>Adım 3 - Çıkarım (Inference):</b> Her kuralın tetiklenme derecesi, o kuralın çıktı kümesi üyelik fonksiyonunu keser (MIN kesme işlemi).", bullet_style))
    story.append(Paragraph("<b>Adım 4 - Birleşim (Aggregation):</b> Tüm kurallardan gelen kesilmiş çıktı kümeleri MAX operatörü kullanılarak tek bir bulanık karar kümesi halinde birleştirilir.", bullet_style))
    story.append(Paragraph("<b>Adım 5 - Durulaştırma (Defuzzification):</b> Oluşan birleşik çıktı kümesinin <b>Ağırlık Merkezi (Centroid)</b> alınır. Matematiksel ifadesi şu şekildedir:", bullet_style))
    
    # Formül tablosu
    formula_style = ParagraphStyle(
        'FormulaText',
        parent=styles['Normal'],
        fontName=font_italic,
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
    story.append(Paragraph("6. Sabit (Statik) Model ile Karşılaştırma", h1_style))
    story.append(Paragraph(
        "Bulanık kontrolörün başarısını analiz etmek amacıyla statik bir karşılaştırma modeli geliştirilmiştir. "
        "Bu statik model, girdileri doğrusal olarak normalize ettikten sonra ağırlıklı toplam alan şu formülle çalışmaktadır:",
        body_style
    ))
    story.append(Paragraph("<i>Statik_Zorluk = 0.5 * Performans + 0.3 * (100 - Reaksiyon/10) + 0.2 * (100 - Hata/15 * 100)</i>", formula_style))
    story.append(Paragraph(
        "Bulanık model ile statik model arasındaki en büyük fark; statik modelin girdilerdeki ufak değişimlere doğrusal ve sert tepkiler vermesidir. "
        "Bulanık sistem ise kural tabanındaki mantıksal ilişkiler sayesinde karmaşık oyuncu profillerini doğrusal olmayan şekilde yumuşatarak çok daha doğal bir zorluk eğrisi oluşturur.",
        body_style
    ))
    story.append(Spacer(1, 10))

    # =========================================================================
    # BÖLÜM 7: TEST SENARYOLARI VE ANALİZ
    # =========================================================================
    story.append(Paragraph("7. Test Senaryoları ve Analiz", h1_style))
    story.append(Paragraph(
        "Sistem üzerinde 4 farklı oyuncu profili test edilmiştir. Elde edilen bulgular aşağıdaki gibidir:",
        body_style
    ))
    story.append(Paragraph("<b>Senaryo A (Yeni Başlayan):</b> P=15, R=820ms, Hata=12. Bulanık sistem zorluğu 14.80 (Kolay) olarak belirlerken, statik model 16.90 üretmiştir. Bulanık mantık oyuncunun yoğun hata durumunu algılayıp zorluğu korumuştur.", bullet_style))
    story.append(Paragraph("<b>Senaryo B (Ortalama Oyuncu):</b> P=55, R=480ms, Hata=5. Bulanık zorluk 50.00 (Normal) olarak hesaplanmıştır. Kural tabanı dengeli davranışı normal zorluk ile ödüllendirmiştir.", bullet_style))
    story.append(Paragraph("<b>Senaryo C (Hızlı ama Sakar):</b> P=65, R=180ms, Hata=10. Oyuncu çok hızlı reaksiyon vermesine rağmen çok hata yapmaktadır. Bulanık mantık çıktıyı 49.33 (Normal) seviyesinde tutarak adil bir oyun deneyimi sunmuştur.", bullet_style))
    story.append(Paragraph("<b>Senaryo D (Profesyonel):</b> P=92, R=160ms, Hata=1. Çıktı 86.85 (Dinamik Zor) hesaplanarak yetenekli oyuncunun oyun zevki maksimize edilmiştir.", bullet_style))
    story.append(Spacer(1, 10))

    # =========================================================================
    # BÖLÜM 8: SONUÇ
    # =========================================================================
    story.append(Paragraph("8. Sonuç", h1_style))
    story.append(Paragraph(
        "Bu çalışmada, dinamik oyun zorluğu adaptasyonu problemi için geliştirilen bulanık mantık tabanlı çözüm başarıyla simüle edilmiştir. "
        "Üretilen sonuçlar, bulanık çıkarım sisteminin klasik karar verme yöntemlerine kıyasla daha esnek, "
        "doğrusal olmayan ve oyuncuyu cezalandırmayan yumuşak bir zorluk adaptasyonu sağladığını göstermiştir. "
        "Bu çalışma, oyun yapay zekasında bulanık kontrol sistemlerinin pratik kullanımına başarılı bir örnek teşkil etmektedir.",
        body_style
    ))

    # =========================================================================
    # BÖLÜM 9: KAYNAKÇA
    # =========================================================================
    story.append(Spacer(1, 10))
    story.append(Paragraph("9. Kaynakça", h1_style))
    story.append(Paragraph("[1] Zadeh, L. A. (1965). 'Fuzzy sets'. <i>Information and Control</i>, 8(3), 338-353.", bullet_style))
    story.append(Paragraph("[2] Mamdani, E. H., & Assilian, S. (1975). 'An experiment in linguistic synthesis with a fuzzy logic controller'. <i>International Journal of Man-Machine Studies</i>, 7(1), 1-13.", bullet_style))
    story.append(Paragraph("[3] Hunicke, R. (2005). 'Case study: Hamlet. a system for dynamic game difficulty balancing'. In <i>Proceedings of the International Conference on the Foundations of Digital Games</i>.", bullet_style))
    story.append(Paragraph("[4] Demasi, P., & Cruz, A. J. (2002). 'Fuzzy logic for behavioral control of autonomous agents in digital games'. <i>Proceedings of SBGames</i>.", bullet_style))
    story.append(Paragraph("[5] Scikit-Fuzzy Library Documentation. Available online: https://pythonhosted.org/scikit-fuzzy/ (Accessed: May 2026).", bullet_style))
    story.append(Spacer(1, 15))

    # Dokümanı Derle
    doc.build(story)
    print(f"Academic report generated and saved as '{filename}'!")

if __name__ == "__main__":
    create_academic_report()
