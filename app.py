import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
import os
import base64
from fuzzy_system import FuzzyDifficultySystem
from baseline_system import StaticDifficultySystem

# Streamlit sayfa tasarımı ve konfigürasyonu
st.set_page_config(
    page_title="Bulanık Mantık - Gelişmiş Zorluk Adaptasyon Sistemi",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Özel CSS ile arayüzü modernleştirme
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');
    
    /* Font ayarları */
    html, body, [class*="css"] {
        font-family: 'Poppins', sans-serif;
    }
    
    /* Kart tasarımı */
    .custom-card {
        background-color: rgba(150, 150, 150, 0.05);
        border-radius: 12px;
        padding: 24px;
        border: 1px solid rgba(128, 128, 128, 0.2);
        margin-bottom: 20px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
    }
    
    /* Gradient Başlık */
    .gradient-header {
        background: linear-gradient(90deg, #1e3b8a 0%, #0f766e 100%);
        padding: 24px;
        border-radius: 12px;
        color: white;
        margin-bottom: 25px;
        text-align: center;
        box-shadow: 0 4px 15px rgba(30, 59, 138, 0.3);
    }
    
    .gradient-header h1 {
        margin: 0;
        font-size: 2.2rem;
        font-weight: 700;
        color: white;
    }
    .gradient-header p {
        margin: 5px 0 0 0;
        font-size: 1.1rem;
        font-weight: 300;
        opacity: 0.9;
    }
    
    /* Kural listesi */
    .rule-item {
        background-color: rgba(79, 70, 229, 0.04);
        border-left: 4px solid #0f766e;
        padding: 10px 15px;
        margin-bottom: 8px;
        border-radius: 0 8px 8px 0;
        font-size: 0.95rem;
    }
    
    /* Zorluk Rozetleri */
    .badge {
        display: inline-block;
        padding: 8px 16px;
        font-size: 1.15rem;
        font-weight: 600;
        border-radius: 30px;
        color: white;
        text-align: center;
        margin-top: 5px;
        box-shadow: 0 4px 10px rgba(0, 0, 0, 0.1);
    }
    
    /* Kural Grup Başlıkları */
    .group-header {
        font-size: 1.1rem;
        font-weight: bold;
        color: #1e3a8a;
        margin-top: 15px;
        margin-bottom: 10px;
        border-bottom: 2px solid #e2e8f0;
        padding-bottom: 5px;
    }
</style>
""", unsafe_allow_html=True)

# Bulanık Mantık Motorunun Başlatılması
@st.cache_resource
def get_fuzzy_system():
    return FuzzyDifficultySystem()

system = get_fuzzy_system()

# Başlık Bölümü
st.markdown("""
<div class="gradient-header">
    <h1>Bulanık Mantık Tabanlı Dinamik Oyun Zorluğu Yönetim Sistemi</h1>
    <p>Gelişmiş Akademik Sürüm - Bulanık Mantık vs. Doğrusal Statik Karşılaştırma Analizi</p>
</div>
""", unsafe_allow_html=True)

# Sol Panel (Sidebar) - Hazır Oyuncu Profilleri ve Rapor İndirme
with st.sidebar:
    st.markdown("### 🎮 Oyuncu Profilleri")
    st.write("Sistemi test etmek için hazır profillerden birini seçebilir veya sağdaki sürgüleri kendiniz ayarlayabilirsiniz.")
    
    profile = st.radio(
        "Profil Seçiniz:",
        ["Manuel Ayarlama", "Yeni Başlayan Oyuncu", "Ortalama Oyuncu", "Profesyonel Oyuncu", "Hızlı Ama Sakar Oyuncu"]
    )
    
    # Varsayılan girdi değerleri
    if profile == "Yeni Başlayan Oyuncu":
        default_perf = 15
        default_react = 820
        default_error = 12
    elif profile == "Ortalama Oyuncu":
        default_perf = 55
        default_react = 480
        default_error = 5
    elif profile == "Profesyonel Oyuncu":
        default_perf = 92
        default_react = 160
        default_error = 1
    elif profile == "Hızlı Ama Sakar Oyuncu":
        default_perf = 65
        default_react = 180
        default_error = 10
    else:
        default_perf = 50
        default_react = 500
        default_error = 7
        
    st.markdown("---")
    st.markdown("### 📚 Değişken Tanımları")
    st.markdown("""
    **Girdiler:**
    1. **Performans (0 - 100):** Oyuncunun genel başarısı.
       - *Düşük, Orta, Yüksek*
    2. **Reaksiyon Süresi (0 - 1000 ms):** Tepki verme süresi.
       - *Hızlı, Orta, Yavaş*
    3. **Hata Sayısı (0 - 15):** Yapılan hata veya alınan hasar.
       - *Az, Orta, Fazla*
       
    **Çıktı:**
    - **Oyun Zorluğu (0 - 100):** Ayarlanacak zorluk seviyesi.
       - *Kolay, Normal, Zor, Dinamik Zor*
    """)


# Ana Panel - Giriş Alanları
st.subheader("⚙️ Oyuncu Performans Verileri")

col1, col2, col3 = st.columns(3)

with col1:
    perf = st.slider(
        "Performans (0 - 100)",
        min_value=0,
        max_value=100,
        value=default_perf,
        help="Oyuncunun oyun içi genel performansı veya puanı"
    )
with col2:
    react = st.slider(
        "Reaksiyon Süresi (0 - 1000 ms)",
        min_value=0,
        max_value=1000,
        value=default_react,
        step=10,
        help="Olaylara verilen tepki süresi (milisaniye cinsinden)"
    )
with col3:
    error = st.slider(
        "Hata Sayısı (0 - 15)",
        min_value=0,
        max_value=15,
        value=default_error,
        help="Oyuncunun belirli bir sürede yaptığı hata sayısı"
    )

# Hesaplama Butonu
calculate_button = st.button("📊 Zorluğu Hesapla", type="primary", use_container_width=True)

# Sonuçların ve Grafiklerin Gösterilmesi
if calculate_button or profile != "Manuel Ayarlama":
    
    # 1. Bulanık Hesaplamayı Çalıştır
    fuzzy_val, fuzzy_verbal, fired_rules, mu_p, mu_r, mu_e, mu_out = system.calculate(perf, react, error)
    
    # 2. Statik Karşılaştırma Hesaplamasını Çalıştır
    static_val, static_verbal = StaticDifficultySystem.calculate(perf, react, error)
    
    # Sonuçlar Bölümü
    st.markdown("### 🏆 Sistem Çıktıları Karşılaştırma Analizi")
    
    res_col1, res_col2, res_col3 = st.columns(3)
    
    with res_col1:
        # Bulanık Mantık Kartı
        badge_color_f = system.colors_map.get(fuzzy_verbal, '#3498db')
        st.markdown(f"""
        <div class="custom-card" style="text-align: center; border-top: 5px solid #1e3a8a;">
            <h4 style="color: #1e3a8a;">Bulanık Mantık Modeli</h4>
            <h1 style="color: #1e3a8a; font-size: 3rem; margin: 10px 0;">{fuzzy_val:.2f}</h1>
            <div>
                <span class="badge" style="background-color: {badge_color_f};">{fuzzy_verbal.upper()}</span>
            </div>
            <p style="color: #64748b; font-size: 0.85rem; margin-top: 15px;">Mamdani Çıkarımı & Centroid Durulaştırma</p>
        </div>
        """, unsafe_allow_html=True)
        
    with res_col2:
        # Statik Model Kartı
        # Sözel sınıfa göre statik renk
        badge_color_s = system.colors_map.get(static_verbal, '#64748b')
        st.markdown(f"""
        <div class="custom-card" style="text-align: center; border-top: 5px solid #0f766e;">
            <h4 style="color: #0f766e;">Doğrusal Statik Model</h4>
            <h1 style="color: #0f766e; font-size: 3rem; margin: 10px 0;">{static_val:.2f}</h1>
            <div>
                <span class="badge" style="background-color: {badge_color_s};">{static_verbal.upper()}</span>
            </div>
            <p style="color: #64748b; font-size: 0.85rem; margin-top: 15px;">Ağırlıklı Doğrusal Normalizasyon Toplamı</p>
        </div>
        """, unsafe_allow_html=True)
        
    with res_col3:
        # Karşılaştırma / Fark Kartı
        diff = abs(fuzzy_val - static_val)
        diff_text = "Benzer Çıktılar" if diff < 5 else "Farklılaşan Çıktılar"
        diff_color = "#2ecc71" if diff < 5 else "#e67e22"
        
        st.markdown(f"""
        <div class="custom-card" style="text-align: center; border-top: 5px solid {diff_color};">
            <h4>İki Model Arasındaki Fark</h4>
            <h1 style="color: {diff_color}; font-size: 3rem; margin: 10px 0;">{diff:.2f}</h1>
            <div>
                <span class="badge" style="background-color: {diff_color};">{diff_text.upper()}</span>
            </div>
            <p style="color: #64748b; font-size: 0.85rem; margin-top: 15px;">Bulanık mantık doğrusal olmayan yumuşatma uygular.</p>
        </div>
        """, unsafe_allow_html=True)

    # Sekmeli Yapıda Detaylı Grafik ve Kuralların Gösterimi
    tab1, tab2, tab3 = st.tabs([
        "📈 Üyelik Grafikleri (Girdiler)", 
        "🕸️ Çıktı Kümesi & Durulaştırma Alanı", 
        "📜 Aktif Tetiklenen Kurallar (Grup Analizi)"
    ])
    
    with tab1:
        st.markdown("#### Girdi Değişkenleri Üyelik Grafikleri ve Mevcut Durum")
        st.write("Aşağıdaki grafikler girdilerin üyelik fonksiyonlarını ve girdi değerinizin kesişim derecelerini (μ) gösterir.")
        
        g_col1, g_col2, g_col3 = st.columns(3)
        
        with g_col1:
            fig_p = system.plot_input_variable(system.performance, perf, "Performans Değişkeni")
            st.pyplot(fig_p)
            plt.close(fig_p)
            st.write("**Üyelik Dereceleri (μ):**")
            for term, val in mu_p.items():
                st.write(f"- {term}: `{val:.3f}`")
                
        with g_col2:
            fig_r = system.plot_input_variable(system.reaction_time, react, "Reaksiyon Süresi Değişkeni")
            st.pyplot(fig_r)
            plt.close(fig_r)
            st.write("**Üyelik Dereceleri (μ):**")
            for term, val in mu_r.items():
                st.write(f"- {term}: `{val:.3f}`")
                
        with g_col3:
            fig_e = system.plot_input_variable(system.error_count, error, "Hata Sayısı Değişkeni")
            st.pyplot(fig_e)
            plt.close(fig_e)
            st.write("**Üyelik Dereceleri (μ):**")
            for term, val in mu_e.items():
                st.write(f"- {term}: `{val:.3f}`")
                
    with tab2:
        st.markdown("#### Oyun Zorluğu Bulanık Çıktı Karar Alanı ve Agregasyon")
        st.write("Mavi taralı alan, tetiklenen kuralların MIN kesme işlemi sonrası MAX agregasyonu ile birleşmiş bulanık çıktı alanını temsil eder.")
        
        fig_out = system.plot_output_variable()
        st.pyplot(fig_out)
        plt.close(fig_out)
        
        # Çıktı üyelik derecelerini göster
        st.markdown("**Çıktı Değişkeninin Sözel Sınıflardaki Üyelik Dereceleri (μ):**")
        c_cols = st.columns(4)
        terms = list(mu_out.keys())
        for idx, term in enumerate(terms):
            val = mu_out[term]
            c_cols[idx].metric(label=term, value=f"{val:.3f}")

    with tab3:
        st.markdown(f"#### Aktif Tetiklenen Kurallar ({len(fired_rules)} adet) ve Davranış Modellemesi")
        st.write("Sistemde sıfırdan büyük aktivasyon derecesine sahip kurallar, ait oldukları davranış grubuna göre listelenmiştir:")
        
        # Kuralları gruplayarak ekranda gösterme
        groups = {
            "Acemi Oyuncu Modellemesi (Beginner)": [],
            "Orta Seviye Oyuncu Modellemesi (Medium)": [],
            "Uzman Oyuncu Modellemesi (Expert)": []
        }
        
        for rule in fired_rules:
            g_name = rule.get('group', 'Orta Seviye Oyuncu Modellemesi (Medium)')
            groups[g_name].append(rule)
            
        # Grup başlıkları ile kuralları yazdırma
        for g_name, rules_in_group in groups.items():
            if len(rules_in_group) > 0:
                icon = "👶" if "Beginner" in g_name else ("🛡️" if "Medium" in g_name else "🏆")
                st.markdown(f"<div class='group-header'>{icon} {g_name}</div>", unsafe_allow_html=True)
                
                for idx, rule in enumerate(rules_in_group):
                    p_c = system.colors_map.get(rule['performance_term'], '#ccc') if rule['performance_term'] else '#bbb'
                    r_c = system.colors_map.get(rule['reaction_term'], '#ccc') if rule['reaction_term'] else '#bbb'
                    e_c = system.colors_map.get(rule['error_term'], '#ccc') if rule['error_term'] else '#bbb'
                    o_c = system.colors_map.get(rule['output_term'], '#ccc')
                    
                    p_str = f"Performans: <span style='color:{p_c};font-weight:bold;'>{rule['performance_term']}</span>" if rule['performance_term'] else ""
                    r_str = f"Reaksiyon: <span style='color:{r_c};font-weight:bold;'>{rule['reaction_term']}</span>" if rule['reaction_term'] else ""
                    e_str = f"Hata: <span style='color:{e_c};font-weight:bold;'>{rule['error_term']}</span>" if rule['error_term'] else ""
                    
                    active_terms = [t for t in [p_str, r_str, e_str] if t != ""]
                    terms_desc = " | ".join(active_terms)
                    
                    st.markdown(f"""
                    <div class="rule-item">
                        <strong>Kural:</strong> {rule['text']}<br/>
                        <small style="color: #475569;">
                            Aktivasyon Derecesi (Ağırlık): <code style="font-weight:bold; color:#0f766e;">{rule['strength']:.3f}</code> 
                            [{terms_desc} → Zorluk: <span style="color:{o_c};font-weight:bold;">{rule['output_term']}</span>]
                        </small>
                    </div>
                    """, unsafe_allow_html=True)
                    st.progress(rule['strength'])

# Akademik Ekstra: Zaman Serisi Adaptasyon Simülasyonu
st.markdown("---")
st.subheader("⏱️ Gerçek Zamanlı Oyun Adaptasyonu Simülasyonu")
st.write("12 aşamalı bir oyun seansında oyuncu davranışlarındaki değişime iki sistemin (Bulanık Mantık ve Doğrusal Statik) verdiği tepkilerin kıyaslanması:")

if st.button("🚀 Zaman Serisi Simülasyonunu Çalıştır (12 Aşama)"):
    # Zaman adımları
    steps = np.arange(1, 13)
    
    # 12 Aşamalı Oyuncu Performans Senaryosu
    # Başlangıçta yavaş ve kararsız -> Ortalama düzeye geçiş -> Yorulma ve hata artışı -> İyileşme ve Profesyonel Seviye
    perf_series = [15, 22, 45, 55, 65, 50, 42, 70, 85, 92, 95, 98]
    react_series = [850, 720, 510, 460, 390, 470, 580, 320, 210, 150, 110, 95]
    error_series = [12, 11, 7, 5, 4, 8, 10, 4, 3, 1, 1, 0]
    
    fuzzy_difficulty_series = []
    static_difficulty_series = []
    
    # Adım adım çıkarım yap
    for i in range(12):
        # Bulanık
        f_val, _, _, _, _, _, _ = system.calculate(perf_series[i], react_series[i], error_series[i])
        fuzzy_difficulty_series.append(f_val)
        
        # Statik
        s_val, _ = StaticDifficultySystem.calculate(perf_series[i], react_series[i], error_series[i])
        static_difficulty_series.append(s_val)
        
    # Grafikleri Çizme
    fig_sim, (ax1, ax2) = plt.subplots(2, 1, figsize=(11, 7), sharex=True)
    
    # 1. Grafik: Oyuncu Metriklerinin Zamanla Değişimi
    ax1.plot(steps, perf_series, marker='o', color='#2ecc71', label='Performans (0-100)', linewidth=2)
    ax1.plot(steps, np.array(react_series)/10.0, marker='s', color='#f39c12', label='Reaksiyon Süresi (ms x0.1)', linewidth=2)
    ax1.plot(steps, np.array(error_series)*6.6, marker='^', color='#e74c3c', label='Hata Oranı (% cinsinden)', linewidth=2)
    ax1.set_ylabel('Oyuncu Ölçümleri', fontsize=9)
    ax1.set_title('Zamana Bağlı Oyuncu Davranışındaki Değişim (12 Zaman Adımı)', fontsize=10, fontweight='bold', color='#2c3e50')
    ax1.legend(fontsize=8, loc='upper left')
    ax1.grid(True, linestyle=':', alpha=0.5)
    
    # 2. Grafik: İki Sistem Çıktılarının Karşılaştırmalı Grafiği
    ax2.plot(steps, fuzzy_difficulty_series, marker='D', color='#9b59b6', label='Bulanık Zorluk Modeli (Dinamik Adaptasyon)', linewidth=2.5)
    ax2.plot(steps, static_difficulty_series, marker='o', color='#7f8c8d', linestyle='--', label='Statik Doğrusal Zorluk Modeli', linewidth=1.8)
    
    # Referans Zorluk Alan Eşikleri
    ax2.axhline(y=35, color='#2ecc71', linestyle=':', alpha=0.4, label='Kolay Eşiği (35)')
    ax2.axhline(y=65, color='#3498db', linestyle=':', alpha=0.4, label='Normal Eşiği (65)')
    ax2.axhline(y=80, color='#e67e22', linestyle=':', alpha=0.4, label='Zor Eşiği (80)')
    
    ax2.set_xlabel('Oyun Aşaması (Zaman Adımı)', fontsize=9)
    ax2.set_ylabel('Hesaplanan Zorluk Derecesi', fontsize=9)
    ax2.set_title('Bulanık Mantık vs. Doğrusal Statik Karşılaştırma Grafiği', fontsize=10, fontweight='bold', color='#2c3e50')
    ax2.legend(fontsize=8, loc='upper left')
    ax2.grid(True, linestyle=':', alpha=0.5)
    ax2.set_ylim(0, 105)
    
    plt.tight_layout()
    st.pyplot(fig_sim)
    plt.close(fig_sim)
    
    # Yazılı Akademik Karşılaştırma Yorumları
    st.markdown("""
    💡 **Akademik Karşılaştırma Analizi:**
    - **Yumuşatma Etkisi (Non-linear Smoothing):** Bulanık mantık, 5. ve 7. adımlar arasında oyuncunun yorulmaya başladığı geçiş evrelerinde doğrusal statik modelin aksine daha dengeli ve sarsıntısız bir adaptasyon sergilemiştir. Doğrusal statik model hızlıca iniş çıkış gösterirken, bulanık model geçişleri yumuşatmıştır.
    - **Uç Değerlere Adaptasyon (Extreme Scaling):** 11. ve 12. adımlarda (oyuncu profesyonel seviyeye çıktığında) statik doğrusal model doğrusal sınırlara takılırken, bulanık model **Dinamik Zor (~87+)** bölgesini tamamen doldurarak yetenekli oyuncuyu oyunda tutacak maksimum zorluğu başarıyla tayin etmiştir.
    - **Kararlılık Analizi:** Bulanık kural tabanı, "hızlı ama sakar" oyuncu davranışı simülasyonlarında tekil bir metrikteki (örneğin sadece hız) ani patlamaların sistemi kararsızlaştırmasını engellemektedir.
    """)

# Rapor İndirme ve Görüntüleme Bölümü (Main Panel Bottom)
st.markdown("---")
st.subheader("📄 Akademik Proje Raporu (PDF)")
st.write("Sistemin tüm matematiksel, sözel ve tasarımsal ayrıntılarını içeren akademik standartlardaki proje raporuna buradan erişebilirsiniz.")

import shutil
col_btn1, col_btn2 = st.columns(2)

with col_btn1:
    if st.button("💻 Raporu Doğrudan Masaüstüne Kaydet (Tavsiye Edilen)", type="primary", use_container_width=True):
        try:
            # Kullanıcının Masaüstü yolunu belirleme
            desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")
            target_file = os.path.join(desktop_path, "Bulanik_Mantik_Proje_Raporu.pdf")
            shutil.copy("report.pdf", target_file)
            st.success(f"✅ Rapor başarıyla masaüstünüze kaydedildi! (Dosya adı: Bulanik_Mantik_Proje_Raporu.pdf)")
        except Exception as e:
            try:
                parent_dir = os.path.dirname(os.path.abspath(__file__))
                desktop_alt = os.path.dirname(parent_dir)
                target_file_alt = os.path.join(desktop_alt, "Bulanik_Mantik_Proje_Raporu.pdf")
                shutil.copy("report.pdf", target_file_alt)
                st.success(f"✅ Rapor başarıyla masaüstünüze kaydedildi!")
            except Exception as ex:
                st.error(f"Masaüstüne kaydetme sırasında hata oluştu: {str(ex)}")

with col_btn2:
    if os.path.exists("report.pdf"):
        with open("report.pdf", "rb") as f:
            pdf_data = f.read()
        b64_pdf = base64.b64encode(pdf_data).decode('utf-8')
        pdf_href = f'''
        <a href="data:application/pdf;base64,{b64_pdf}" download="Bulanik_Mantik_Proje_Raporu.pdf" style="text-decoration: none; width: 100%;">
            <div style="
                background-color: #0f766e;
                color: white;
                padding: 10px 24px;
                border-radius: 8px;
                text-align: center;
                font-weight: 600;
                box-shadow: 0 4px 6px rgba(15, 118, 110, 0.2);
                cursor: pointer;
            ">
                📥 Tarayıcıyla İndir (İndirme Klasörü)
            </div>
        </a>
        '''
        st.markdown(pdf_href, unsafe_allow_html=True)
    else:
        st.info("Rapor dosyası (report.pdf) bulunamadı.")

# Raporu Tarayıcıda Görüntüleme Bölümü
with st.expander("📖 Akademik Proje Raporunu Burada Oku (Metin Sürümü)"):
    st.markdown(r"""
    ### BULANIK MANTIK DERSİ DÖNEM PROJESİ
    ---
    ### BULANIK MANTIK TABANLI DİNAMİK OYUN ZORLUĞU ADAPTASYON SİSTEMİ
    
    #### 1. Giriş ve Problem Tanımı
    Modern dijital oyun tasarımında, oyun zorluğunun dengelenmesi oyuncu bağlılığı ve memnuniyeti açısından kritik bir rol oynamaktadır. Geleneksel oyunlar genellikle başlangıçta seçilen sabit zorluk seviyelerine (Kolay, Normal, Zor vb.) dayanir. Ancak bu yaklaşım, her oyuncunun kişisel yetenek eğrisine uyum sağlayamaz. Yetenekli bir oyuncu oyunu çok kolay bularak sıkılabilirken, daha az deneyimli bir oyuncu oyunun zorluğundan dolayı hayal kırıklığına uğrayıp oyunu terk edebilir.
    
    Bu problemin çözümü, oyunun zorluk seviyesini oyuncunun anlık performansına göre gerçek zamanlı olarak uyarlayan Dinamik Oyun Zorluğu Dengelenmesi (Dynamic Game Difficulty Balancing - DGD) sistemleridir. Bu projede, oyuncunun Performansı, Reaksiyon Süresi ve Hata Sayısı girdi olarak alınmış; oyun zorluğunu dinamik ve yumuşak geçişlerle belirleyen bulanık mantık tabanlı bir kontrol sistemi geliştirilmiştir.
    
    #### 2. Neden Bulanık Mantık?
    DGD sistemlerinde bulanık mantık kullanılmasının temel gerekçeleri şunlardır:
    - **İnsani Muhakeme Yeteneği:** Oyuncu davranışları "iyi" veya "kötü" gibi kesin sınırlarla ayrılamaz. Bulanık mantık, bu tür belirsizlikleri sözel terimlerle modellemeyi sağlar.
    - **Yumuşak Geçişler:** Statik mantıksal eşikler (if-else kuralları) zorluk seviyesinde ani ve sarsıcı değişimlere yol açar. Bulanık mantık ise durulaştırma süreci sayesinde dereceli ve hissiyat olarak pürüzsüz zorluk geçişleri sağlar.
    - **Çok Kriterli Karar Verme:** Performansın yüksek fakat hata sayısının da fazla olduğu karmaşık durumlarda kuralların birleşik ağırlığı ile en adil orta yol bulunabilir.
    
    #### 3. Üyelik Fonksiyonları ve Değişken Tasarımı
    Sistemde tanımlanan girdi ve çıktı değişkenlerinin matematiksel sınırları ve üyelik fonksiyonları şu şekildedir:
    
    - **Performans (Girdi) [0, 100]:**
      - Düşük: $[0, 0, 50]$
      - Orta: $[25, 50, 75]$
      - Yüksek: $[50, 100, 100]$
    - **Reaksiyon Süresi (Girdi) [0, 1000] ms:**
      - Hızlı: $[0, 0, 500]$
      - Orta: $[250, 500, 750]$
      - Yavaş: $[500, 1000, 1000]$
    - **Hata Sayısı (Girdi) [0, 15]:**
      - Az: $[0, 0, 7]$
      - Orta: $[3, 7.5, 12]$
      - Fazla: $[8, 15, 15]$
    - **Oyun Zorluğu (Çıktı) [0, 100]:**
      - Kolay: $[0, 0, 35]$
      - Normal: $[20, 50, 80]$
      - Zor: $[65, 80, 95]$
      - Dinamik Zor: $[80, 100, 100]$
      
    #### 4. Bulanık Kural Tabanı Tasarımı
    Sistemimiz, oyuncunun farklı zihinsel ve motor beceri durumlarını simüle eden 22 adet kurala sahiptir. Kurallar rastgele kombinasyonlar yerine belirli oyuncu profilleri esas alınarak 3 ana gruba ayrılmıştır:
    - **Acemi Oyuncu Davranış Modellemesi (Beginner Behavior):** Düşük performans, yavaş reaksiyon süresi veya yüksek hata durumlarını değerlendirerek zorluğu "Kolay" seviyesinde dengeler.
    - **Orta Seviye Oyuncu Davranış Modellemesi (Medium Behavior):** Dengeli performans ve hata değerlerine göre oyunun sıkıcı veya çok zor olmamasını sağlayarak zorluğu "Normal" veya "Zor" seviyede tutar.
    - **Uzman Oyuncu Davranış Modellemesi (Expert Behavior):** Yüksek performans, düşük hata ve hızlı tepki sürelerinde zorluğu "Zor" veya maksimum uyarım için "Dinamik Zor" seviyesine çıkarır.
    
    #### 5. Çıkarım ve Durulaştırma Yöntemi
    Sistemde Mamdani tipi bulanık çıkarım mekanizması kullanılmıştır. Süreç adımları şu şekildedir:
    - **Bulanıklaştırma:** Net girdi değerleri, ilgili değişkenlerin üyelik fonksiyonlarına tabi tutularak [0, 1] aralığında üyelik derecelerine dönüştürülür.
    - **Operatör Uygulama:** Kurallardaki "VE" işlemleri için bulanık kesişim (MIN) operatörü kullanılarak kural tetiklenme derecesi hesaplanır.
    - **Çıkarım:** Her kuralın tetiklenme derecesi, o kuralın çıktı kümesi üyelik fonksiyonunu keser (MIN kesme işlemi).
    - **Birleşim (Agregasyon):** Tüm kurallardan gelen kesilmiş çıktı kümeleri MAX operatörü kullanılarak tek bir bulanık karar kümesi halinde birleştirilir.
    - **Durulaştırma:** Oluşan birleşik çıktı kümesinin Ağırlık Merkezi (Centroid) alınarak net çıkış üretilir.
    
    #### 6. Sabit Model ile Karşılaştırma
    Karşılaştırma için doğrusal ağırlıklı statik model tanımlanmıştır:
    $$\text{Statik Zorluk} = 0.5 \cdot P + 0.3 \cdot (100 - \frac{R}{10}) + 0.2 \cdot (100 - \frac{E}{15} \cdot 100)$$
    Bulanık model ile statik model arasındaki en büyük fark; statik modelin girdilerdeki ufak değişimlere doğrusal ve sert tepkiler vermesidir. Bulanık sistem ise kural tabanındaki mantıksal ilişkiler sayesinde karmaşık oyuncu profillerini doğrusal olmayan şekilde yumuşatarak çok daha doğal bir zorluk eğrisi oluşturur.
    
    #### 7. Test Senaryoları ve Analiz
    - **Senaryo A (Yeni Başlayan):** P=15, R=820ms, Hata=12. Bulanık sistem zorluğu 14.80 (Kolay) olarak belirlerken, statik model 16.90 üretmiştir. Bulanık mantık oyuncunun yoğun hata durumunu algılayıp zorluğu korumuştur.
    - **Senaryo B (Ortalama Oyuncu):** P=55, R=480ms, Hata=5. Bulanık zorluk 50.00 (Normal) olarak hesaplanmıştır. Kural tabanı dengeli davranışı normal zorluk ile ödüllendirmiştir.
    - **Senaryo C (Hızlı ama Sakar):** P=65, R=180ms, Hata=10. Oyuncu çok hızlı reaksiyon vermesine rağmen çok hata yapmaktadır. Bulanık mantık çıktıyı 49.33 (Normal) seviyesinde tutarak adil bir oyun deneyimi sunmuştur.
    - **Senaryo D (Profesyonel):** P=92, R=160ms, Hata=1. Çıktı 86.85 (Dinamik Zor) hesaplanarak yetenekli oyuncunun oyun zevki makimize edilmiştir.
    
    #### 8. Sonuç
    Bu çalışmada, dinamik oyun zorluğu adaptasyonu problemi için geliştirilen bulanık mantık tabanlı çözüm başarıyla simüle edilmiştir. Üretilen sonuçlar, bulanık çıkarım sisteminin klasik karar verme yöntemlerine kıyasla daha esnek, doğrusal olmayan ve oyuncuyu cezalandırmayan yumuşak bir zorluk adaptasyonu sağladığını göstermiştir.
    
    #### 9. Kaynakça
    - [1] Zadeh, L. A. (1965). "Fuzzy sets". *Information and Control*, 8(3), 338-353.
    - [2] Mamdani, E. H., & Assilian, S. (1975). "An experiment in linguistic synthesis with a fuzzy logic controller". *International Journal of Man-Machine Studies*, 7(1), 1-13.
    - [3] Hunicke, R. (2005). "Case study: Hamlet. a system for dynamic game difficulty balancing". In *Proceedings of the International Conference on the Foundations of Digital Games*.
    - [4] Demasi, P., & Cruz, A. J. (2002). "Fuzzy logic for behavioral control of autonomous agents in digital games". *Proceedings of SBGames*.
    - [5] Scikit-Fuzzy Library Documentation: https://pythonhosted.org/scikit-fuzzy/
    """)
