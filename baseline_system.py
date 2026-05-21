import numpy as np

class StaticDifficultySystem:
    """
    Sabit (Statik) Oyun Zorluğu Hesaplama Modeli.
    Bulanık mantık sistemi ile karşılaştırma yapılması için doğrusal ağırlıklandırma yöntemi kullanır.
    """
    @staticmethod
    def calculate(perf_val, react_val, error_val):
        # 1. Girdilerin normalize edilmesi (0 - 100 aralığına çekilmesi)
        # Performans zaten [0, 100] aralığında. Yüksek performans zorluğu arttırmalıdır.
        p_norm = perf_val
        
        # Reaksiyon Süresi [0, 1000] ms aralığında.
        # Düşük reaksiyon süresi hızlı oyuncu demektir ve zorluğu arttırmalıdır.
        r_norm = 100.0 - (react_val / 10.0)
        
        # Hata Sayısı [0, 15] aralığında.
        # Az hata yapan oyuncu başarılıdır ve zorluğu arttırmalıdır.
        e_norm = 100.0 - (error_val / 15.0 * 100.0)
        
        # 2. Ağırlıklı toplama (Linear Weighted Sum)
        # Ağırlıklar: Performans %50, Reaksiyon Hızı %30, Hata Kontrolü %20
        static_diff = 0.5 * p_norm + 0.3 * r_norm + 0.2 * e_norm
        
        # Sınırlandırma [0, 100]
        static_diff = float(np.clip(static_diff, 0.0, 100.0))
        
        # 3. Sözel Sınıflandırma
        if static_diff < 35:
            verbal_diff = "Kolay"
        elif static_diff < 65:
            verbal_diff = "Normal"
        elif static_diff < 80:
            verbal_diff = "Zor"
        else:
            verbal_diff = "Dinamik Zor"
            
        return static_diff, verbal_diff
