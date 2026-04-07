import random

def explain_sampling():
    print("\n" + "="*50)
    print("TEMPERATURE & TOP-P (YARATICILIK AYARLARI) NEDİR?")
    print("="*50)
    print("Model bir sonraki kelimeyi seçerken ne kadar 'risk'")
    print("alacağını bu ayarlarla belirler.")
    
    words = ["Güneş", "Kedi", "Dün", "Belki"]
    probs = [0.70, 0.15, 0.10, 0.05]
    
    print(f"\nSonraki kelime adayları ve olasılıkları:")
    for w, p in zip(words, probs):
        print(f"'{w}': %{p*100:.0f}")

    print("\n1. Düşük Temperature (0.1 - 0.3):")
    print("--- Güvenli Oynar ---")
    print("Her zaman en yüksek olasılıklı olanı (%70 olan 'Güneş') seçer.")
    print("Uygulama: Bilgi verici cevaplar, kod yazma.")

    print("\n2. Yüksek Temperature (0.7 - 1.2):")
    print("--- Risk Alır / Yaratıcıdır ---")
    print("Düşük olasılıklı olanları da ('Belki' gibi) seçebilir.")
    print("Uygulama: Kitap yazma, şiir yazma, beyin fırtınası.")

    print("\n3. Top-p (Nucleus Sampling):")
    print("Sadece kümülatif olasılığı 'p' değerini geçene kadar")
    print("en üstteki kelimeleri dikkate alır.")
    print("Örn: Top-p 0.90 ise, toplamı %90 eden ilk 3 kelimeye bakar,")
    print("sonuncuyu (%5) tamamen eler.")

if __name__ == "__main__":
    explain_sampling()
