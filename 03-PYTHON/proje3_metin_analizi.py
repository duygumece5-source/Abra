import time
import sys

secim = input("1- Dosyadan oku, 2- Metni kendin yaz: ")

if secim == "1":
    dosya_adi = input("Dosya adı (örnek: metin.txt): ")
    with open(dosya_adi, "r", encoding="utf-8") as f:
        metin = f.read()
elif secim == "2":
    dosya_adi = "metin.txt"
    metin = input("Metni yazın: ")
else:
    print ("hatalı komut")
    sys.exit()
    
    


t1 = time.time()
cumle_sayisi = metin.count(".") + metin.count("!") + metin.count("?")

temiz = metin.lower()
for noktalama in [".", ",", "!", "?", ";", ":"]:
    temiz = temiz.replace(noktalama, "")

kelimeler = temiz.split()
toplam_kelime = len(kelimeler)

sayac = {}
for k in kelimeler:
    sayac[k] = sayac.get(k, 0) + 1

en_sik = max(sayac, key=sayac.get)
ortalama_uzunluk = sum(len(k) for k in kelimeler) / toplam_kelime
sure_analiz = time.time() - t1

print("Toplam kelime:", toplam_kelime)
print("En sık kelime:", en_sik)
print("Cümle sayısı:", cumle_sayisi)
print("Ortalama uzunluk:", round(ortalama_uzunluk, 2))

aranan = input("Aranacak kelime: ")
t1 = time.time()
bulunan = metin.count(aranan)
sure_arama = time.time() - t1
print("Bulunma sayısı:", bulunan)

degisen = 0
sure_degistirme = 0
if bulunan > 0:
    onay = input("Değiştirilsin mi? (e/h): ")
    if onay == "e":
        yeni = input("Yeni kelime: ")
        t1 = time.time()
        metin = metin.replace(aranan, yeni)
        sure_degistirme = time.time() - t1
        degisen = bulunan
        with open(dosya_adi, "w", encoding="utf-8") as f:
            f.write(metin)

with open("operation_report.txt", "w", encoding="utf-8") as f:
    f.write(f"Toplam Kelime: {toplam_kelime}\n")
    f.write(f"En Sık Kelime: {en_sik}\n")
    f.write(f"Cümle Sayısı: {cumle_sayisi}\n")
    f.write(f"Ortalama Uzunluk: {round(ortalama_uzunluk, 2)}\n")
    f.write(f"Aranan: {aranan} ({bulunan} kez)\n")
    f.write(f"Değiştirilen Sayısı: {degisen}\n")
    f.write(f"Analiz Süresi: {sure_analiz}\n")
    f.write(f"Arama Süresi: {sure_arama}\n")
    f.write(f"Değiştirme Süresi: {sure_degistirme}\n")

print("Rapor operation_report.txt dosyasına yazıldı.")