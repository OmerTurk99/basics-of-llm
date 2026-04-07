def explain_prompt_engineering():
    print("\n" + "="*50)
    print("PROMPT ENGINEERING (İSTEMİ MÜHENDİSLİĞİ) NEDİR?")
    print("="*50)
    print("Modelden en iyi cevabı almak için doğru")
    print("soruyu sorma sanatıdır.")
    
    methods = [
        "1. Zero-shot: Hiç örnek vermeden soruyu sorma.",
        "   Örn: 'Bunu Fransızca'ya çevir: Merhaba.'",
        
        "2. Few-shot: Birkaç örnek vererek tarzı öğretme.",
        "   Örn: 'Kedi -> Miyav, Köpek -> Hav, Kuş -> ?'",
        
        "3. Chain of Thought (Düşünce Zinciri):",
        "   Örn: 'Adım adım düşün: 23+45=? İlk önce birler basamağı...'",
        
        "4. Role Prompting (Rol Verme):",
        "   Örn: 'Sen bir kıdemli yazılım mimarısın. Bu kodu incele...'"
    ]

    print("\nPopüler Teknikler:")
    for m in methods:
        print(f"\n{m}")

    print("\nNeden Önemli?")
    print("Modele 'Bana yardım et' demek yerine 'Sen bir")
    print("kitap editörüsün, bu paragraftaki akıcılığı kontrol et'")
    print("demek çok daha kaliteli bir sonuç verir.")

if __name__ == "__main__":
    explain_prompt_engineering()
