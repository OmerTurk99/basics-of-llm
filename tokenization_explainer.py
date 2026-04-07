from transformers import AutoTokenizer

# 1. TOKENIZER YÜKLEME
# GPT-2'nin kullandığı tokenizer'ı örnek olarak alıyoruz.
# Tokenizer, metni modelin anlayabileceği "token" adı verilen parçalara böler.
print("Tokenizer yükleniyor...")
tokenizer = AutoTokenizer.from_pretrained("gpt2")

def explain_tokenization():
    print("\n" + "="*50)
    print("TOKENIZATION (TOKENLAŞTIRMA) NEDİR?")
    print("="*50)
    print("Bilgisayarlar metni doğrudan okuyamaz. Önce metni küçük parçalara")
    print("(kelimeler, ekler veya karakterler) bölmemiz gerekir. Bu parçalara 'Token' denir.")
    
    # Örnek cümleler
    text_tr = "Yapay zeka teknolojileri hızla gelişiyor."
    text_en = "Tokenization is the first step of NLP."
    
    def show_tokens(text, label):
        print(f"\n--- {label} ---")
        print(f"Orijinal Metin: {text}")
        
        # Metni tokenlara bölme
        tokens = tokenizer.tokenize(text)
        print(f"Tokenlar: {tokens}")
        
        # Tokenları sayısal ID'lere dönüştürme
        ids = tokenizer.convert_tokens_to_ids(tokens)
        print(f"Sayısal ID'ler: {ids}")
        
        print(f"Toplam Token Sayısı: {len(tokens)}")

    show_tokens(text_tr, "TÜRKÇE ÖRNEK")
    show_tokens(text_en, "İNGİLİZCE ÖRNEK")

    print("\n" + "-"*30)
    print("NEDEN KELİME KELİME BÖLMÜYORUZ?")
    print("-"*30)
    print("Eğer sadece tam kelimeleri kullansaydık, 'koşuyor', 'koştu', 'koşacak'")
    print("gibi her kelime türevi için ayrı bir kayıt tutmamız gerekirdi.")
    print("Modern LLM'ler 'Sub-word' (Kelime Altı) tokenlaştırma kullanır.")
    
    # Örnek: Karmaşık bir kelime
    complex_word = "muvaffakiyet" # Başarı
    tokens_complex = tokenizer.tokenize(complex_word)
    print(f"\n'{complex_word}' kelimesinin parçalanışı: {tokens_complex}")
    print("Gördüğünüz gibi, model bilmediği kelimeleri anlamlı parçalara bölerek anlar.")

    print("\n" + "="*50)
    print("SIRALAMA ŞÖYLEDİR:")
    print("1. Metin -> 2. Tokenlar -> 3. Sayısal ID'ler -> 4. Embedding (Vektör)")
    print("="*50)

if __name__ == "__main__":
    explain_tokenization()
