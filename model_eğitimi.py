# import pandas as pd 

# df=pd.read_csv('arabam_com_megane_verisi.csv')

# import pandas as pd

# # 1. Ham verimizi içeri alıyoruz
# df = pd.read_csv("arabam_com_megane_verisi.csv")

# print("--- Temizlik Öncesi İlk 5 Satır ---")
# print(df.head())

# # 2. Fiyat Sütununu Temizleme (Örn: "1.065.000 TL" -> 1065000)
# # Önce " TL" yazısını, sonra noktaları siliyoruz.
# df['Fiyat'] = df['Fiyat'].astype(str).str.replace(' TL', '', regex=False)
# df['Fiyat'] = df['Fiyat'].str.replace('.', '', regex=False)
# # Hatalı/boş formatlar kodu çökertmesin diye 'coerce' kullanıyoruz (hataları NaN yapar)
# df['Fiyat'] = pd.to_numeric(df['Fiyat'], errors='coerce')

# # 3. Kilometre Sütununu Temizleme (Örn: "169.000 km" -> 169000)
# # (Eğer sitede "km" yazmıyorsa bile nokta silme işlemi işe yarayacaktır)
# df['Kilometre'] = df['Kilometre'].astype(str).str.replace(' km', '', regex=False)
# df['Kilometre'] = df['Kilometre'].str.replace('.', '', regex=False)
# df['Kilometre'] = pd.to_numeric(df['Kilometre'], errors='coerce')

# # 4. Yıl Sütununu Sayıya Çevirme
# df['Yıl'] = pd.to_numeric(df['Yıl'], errors='coerce')

# # 5. Dönüşüm sırasında NaN (boş/hatalı) olan satırları veri setinden atıyoruz
# df = df.dropna()

# # 6. Temizlenmiş veriyi yeni bir CSV olarak kaydedelim ki modellemeye hazır olsun
# df.to_csv("arabam_com_megane_temiz.csv", index=False)

# print("\n--- Temizlik Sonrası İlk 5 Satır ---")
# print(df.head())
# print("\n--- Sütun Veri Tipleri (Artık hepsi sayısal olmalı) ---")
# print(df.dtypes)
# print(len(df))

# import pandas as pd

# # Temizlediğimiz veriyi alıyoruz
# df = pd.read_csv("arabam_com_megane_temiz.csv")

# # One-Hot Encoding işlemi
# # drop_first=True parametresi çok kritiktir. İstatistik ve lineer cebirdeki 
# # "Çoklu Doğrusal Bağımlılık (Multicollinearity)" sorununu (Dummy Variable Trap) 
# # çözmek için birbirini mükemmel tahmin eden sütunlardan ilkini veri setinden atar.
# df_encoded = pd.get_dummies(df, columns=['Model'], drop_first=True)

# # Yeni Pandas versiyonlarında get_dummies fonksiyonu True/False (boolean) döner.
# # Modelin daha rahat işlemesi için tüm tabloyu tekrar saf tam sayılara (int) çeviriyoruz.
# df_encoded = df_encoded.astype(int)

# print("\n--- Encoding Sonrası Veri Seti ---")
# print(df_encoded.head())

# # Makine öğrenmesi için nihai veriyi kaydediyoruz
# df_encoded.to_csv("arabam_com_megane_ml_hazir.csv", index=False)
# print("\n✅ Veri seti modellere verilmek üzere tamamen hazırlandı!")



import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import numpy as np

# 1. Hazırladığımız veriyi içeri alıyoruz
df = pd.read_csv("arabam_com_megane_ml_hazir.csv")

# 2. X (Bağımsız Değişkenler) ve y (Hedef Değişken) Ayrımı
# Hedefimiz fiyatı tahmin etmek, bu yüzden Fiyat sütununu X'ten çıkarıyoruz
X = df.drop('Fiyat', axis=1)
y = df['Fiyat']

# 3. Veriyi Eğitim ve Test Kümelerine Ayırma
# Random_state=42 parametresi, her çalıştırdığımızda aynı rastgele ayrımı yapmasını sağlar
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.20, random_state=42)

# 4. Modeli Tanımlama ve Eğitme (İşte matrislerin çarpıldığı yer)
model = LinearRegression()
model.fit(X_train, y_train)

# 5. Test Verisi Üzerinde Tahmin Yapma
y_pred = model.predict(X_test)

# 6. Modelin Başarısını Ölçme (Metrikler)
mae = mean_absolute_error(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
r2 = r2_score(y_test, y_pred)

print("--- MODEL BAŞARI METRİKLERİ ---")
print(f"R-Kare (R2) Skoru: {r2:.4f}")
print(f"Ortalama Mutlak Hata (MAE): {mae:,.0f} TL")
print(f"Kök Ortalama Kare Hata (RMSE): {rmse:,.0f} TL")

# Ekstra: Modelin Kilometre ve Yıl katsayılarına (Beta) bakalım
print("\n--- MODEL KATSAYILARI (BETA) ---")
katsayilar = pd.DataFrame({'Özellik': X.columns, 'Katsayı': model.coef_})
print(katsayilar.head(3))

# Cross-validation ile dene
from sklearn.model_selection import cross_val_score
scores = cross_val_score(model, X, y, cv=5, scoring='r2')
print(scores)
print(f"Ortalama: {scores.mean():.4f}")


import joblib # Modeli diske kaydetmek için gereken kütüphane

# Modelimizi kaydediyoruz
joblib.dump(model, 'megane_fiyat_modeli.joblib')

# Modelin tahmin yaparken beklediği sütun isimlerini (Model_Joy, Model_Icon vb.) de kaydediyoruz
joblib.dump(X.columns.tolist(), 'model_sutunlari.joblib')

print("\nModel ve sütun bilgileri başarıyla kaydedildi!")