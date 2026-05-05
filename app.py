import streamlit as st
import pandas as pd
import joblib

# Sayfa ayarları
st.set_page_config(page_title="Megane Fiyat Tahmini", page_icon="🚗")

# 1. Eğitilmiş Modeli ve Sütunları Yükleme
# (Aynı klasörde olduklarından emin ol)
model = joblib.load('megane_fiyat_modeli.joblib')
model_sutunlari = joblib.load('model_sutunlari.joblib')

# 2. Arayüz Tasarımı
st.title("🚗 Renault Megane Fiyat Tahmin Aracı")
st.markdown("Bu uygulama, Arabam.com'dan web scraping ile çekilen gerçek **Renault Megane** ilanlarıyla eğitilmiş bir Makine Öğrenmesi modelidir.")
st.divider() # Araya çizgi atar

# Kullanıcıdan veri almak için kolonlar oluşturalım (yan yana dursunlar)
col1, col2 = st.columns(2)

with col1:
    yil = st.slider("Aracın Yılı", min_value=2000, max_value=2024, value=2018)
    kilometre = st.number_input("Kilometre", min_value=0, max_value=500000, value=100000, step=5000)

with col2:
    # Veri setinde ağırlıklı olarak hangi donanımlar varsa onları yazabilirsin
    paket = st.selectbox("Donanım Paketi", ["Touch", "Joy", "Icon", "Expression"])

st.divider()

# 3. Tahmin Butonu ve Mantığı
if st.button("Hesapla / Tahmin Et", type="primary"):
    
    # Kullanıcının girdiği verileri tek satırlık bir tabloya dönüştürüyoruz
    kullanici_verisi = pd.DataFrame({
        'Yıl': [yil], 
        'Kilometre': [kilometre], 
        'Model': [paket]
    })
    
    # One-Hot Encoding işlemini web sitesindeki veriye de uyguluyoruz
    kullanici_encoded = pd.get_dummies(kullanici_verisi, columns=['Model'])
    
    # DİKKAT: Model eğitimdeki sütunları tam olarak aynı sırada görmek ister. 
    # Eksik olan donanım paketlerini 0 ile doldurup modeli kandırıyoruz.
    tahmin_verisi = kullanici_encoded.reindex(columns=model_sutunlari, fill_value=0)
    
    # Arka planda tahmin çalışıyor
    tahmin_edilen_fiyat = model.predict(tahmin_verisi)[0]
    
    # Sonucu ekrana yazdırıyoruz
    st.success(f"Bu aracın piyasa değeri yaklaşık: **{tahmin_edilen_fiyat:,.0f} TL**")
    st.balloons() # Kutlama animasyonu :)