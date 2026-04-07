from transformers import AutoTokenizer

def explain_context_window():
    print("\n" + "="*50)
    print("CONTEXT WINDOW (BAĞLAM PENCERESİ) NEDİR?")
    print("="*50)
    print("Modelin tek bir seferde okuyup işleyebileceği")
    print("maksimum token sayısına denir.")
    
    # Bir tokenizer alalım
    tokenizer = AutoTokenizer.from_pretrained("gpt2")
    
    # Küçük bir limit belirleyelim (Temsili olarak 10 token olsun)
    LIMIT = 10
    
    text = "Bir gün Ali arkadaşlarıyla ormana gitmeye karar verdi."
    tokens = tokenizer.encode(text)
    
    print(f"\nOrijinal Metin: {text}")
    print(f"Toplam Token Sayısı: {len(tokens)}")
    print(f"Model Limiti: {LIMIT} token")
    
    if len(tokens) > LIMIT:
        print("\n--- PROBLEM ---")
        print("Metin limitin üzerinde! Model cümlenin sonunu unutacak.")
        truncated_tokens = tokens[:LIMIT]
        truncated_text = tokenizer.decode(truncated_tokens)
        print(f"Modelin Hatırladığı Kısım: {truncated_text}...")
        
    print("\nNeden Önemli?")
    print("Eğer çok uzun bir kitap yazıyorsanız, model 10. bölümü yazarken")
    print("1. bölümdeki bir detayı hatırlayamaz. Modern modeller (Claude/GPT-4)")
    print("yüz binlerce token (yüzlerce sayfa) hatırlayabilir.")

if __name__ == "__main__":
    explain_context_window()
