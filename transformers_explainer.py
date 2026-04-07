def explain_transformers():
    print("\n" + "="*50)
    print("TRANSFORMERS MİMARİSİ NEDİR?")
    print("="*50)
    print("Transformers, bugün bildiğimiz GPT, BERT, Claude gibi tüm LLM'lerin")
    print("ana yapısıdır. 2017'de yayınlanan 'Attention Is All You Need' makalesiyle")
    print("hayatımıza girdi.")
    
    pipeline = [
        "1. Giriş Metni (Input Text)",
        "2. Tokenizer (Metni parçalara bölme)",
        "3. Embedding (Sayısal vektörlere dönüştürme)",
        "4. Positional Encoding (Kelimelerin sırasını modele öğretme)",
        "5. Multi-Head Attention (Birçok farklı açıdan kelime ilişkilerini görme)",
        "6. Feed Forward (Bilgiyi pekiştirme ve işleme)",
        "7. Softmax (Bir sonraki en olası kelimeyi tahmin etme)"
    ]

    print("\nMetin Modeli Nasıl Gezer?")
    for i, step in enumerate(pipeline):
        print(f"{'  ' * i}↓ {step}")

    print("\nÖnemli Nokta: Eskiden modeller kelimeleri sırayla (RNN/LSTM) işlerdi.")
    print("Transformers ise cümlenin tamamına aynı anda (Paralel) bakar.")
    print("Bu, devasa modellerin eğitilmesini hızlandıran ana sebeptir.")

if __name__ == "__main__":
    explain_transformers()
