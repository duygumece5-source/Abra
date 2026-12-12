import json
import time

dosya_adi = input("JSON dosyasının adını girin: ")

with open(dosya_adi, "r", encoding="utf-8") as f:
    veri = json.load(f)

kume1 = set(veri["liste1"])
kume2 = set(veri["liste2"])

t1 = time.time()
birlesim = kume1 | kume2
sure_birlesim = time.time() - t1

t1 = time.time()
kesisim = kume1 & kume2
sure_kesisim = time.time() - t1

t1 = time.time()
fark1 = kume1 - kume2
sure_fark1 = time.time() - t1

t1 = time.time()
fark2 = kume2 - kume1
sure_fark2 = time.time() - t1

# json set kabul etmediği için listeye çeviriyoruz
sonuc = {
    "birlesim": list(birlesim),
    "birlesim_suresi": sure_birlesim,
    "kesisim": list(kesisim),
    "kesisim_suresi": sure_kesisim,
    "fark_A_B": list(fark1),
    "fark_A_B_suresi": sure_fark1,
    "fark_B_A": list(fark2),
    "fark_B_A_suresi": sure_fark2
}

with open("sonuc.json", "w", encoding="utf-8") as f:
    json.dump(sonuc, f, ensure_ascii=False, indent=4)

print("Bitti, sonuc.json oluşturuldu.")