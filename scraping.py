import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import random

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

arac_verileri = []
toplam_sayfa = 15 # 15 sayfa çekeceğiz (Yaklaşık 300 ilan)

print("Veri çekme işlemi başlıyor...\n" + "="*30)

for sayfa_numarasi in range(1, toplam_sayfa + 1):
    url = f"https://www.arabam.com/ikinci-el/otomobil/renault-megane?page={sayfa_numarasi}"
    print(f"{sayfa_numarasi}. Sayfa analiz ediliyor...")
    
    response = requests.get(url, headers=headers)
    
    # Sunucu bizi engellerse döngüyü güvenli bir şekilde kırıp veriyi kurtaralım
    if response.status_code != 200:
        print(f"Hata! Sunucu yanıtı: {response.status_code}. İşlem durduruluyor.")
        break
        
    soup = BeautifulSoup(response.content, "html.parser")
    ilanlar = soup.find_all("tr", class_="listing-list-item")
    
    for ilan in ilanlar:
        # İlandaki tüm sütunları liste olarak çekiyoruz
        tum_hucreler = ilan.find_all("td")
        
        # Boş satırlarda (reklam vs) kodun çökmemesi için sütun sayısını kontrol ediyoruz
        if len(tum_hucreler) > 4: 
            try:
                # DİKKAT: Buradaki köşeli parantez içindeki indeks (0, 1, 2) numaralarını 
                # kendi bulduğun doğru sütun sıralarına göre güncellemelisin!
                baslik = tum_hucreler[1].text.strip() 
                yil = tum_hucreler[3].text.strip()
                kilometre = tum_hucreler[4].text.strip()
                fiyat = tum_hucreler[6].text.strip()
                
                # Geçerli verisi olanları sözlük listemize ekliyoruz
                if baslik and fiyat:
                    arac_verileri.append({
                        "Model": baslik,
                        "Yıl": yil,
                        "Kilometre": kilometre,
                        "Fiyat": fiyat
                    })
            except Exception:
                continue
    
    # RATE LIMITING KORUMASI: İki istek arası 2 ile 4 saniye arası rastgele bekleme
    bekleme_suresi = random.uniform(2.0, 4.0)
    time.sleep(bekleme_suresi)

# --- DÖNGÜ BİTTİ, ŞİMDİ VERİYİ KAYDEDİYORUZ ---

df = pd.DataFrame(arac_verileri)

# Veriyi CSV formatında projendeki aynı klasöre kaydediyoruz
csv_dosya_adi = "arabam_com_megane_verisi.csv"
df.to_csv(csv_dosya_adi, index=False, encoding='utf-8')

print("="*30)
print(f"İşlem Tamamlandı! Toplam {len(df)} adet ilan başarıyla '{csv_dosya_adi}' dosyasına kaydedildi.")


