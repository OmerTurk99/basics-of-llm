import torch
import torch.nn.functional as F

def explain_attention():
    print("\n" + "="*50)
    print("ATTENTION MECHANISM (DİKKAT MEKANİZMASI) NEDİR?")
    print("="*50)
    print("Model bir cümleyi okurken, her kelimenin diğer kelimelerle")
    print("olan ilişkisini hesaplar. Buna 'Self-Attention' denir.")
    
    # Basit bir örnek: "Banka" kelimesinin anlamı yanındaki kelimelere bağlıdır.
    words = ["Ali", "nehir", "kenarındaki", "banka", "oturdu"]
    print(f"\nCümle: {' '.join(words)}")
    
    print("\nSenaryo: 'banka' kelimesi neye odaklanmalı?")
    print("Eğer cümle 'nehir' içeriyorsa, 'banka' muhtemelen oturulacak yerdir.")
    print("Eğer cümle 'para' içeriyorsa, 'banka' finansal bir kurumdur.")

    # Temsili bir Attention Matrisi (Sayılar rastgele değil, kavramsal yakındır)
    # Satırlar: Kelimeler, Sütunlar: Diğer kelimelerle olan 'ilgi' puanı
    print("\n--- Temsili Dikkat Puanları (Attention Scores) ---")
    print("         Ali    nehir   kenar   banka   oturdu")
    
    # 'banka' kelimesinin (index 3) diğer kelimelere olan ilgisi
    # 'nehir' (index 1) ve 'kenar' (index 2) ile yüksek bağ kurmalı.
    attention_row = torch.tensor([0.05, 0.45, 0.40, 0.05, 0.05])
    
    for i, word in enumerate(words):
        score = attention_row[i].item()
        bar = "█" * int(score * 20)
        print(f"{word:<8}: {score:.2f} {bar}")

    print("\nSonuç: 'banka' kelimesi 'nehir' ve 'kenar' kelimelerine yüksek")
    print("'DİKKAT' (Attention) vererek, buradaki anlamın bir kıyı/oturak")
    print("olduğunu anlar. Bu işlem matris çarpımlarıyla (Q, K, V) yapılır.")

if __name__ == "__main__":
    explain_attention()
