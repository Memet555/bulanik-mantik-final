import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend safe for Streamlit
import matplotlib.pyplot as plt
from skfuzzy.control.visualization import FuzzyVariableVisualizer

class FuzzyDifficultySystem:
    def __init__(self):
        # 1. Girdi ve Çıktı Evrensel Kümelerinin Tanımlanması (Inputs & Output Universes)
        # Performans: 0 - 100
        self.performance = ctrl.Antecedent(np.arange(0, 101, 1), 'Performans')
        # Reaksiyon Süresi: 0 - 1000 ms
        self.reaction_time = ctrl.Antecedent(np.arange(0, 1001, 1), 'Reaksiyon Süresi (ms)')
        # Hata Sayısı: 0 - 15
        self.error_count = ctrl.Antecedent(np.arange(0, 16, 1), 'Hata Sayısı')
        # Çıktı: Oyun Zorluğu (0 - 100)
        self.difficulty = ctrl.Consequent(np.arange(0, 101, 1), 'Oyun Zorluğu')

        # 2. Üyelik Fonksiyonlarının Tanımlanması (Membership Functions)
        # Performans Üyelik Fonksiyonları (Düşük, Orta, Yüksek)
        self.performance['Düşük'] = fuzz.trimf(self.performance.universe, [0, 0, 50])
        self.performance['Orta'] = fuzz.trimf(self.performance.universe, [25, 50, 75])
        self.performance['Yüksek'] = fuzz.trimf(self.performance.universe, [50, 100, 100])

        # Reaksiyon Süresi Üyelik Fonksiyonları (Hızlı, Orta, Yavaş)
        self.reaction_time['Hızlı'] = fuzz.trimf(self.reaction_time.universe, [0, 0, 500])
        self.reaction_time['Orta'] = fuzz.trimf(self.reaction_time.universe, [250, 500, 750])
        self.reaction_time['Yavaş'] = fuzz.trimf(self.reaction_time.universe, [500, 1000, 1000])

        # Hata Sayısı Üyelik Fonksiyonları (Az, Orta, Fazla) - AKADEMİK GÜNCELLEME
        self.error_count['Az'] = fuzz.trimf(self.error_count.universe, [0, 0, 7])
        self.error_count['Orta'] = fuzz.trimf(self.error_count.universe, [3, 7.5, 12])
        self.error_count['Fazla'] = fuzz.trimf(self.error_count.universe, [8, 15, 15])

        # Oyun Zorluğu Çıktı Üyelik Fonksiyonları (Kolay, Normal, Zor, Dinamik Zor)
        self.difficulty['Kolay'] = fuzz.trimf(self.difficulty.universe, [0, 0, 35])
        self.difficulty['Normal'] = fuzz.trimf(self.difficulty.universe, [20, 50, 80])
        self.difficulty['Zor'] = fuzz.trimf(self.difficulty.universe, [65, 80, 95])
        self.difficulty['Dinamik Zor'] = fuzz.trimf(self.difficulty.universe, [80, 100, 100])

        # 3. Bulanık Kural Tabanı (22 Benzersiz ve Mantıksal Kural)
        # Format: (Performans, Reaksiyon Süresi, Hata Sayısı, Çıktı Zorluğu, Türkçe Açıklama)
        self.rules_definitions = [
            # --- ACEMİ OYUNCU MODELLEMESİ (Beginner Behavior) ---
            ("Düşük", None, "Fazla", "Kolay", "Eğer Performans Düşük ve Hata Sayısı Fazla ise Zorluk Kolay olur."),
            ("Düşük", "Yavaş", None, "Kolay", "Eğer Performans Düşük ve Reaksiyon Süresi Yavaş ise Zorluk Kolay olur."),
            (None, "Yavaş", "Fazla", "Kolay", "Eğer Reaksiyon Süresi Yavaş ve Hata Sayısı Fazla ise Zorluk Kolay olur."),
            ("Düşük", "Orta", "Orta", "Kolay", "Eğer Performans Düşük, Reaksiyon Süresi Orta ve Hata Sayısı Orta ise Zorluk Kolay olur."),
            ("Orta", "Yavaş", "Fazla", "Kolay", "Eğer Performans Orta, Reaksiyon Süresi Yavaş ve Hata Sayısı Fazla ise Zorluk Kolay olur."),
            ("Düşük", "Hızlı", "Fazla", "Kolay", "Eğer Performans Düşük, Reaksiyon Süresi Hızlı ve Hata Sayısı Fazla ise Zorluk Kolay olur."),

            # --- ORTA SEVİYE OYUNCU MODELLEMESİ (Medium Behavior) ---
            ("Düşük", "Hızlı", "Az", "Normal", "Eğer Performans Düşük, Reaksiyon Süresi Hızlı ve Hata Sayısı Az ise Zorluk Normal olur."),
            ("Orta", "Orta", "Orta", "Normal", "Eğer Performans Orta, Reaksiyon Süresi Orta ve Hata Sayısı Orta ise Zorluk Normal olur."),
            ("Yüksek", "Yavaş", "Fazla", "Normal", "Eğer Performans Yüksek, Reaksiyon Süresi Yavaş ve Hata Sayısı Fazla ise Zorluk Normal olur."),
            ("Orta", "Yavaş", "Az", "Normal", "Eğer Performans Orta, Reaksiyon Süresi Yavaş ve Hata Sayısı Az ise Zorluk Normal olur."),
            ("Orta", "Orta", "Fazla", "Normal", "Eğer Performans Orta, Reaksiyon Süresi Orta ve Hata Sayısı Fazla ise Zorluk Normal olur."),
            ("Yüksek", "Yavaş", "Orta", "Normal", "Eğer Performans Yüksek, Reaksiyon Süresi Yavaş ve Hata Sayısı Orta ise Zorluk Normal olur."),
            ("Orta", "Hızlı", "Fazla", "Normal", "Eğer Performans Orta, Reaksiyon Süresi Hızlı ve Hata Sayısı Fazla ise Zorluk Normal olur."),
            ("Orta", "Orta", "Az", "Zor", "Eğer Performans Orta, Reaksiyon Süresi Orta ve Hata Sayısı Az ise Zorluk Zor olur."),

            # --- UZMAN OYUNCU MODELLEMESİ (Expert Behavior) ---
            ("Orta", "Hızlı", "Az", "Zor", "Eğer Performans Orta, Reaksiyon Süresi Hızlı ve Hata Sayısı Az ise Zorluk Zor olur."),
            ("Orta", "Hızlı", "Orta", "Zor", "Eğer Performans Orta, Reaksiyon Süresi Hızlı ve Hata Sayısı Orta ise Zorluk Zor olur."),
            ("Yüksek", "Orta", "Orta", "Zor", "Eğer Performans Yüksek, Reaksiyon Süresi Orta ve Hata Sayısı Orta ise Zorluk Zor olur."),
            ("Yüksek", "Yavaş", "Az", "Zor", "Eğer Performans Yüksek, Reaksiyon Süresi Yavaş ve Hata Sayısı Az ise Zorluk Zor olur."),
            ("Yüksek", "Orta", "Az", "Zor", "Eğer Performans Yüksek, Reaksiyon Süresi Orta ve Hata Sayısı Az ise Zorluk Zor olur."),
            ("Yüksek", "Hızlı", "Fazla", "Zor", "Eğer Performans Yüksek, Reaksiyon Süresi Hızlı ve Hata Sayısı Fazla ise Zorluk Zor olur."),
            ("Yüksek", "Hızlı", "Az", "Dinamik Zor", "Eğer Performans Yüksek, Reaksiyon Süresi Hızlı ve Hata Sayısı Az ise Zorluk Dinamik Zor olur."),
            ("Yüksek", "Hızlı", "Orta", "Dinamik Zor", "Eğer Performans Yüksek, Reaksiyon Süresi Hızlı ve Hata Sayısı Orta ise Zorluk Dinamik Zor olur.")
        ]

        # scikit-fuzzy Kural Nesnelerinin Oluşturulması (Wildcard Desteği ile)
        self.sk_rules = []
        for p_term, r_term, e_term, out_term, _ in self.rules_definitions:
            antecedent = None
            if p_term is not None:
                antecedent = self.performance[p_term]
            if r_term is not None:
                if antecedent is None:
                    antecedent = self.reaction_time[r_term]
                else:
                    antecedent = antecedent & self.reaction_time[r_term]
            if e_term is not None:
                if antecedent is None:
                    antecedent = self.error_count[e_term]
                else:
                    antecedent = antecedent & self.error_count[e_term]
                    
            self.sk_rules.append(ctrl.Rule(antecedent, self.difficulty[out_term]))

        # Bulanık Çıkarım Kontrol Sistemi
        self.difficulty_ctrl = ctrl.ControlSystem(self.sk_rules)
        self.difficulty_sim = ctrl.ControlSystemSimulation(self.difficulty_ctrl)

        # Renk Paleti (Arayüz Uyumu İçin Premium Renkler)
        self.colors_map = {
            'Düşük': '#e74c3c',       # Kırmızı
            'Orta': '#f39c12',        # Turuncu
            'Yüksek': '#2ecc71',      # Yeşil
            'Hızlı': '#2ecc71',       # Yeşil
            'Yavaş': '#e74c3c',       # Kırmızı
            'Az': '#2ecc71',          # Yeşil
            'Fazla': '#e74c3c',       # Kırmızı
            'Kolay': '#2ecc71',       # Yeşil
            'Normal': '#3498db',      # Mavi
            'Zor': '#e67e22',         # Koyu Turuncu
            'Dinamik Zor': '#9b59b6'  # Mor
        }

    def calculate(self, perf_val, react_val, error_val):
        """
        Girdileri alır, çıkarım yapar ve net çıktı ile tetiklenen kuralları döner.
        """
        # Girdileri simülasyona yükleme
        self.difficulty_sim.input['Performans'] = perf_val
        self.difficulty_sim.input['Reaksiyon Süresi (ms)'] = react_val
        self.difficulty_sim.input['Hata Sayısı'] = error_val

        # Hesaplama
        self.difficulty_sim.compute()
        output_val = self.difficulty_sim.output['Oyun Zorluğu']

        # Her bir girdi kümesi için üyelik derecelerinin hesaplanması (Maths Interpolation)
        mu_p = {
            "Düşük": fuzz.interp_membership(self.performance.universe, self.performance['Düşük'].mf, perf_val),
            "Orta": fuzz.interp_membership(self.performance.universe, self.performance['Orta'].mf, perf_val),
            "Yüksek": fuzz.interp_membership(self.performance.universe, self.performance['Yüksek'].mf, perf_val)
        }
        mu_r = {
            "Hızlı": fuzz.interp_membership(self.reaction_time.universe, self.reaction_time['Hızlı'].mf, react_val),
            "Orta": fuzz.interp_membership(self.reaction_time.universe, self.reaction_time['Orta'].mf, react_val),
            "Yavaş": fuzz.interp_membership(self.reaction_time.universe, self.reaction_time['Yavaş'].mf, react_val)
        }
        mu_e = {
            "Az": fuzz.interp_membership(self.error_count.universe, self.error_count['Az'].mf, error_val),
            "Orta": fuzz.interp_membership(self.error_count.universe, self.error_count['Orta'].mf, error_val),
            "Fazla": fuzz.interp_membership(self.error_count.universe, self.error_count['Fazla'].mf, error_val)
        }

        # Tetiklenen kuralları ve ağırlıklarını hesaplama (Mamdani AND -> MIN, Wildcard Duyarlı)
        fired_rules = []
        for idx, (p_term, r_term, e_term, out_term, text) in enumerate(self.rules_definitions):
            strength_terms = []
            if p_term is not None:
                strength_terms.append(mu_p[p_term])
            if r_term is not None:
                strength_terms.append(mu_r[r_term])
            if e_term is not None:
                strength_terms.append(mu_e[e_term])
                
            strength = min(strength_terms) if strength_terms else 0.0
            if strength > 0:
                # Kural grubunu indeksine göre sınıflandırma
                if idx < 6:
                    group = "Acemi Oyuncu Modellemesi (Beginner)"
                elif idx < 14:
                    group = "Orta Seviye Oyuncu Modellemesi (Medium)"
                else:
                    group = "Uzman Oyuncu Modellemesi (Expert)"
                    
                fired_rules.append({
                    "text": text,
                    "strength": strength,
                    "performance_term": p_term,
                    "reaction_term": r_term,
                    "error_term": e_term,
                    "output_term": out_term,
                    "group": group
                })
        
        # Ağırlığa göre azalan sırada sıralama
        fired_rules = sorted(fired_rules, key=lambda x: x['strength'], reverse=True)

        # Çıktı zorluk değerinin sözel sınıflandırması
        mu_out = {
            "Kolay": fuzz.interp_membership(self.difficulty.universe, self.difficulty['Kolay'].mf, output_val),
            "Normal": fuzz.interp_membership(self.difficulty.universe, self.difficulty['Normal'].mf, output_val),
            "Zor": fuzz.interp_membership(self.difficulty.universe, self.difficulty['Zor'].mf, output_val),
            "Dinamik Zor": fuzz.interp_membership(self.difficulty.universe, self.difficulty['Dinamik Zor'].mf, output_val)
        }
        verbal_diff = max(mu_out, key=mu_out.get)

        return output_val, verbal_diff, fired_rules, mu_p, mu_r, mu_e, mu_out

    def plot_input_variable(self, var, current_value, title):
        """
        Bir girdi değişkeninin üyelik fonksiyonlarını, o anki değerini ve kesişim noktalarını çizer.
        """
        fig, ax = plt.subplots(figsize=(6, 3))
        
        for label, term in var.terms.items():
            color = self.colors_map.get(label, '#3498db')
            ax.plot(var.universe, term.mf, label=label, linewidth=2, color=color)
            
            # Kesişim Noktasının Hesaplanması ve Gösterilmesi (Highlight)
            mu_val = fuzz.interp_membership(var.universe, term.mf, current_value)
            if mu_val > 0:
                ax.scatter(current_value, mu_val, color=color, s=55, zorder=5, edgecolors='black')
                ax.annotate(f"μ={mu_val:.2f}", (current_value, mu_val), textcoords="offset points", 
                            xytext=(8,3), ha='left', fontsize=8, color=color, weight='bold')
            
        # Mevcut net değeri dikey çizgiyle gösterme
        ax.axvline(x=current_value, color='#2c3e50', linestyle='--', linewidth=1.5,
                   label=f'Mevcut Değer: {current_value}')
        
        ax.set_title(title, fontsize=10, fontweight='bold', color='#2c3e50')
        ax.set_xlabel(var.label, fontsize=8)
        ax.set_ylabel('Üyelik Derecesi (μ)', fontsize=8)
        ax.legend(fontsize=8, loc='upper right')
        ax.grid(True, linestyle=':', alpha=0.5)
        ax.set_ylim(-0.05, 1.05)
        plt.tight_layout()
        return fig

    def plot_output_variable(self):
        """
        Oyun Zorluğu çıktı kümesini, kurallardan gelen aktif gölgelenmiş alanları
        ve durulaştırılmış net centroid değerini çizer.
        """
        # scikit-fuzzy visualizer'ını doğrudan çağırarak hata payını sıfırlıyoruz.
        fig, ax = FuzzyVariableVisualizer(self.difficulty).view(sim=self.difficulty_sim)
        
        # Grafiğin görselleştirmesini özelleştirip Türkçeleştiriyoruz.
        ax.set_title('Bulanık Zorluk Çıktı Kümesi ve Durulaştırma (Ağırlık Merkezi)', fontsize=11, fontweight='bold', color='#2c3e50')
        ax.set_xlabel('Oyun Zorluğu (0 - 100)', fontsize=9)
        ax.set_ylabel('Üyelik Derecesi (μ)', fontsize=9)
        
        # Grid ve yerleşim ayarları
        ax.grid(True, linestyle=':', alpha=0.5)
        ax.set_ylim(-0.05, 1.05)
        
        # Legend başlıklarını düzenleme
        handles, labels = ax.get_legend_handles_labels()
        # Her bir etiketi güzelleştirme
        new_labels = []
        for label in labels:
            if label == 'Kolay':
                new_labels.append('Kolay Ü.F.')
            elif label == 'Normal':
                new_labels.append('Normal Ü.F.')
            elif label == 'Zor':
                new_labels.append('Zor Ü.F.')
            elif label == 'Dinamik Zor':
                new_labels.append('Dinamik Zor Ü.F.')
            elif label == 'crisp value':
                # Durulaştırılmış değeri okuyoruz
                val = self.difficulty_sim.output['Oyun Zorluğu']
                new_labels.append(f'Ağırlık Merkezi (Centroid): {val:.2f}')
            else:
                new_labels.append(label)
                
        ax.legend(handles, new_labels, fontsize=8, loc='upper left')
        plt.tight_layout()
        return fig
