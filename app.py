import streamlit as st
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from sentence_transformers import SentenceTransformer
from sklearn.decomposition import PCA
from sklearn.metrics.pairwise import cosine_similarity
from transformers import AutoTokenizer
import torch
import random

# Sayfa Yapılandırması
st.set_page_config(
    page_title="LLM Akademisi - İnteraktif Eğitim",
    page_icon="🤖",
    layout="wide"
)

# Stil Ayarları
st.markdown("""
    <style>
    .main { background-color: #f5f7f9; }
    .stButton>button { width: 100%; border-radius: 5px; height: 3em; background-color: #4CAF50; color: white; }
    .highlight { background-color: #e8f4f8; padding: 20px; border-radius: 10px; border-left: 5px solid #2196F3; margin-bottom: 10px; }
    .step-box { padding: 15px; background-color: white; border: 1px solid #ddd; border-radius: 8px; margin-bottom: 10px; box-shadow: 2px 2px 5px rgba(0,0,0,0.05); }
    </style>
    """, unsafe_allow_html=True)

# Başlık
st.title("🤖 LLM Akademisi: Büyük Dil Modellerini Anlamak")
st.markdown("---")

# Yan Menü (Navigasyon)
with st.sidebar:
    st.header("Eğitim Modülleri")
    page = st.radio(
        "Bir Konu Seçin:",
        [
            "Giriş",
            "1. Embedding (Vektör Temsili)",
            "2. Tokenization (Tokenlaştırma)",
            "3. Attention (Dikkat Mekanizması)",
            "4. Transformers Mimarisi",
            "5. Context Window (Bağlam Penceresi)",
            "6. Hallucination (Halüsinasyon)",
            "7. Temperature & Top-p",
            "8. Fine-Tuning & RLHF",
            "9. RAG (Dış Veri Bağlama)",
            "10. Prompt Engineering"
        ]
    )
    st.markdown("---")
    st.info("Bu dashboard LLM kavramlarını interaktif olarak anlatmak için tasarlanmıştır.")

# MODELLERİ YÜKLEME
@st.cache_resource
def load_models():
    embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
    tokenizer = AutoTokenizer.from_pretrained("gpt2")
    return embedding_model, tokenizer

embedding_model, tokenizer = load_models()

# SAYFA İÇERİKLERİ
if page == "Giriş":
    st.header("Hoş Geldiniz!")
    st.write("""
    Bu interaktif sunumda, modern yapay zekanın (ChatGPT, Claude, Llama) arkasındaki temel teknolojileri adım adım inceleyeceğiz.
    
    **Neler Öğreneceksiniz?**
    - Kelimelerin nasıl sayılara dönüştüğünü (Embedding).
    - Modellerin metni nasıl parçalara böldüğünü (Tokenization).
    - Modellerin nasıl 'odaklandığını' ve ilişki kurduğunu (Attention).
    - Yaratıcılık ayarlarının nasıl çalıştığını (Temperature).
    - Modellerin nasıl eğitildiğini ve neden hata yaptıklarını.
    
    Sol taraftaki menüden ilk modül olan **Embedding** ile başlayabilirsiniz.
    """)
    st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/0/0a/Python_and_Qt.svg/1200px-Python_and_Qt.svg.png", width=300)

