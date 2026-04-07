def explain_rlhf():
    print("\n" + "="*50)
    print("RLHF (İNSAN GERİ BİLDİRİMİYLE PEKİŞTİRMELİ ÖĞRENME) NEDİR?")
    print("="*50)
    print("Modelin 'insan gibi' konuşmasını, yardımsever ve")
    print("zararsız olmasını sağlayan son aşama eğitimidir.")
    
    print("\nAdım 1: Örnekleme")
    print("Soru: 'Nasıl bir bilgisayar almalıyım?'")
    print("Cevap A: 'Pahalı bir tane al.'")
    print("Cevap B: 'Kullanım amacınıza göre (oyun, iş) bütçenize'")
    print("          en uygun olanı seçmelisiniz.'")
    
    print("\nAdım 2: İnsan Oylaması")
    print("--- İnsanlar B cevabına 'Aferin' der. ---")
    
    print("\nAdım 3: Ödül Modeli")
    print("Model, B gibi cevaplar verdiğinde 'Puan' alır.")
    print("A gibi cevaplar verdiğinde 'Ceza' alır.")
    
    print("\nSonuç:")
    print("Model artık sadece kelimeleri tahmin etmez,")
    print("aynı zamanda 'İyi bir cevap' vermeye odaklanır.")

if __name__ == "__main__":
    explain_rlhf()
