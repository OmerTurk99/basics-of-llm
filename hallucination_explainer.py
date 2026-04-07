import random

def explain_hallucination():
    print("\n" + "="*50)
    print("HALLUCINATION (HALÜSİNASYON) NEDİR?")
    print("="*50)
    print("Model aslında bir 'bilgi deposu' değil, bir")
    print("'istatistiksel kelime tahmin motoru'dur.")
    print("Olasılıklara göre cevap verirken yanlış bilgiyi")
    print("çok emin bir şekilde söyleyebilir.")

    question = "İstanbul'un ilk uçan otobüsü ne zaman hizmete girdi?"
    
    # Gerçekte yok, ama model olasılıklara göre uydurabilir.
    options = [
        "Henüz böyle bir şey yok (Doğru)",
        "2023 yılında Kadıköy'de başladı (Yanlış - Halüsinasyon)",
        "Gelecek yıl Taksim Meydanı'nda olacak (Uydurma)"
    ]
    
    print(f"\nSoru: {question}")
    print("Model olasılıkları hesaplıyor...")
    
    for i, opt in enumerate(options):
        prob = random.uniform(20, 40)
        print(f"Olasılık %{prob:.2f}: {opt}")
    
    print("\n--- ÖNEMLİ ---")
    print("Model yanlış seçeneği seçebilir çünkü cümle yapısı")
    print("çok mantıklı ve kulağa doğru geliyor.")
    print("Bunu önlemek için 'Temperature' (Sıcaklık) ayarları ve")
    print("'RAG' (Dış veri bağlama) yöntemleri kullanılır.")

if __name__ == "__main__":
    explain_hallucination()
