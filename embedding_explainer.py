import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt

# 1. MODEL YÜKLEME
# 'all-MiniLM-L6-v2' modeli metinleri 384 boyutlu bir vektöre (sayı dizisine) dönüştürür.
print("Model yükleniyor... Bu işlem ilk seferde biraz sürebilir.")
model = SentenceTransformer('all-MiniLM-L6-v2')

def explain_embeddings():
    print("\n" + "="*50)
    print("EMBEDDING (VEKTÖR TEMSİLİ) NEDİR?")
    print("="*50)
    print("Bilgisayarlar kelimeleri anlamaz, sadece sayıları anlar.")
    print("Embedding, bir kelimeyi veya cümleyi, onun 'anlamını' temsil eden")
    print("yüzlerce sayıdan oluşan bir listeye (vektöre) dönüştürme işlemidir.")
    
    # Örnek kelimeler
    words = ["Kedi", "Köpek", "Araba", "Uçak", "Elma", "Muz"]
    
    # 2. VEKTÖR OLUŞTURMA
    print(f"\nŞu kelimeler için embedding oluşturuluyor: {words}")
    embeddings = model.encode(words)
    
    # Bir vektörün neye benzediğini gösterelim
    print(f"\n'Kedi' kelimesinin ilk 10 sayısal değeri (Toplam 384 boyut):")
    print(embeddings[0][:10])
    
    # 3. BENZERLİK HESAPLAMA (Cosine Similarity)
    # Cosine similarity 1'e ne kadar yakınsa, iki kelime o kadar benzerdir.
    print("\n" + "-"*30)
    print("BENZERLİK ANALİZİ")
    print("-"*30)
    
    def print_similarity(idx1, idx2):
        sim = cosine_similarity([embeddings[idx1]], [embeddings[idx2]])[0][0]
        print(f"'{words[idx1]}' ve '{words[idx2]}' arasındaki benzerlik: {sim:.4f}")

    print_similarity(0, 1) # Kedi - Köpek (Hayvanlar - Yüksek benzerlik beklenir)
    print_similarity(0, 2) # Kedi - Araba (Alakasız - Düşük benzerlik beklenir)
    print_similarity(2, 3) # Araba - Uçak (Taşıtlar - Orta/Yüksek benzerlik beklenir)
    print_similarity(4, 5) # Elma - Muz (Meyveler - Yüksek benzerlik beklenir)

    # 4. GÖRSELLEŞTİRME (PCA - Boyut İndirgeme)
    # 384 boyutu gözle göremeyiz, bu yüzden PCA kullanarak 2 boyuta indiriyoruz.
    pca = PCA(n_components=2)
    embeddings_2d = pca.fit_transform(embeddings)

    plt.figure(figsize=(10, 8))
    plt.scatter(embeddings_2d[:, 0], embeddings_2d[:, 1], color='red')

    for i, word in enumerate(words):
        plt.annotate(word, (embeddings_2d[i, 0], embeddings_2d[i, 1]), fontsize=12, xytext=(5, 5), textcoords='offset points')

    plt.title("Kelimelerin Anlam Uzayındaki Konumları (2D)")
    plt.grid(True)
    
    print("\nGrafik oluşturuldu! Kelimelerin birbirine yakınlığı anlam benzerliğini gösterir.")
    print("NOT: Grafik penceresini kapattığınızda program sona erecektir.")
    plt.show()

if __name__ == "__main__":
    explain_embeddings()
