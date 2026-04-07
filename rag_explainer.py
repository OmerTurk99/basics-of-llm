def explain_rag():
    print("\n" + "="*50)
    print("RAG (RETRIEVAL-AUGMENTED GENERATION) NEDİR?")
    print("="*50)
    print("Modelin bildiği bilgileri, bir 'Kütüphane' ile")
    print("destekleme yöntemidir.")
    
    print("\nSenaryo: 'Bugün şirketimizde ne yemeği var?'")
    
    print("\n1. RAG'sız (Sadece modelin zihni):")
    print("Model: 'Üzgünüm, şirket menünüzü bilmiyorum.'")
    
    print("\n2. RAG ile (Süreç):")
    print("--- Bir PDF dosyasında 'Yemek Listesi' var ---")
    print("A. Kullanıcı sorar: 'Bugün ne yemeği var?'")
    print("B. Sistem PDF'i tarar: 'Köfte ve Pilav' bilgisini bulur.")
    print("C. Modele şunu söyler: 'Cevap BİLGİ'de var: [KÖFTE].'")
    print("D. Model cevap verir: 'Bugün menüde Köfte ve Pilav var.'")
    
    print("\nNeden RAG?")
    print("- Modeli tekrar eğitmek (Fine-tuning) çok pahalıdır.")
    print("- RAG ile modelleri anlık bilgilerle besleyebiliriz.")
    print("- Halüsinasyonu en aza indirir.")

if __name__ == "__main__":
    explain_rag()