elif page == "1. Embedding (Vektör Temsili)":
    st.header("📍 Embedding: Kelimelerin Sayısal Dünyası")
    st.write("Embedding, kelimelerin 'anlamlarını' yüzlerce sayıdan oluşan bir liste (vektör) olarak temsil etmektir.")
    
    col1, col2 = st.columns([1, 1])
    with col1:
        st.subheader("İnteraktif Test")
        user_input = st.text_area("Kelimeleri girin (virgül ile ayırın):", "Kedi, Köpek, Araba, Uçak, Elma, Muz, Kitap, Defter")
        words = [w.strip() for w in user_input.split(",")]
        
        if st.button("Vektörleri Hesapla ve Görselleştir"):
            embs = embedding_model.encode(words)
            pca = PCA(n_components=2)
            embs_2d = pca.fit_transform(embs)
            df = pd.DataFrame(embs_2d, columns=['x', 'y'])
            df['Kelime'] = words
            fig = px.scatter(df, x='x', y='y', text='Kelime', title="Anlam Uzayı (2D)")
            fig.update_traces(textposition='top center', marker=dict(size=12, color='#2196F3'))
            st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader("Neden Önemli?")
        st.info("Birbirine anlam olarak yakın kelimeler grafikte de yakındır. Yapay zeka bu mesafeleri kullanarak dili anlar.")

elif page == "2. Tokenization (Tokenlaştırma)":
    st.header("✂️ Tokenization: Metni Parçalamak")
    st.write("Modeller metni doğrudan okumaz, onları 'token' denilen birimlere böler.")
    text = st.text_area("Bir metin yazın:", "Yapay zeka teknolojisi muvaffakiyetle gelişiyor.")
    
    if st.button("Tokenlara Ayır"):
        tokens = tokenizer.tokenize(text)
        token_ids = tokenizer.convert_tokens_to_ids(tokens)
        st.subheader("Tokenlar")
        cols = st.columns(min(len(tokens), 8))
        for i, t in enumerate(tokens):
            cols[i % 8].metric(f"ID: {token_ids[i]}", t)
        st.success(f"Toplam Token Sayısı: {len(tokens)}")

elif page == "3. Attention (Dikkat Mekanizması)":
    st.header("👀 Attention: Nereye Bakmalı?")
    st.write("Dikkat mekanizması, bir kelimenin cümledeki diğer kelimelerle olan ilişkisini belirler.")
    words = ["Ali", "nehir", "kenarındaki", "banka", "oturdu"]
    st.code("Cümle: " + " ".join(words))
    focus_word = st.selectbox("Hangi kelimenin dikkat puanına bakalım?", words, index=3)
    
    scores = {"Ali": [0.1, 0.05, 0.05, 0.1, 0.7], "nehir": [0.05, 0.8, 0.1, 0.02, 0.03], "banka": [0.05, 0.45, 0.40, 0.05, 0.05], "oturdu": [0.6, 0.05, 0.05, 0.2, 0.1]}
    target_scores = scores.get(focus_word, [0.2]*5)
    df_att = pd.DataFrame({'Kelime': words, 'Dikkat Puanı': target_scores})
    fig = px.bar(df_att, x='Kelime', y='Dikkat Puanı', color='Dikkat Puanı', title=f"'{focus_word}' Kelimesinin Diğerlerine Dikkat Oranı")
    st.plotly_chart(fig)

elif page == "4. Transformers Mimarisi":
    st.header("🏗️ Transformers Mimarisi")
    st.write("Bu mimari, LLM'lerin aynı anda tüm cümleye bakmasını (paralel işleme) sağlar.")
    
    steps = [
        "1. Giriş Metni (Input Text)",
        "2. Tokenizer (Parçalara ayırma)",
        "3. Embedding + Positional Encoding (Sayısal hale getirme ve sıra bilgisi)",
        "4. Multi-Head Attention (Birçok açıdan ilişki kurma)",
        "5. Feed Forward Networks (Bilgiyi işleme)",
        "6. Softmax (Sonraki kelimeyi tahmin etme)"
    ]
    
    for step in steps:
        st.markdown(f"<div class='step-box'>{step}</div>", unsafe_allow_html=True)
    
    st.info("Transformers'dan önce (RNN/LSTM), modeller kelimeleri tek tek okurdu. Transformers ise tüm cümleyi bir anda görür.")

elif page == "5. Context Window (Bağlam Penceresi)":
    st.header("🪟 Context Window (Hafıza Limiti)")
    st.write("Modelin tek seferde işleyebileceği maksimum token sayısıdır.")
    
    limit = st.slider("Model Hafıza Limiti (Token)", 5, 50, 20)
    text = "Ali bir gün ormana gitti. Orada çok güzel bir kuş gördü. Kuşun rengi maviydi. Ali kuşu çok sevdi ve onu takip etmeye başladı. Ormanın derinliklerine daldı."
    tokens = tokenizer.encode(text)
    
    st.write(f"Metin Uzunluğu: {len(tokens)} token")
    
    if len(tokens) > limit:
        st.error(f"Limit Aşıldı! Model sadece ilk {limit} token'ı 'görebiliyor'.")
        seen_text = tokenizer.decode(tokens[:limit])
        st.write(f"**Modelin Hatırladığı:** {seen_text}...")
    else:
        st.success("Tüm metin hafızada!")

elif page == "6. Hallucination (Halüsinasyon)":
    st.header("😵 Halüsinasyon: Yanlış Bilgi")
    st.write("Modeller bazen çok emin bir şekilde yanlış bilgi uydurabilir.")
    
    if st.button("Bir Soru Sor: 'Türkiye'nin ilk astronotu kimdir?'"):
        col1, col2 = st.columns(2)
        with col1:
            st.success("**Gerçek Cevap:** Alper Gezeravcı")
        with col2:
            st.error("**Olası Halüsinasyon:** 1974 yılında Ahmet Yılmaz aya çıkmıştır.")
        st.warning("Neden? Çünkü modeller bilgi deposu değil, kelime tahmin motorudur.")

elif page == "7. Temperature & Top-p":
    st.header("🌡️ Yaratıcılık Ayarları")
    temp = st.slider("Temperature (Sıcaklık)", 0.1, 2.0, 0.7)
    
    if temp < 0.5: st.warning("Düşük Sıcaklık: Tutarlı, ciddi, sıkıcı.")
    elif temp > 1.2: st.error("Yüksek Sıcaklık: Yaratıcı, riskli, bazen saçma.")
    else: st.success("Dengeli: İdeal sohbet ayarı.")

elif page == "8. Fine-Tuning & RLHF":
    st.header("🎯 Fine-Tuning & RLHF")
    st.write("Modelin uzmanlaşması ve insan gibi davranması için yapılan ek eğitimler.")
    
    st.markdown("""
    - **Fine-Tuning:** Modeli bir konuda (Tıp, Hukuk) uzmanlaştırır.
    - **RLHF:** İnsan geri bildirimiyle modeli 'faydalı ve güvenli' hale getirir.
    """)
    st.image("https://miro.medium.com/v2/resize:fit:1400/1*p3f4S7h_8zXz3U7-pG-07Q.png", caption="RLHF Süreci", width=500)

elif page == "9. RAG (Dış Veri Bağlama)":
    st.header("📚 RAG: Canlı Bilgiye Erişim")
    st.write("Modelin eğitim verisinde olmayan bilgileri (örn: şirket içi PDF'ler) kullanma yöntemidir.")
    st.info("RAG = Modelin 'Zekası' + Sizin 'Veriniz'")
    st.code("Kullanıcı Sorusu -> PDF'de Arama -> İlgili Parçayı Modele Gönder -> Cevap")

elif page == "10. Prompt Engineering":
    st.header("✍️ Prompt Engineering")
    st.write("Doğru soruyu sorarak en iyi cevabı alma sanatıdır.")
    
    st.markdown("""
    1. **Rol Verme:** 'Sen bir yazılım mimarısın...'
    2. **Örnekleme:** 'Bu şuna benzer, şu şuna...'
    3. **Adım Adım Düşünme:** 'Bunu aşama aşama açıkla...'
    """)

# Alt Bilgi
st.markdown("---")
st.caption("LLM Akademisi - Eğitim Amaçlı Hazırlanmıştır. 2024")
