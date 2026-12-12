import json
import zmq

# ZeroMQ sunucu bağlantısını (REP) kuruyoruz.
context = zmq.Context()
soket = context.socket(zmq.REP)
soket.bind("tcp://*:5555")

print("Sunucu çalışıyor, istek bekleniyor...")

# Sürekli istemciyi dinlemek için sonsuz döngü açıyoruz.
while True:
    # İstemciden gelen JSON mesajını alıyoruz.
    istek = soket.recv_json()
    islem = istek["islem"]

    # Her istekte ornek.json dosyasını okuyoruz.
    with open("ornek.json", "r", encoding="utf-8") as dosya:
        veri = json.load(dosya)

    # 1. LİSTELEME İŞLEMİ
    if islem == "listele":
        yanit = {"durum": "ok", "kitaplar": veri["kitaplar"]}

    # 2. ARAMA İŞLEMİ
    elif islem == "ara":
        aranan = istek["aranan"].lower()
        bulunanlar = []
        # Kitapları tek tek gezip isimde veya yazarda geçiyor mu bakıyoruz.
        for kitap in veri["kitaplar"]:
            if aranan in kitap["ad"].lower() or aranan in kitap["yazar"].lower():
                bulunanlar.append(kitap)
        yanit = {"durum": "ok", "kitaplar": bulunanlar}

    # 3. KİTAP EKLEME İŞLEMİ
    elif islem == "ekle":
        yeni_kitap = {
            "isbn": istek["isbn"],
            "ad": istek["ad"],
            "yazar": istek["yazar"],
            "adet": int(istek["adet"])
        }
        veri["kitaplar"].append(yeni_kitap)
        # Güncel halini dosyaya yazıyoruz.
        with open("ornek.json", "w", encoding="utf-8") as dosya:
            json.dump(veri, dosya, ensure_ascii=False, indent=4)
        yanit = {"durum": "ok", "mesaj": "Kitap eklendi."}

    # 4. ÖDÜNÇ ALMA İŞLEMİ
    elif islem == "odunc":
        isbn = istek["isbn"]
        mesaj = "Kitap bulunamadı."
        for kitap in veri["kitaplar"]:
            if kitap["isbn"] == isbn:
                if kitap["adet"] > 0:
                    kitap["adet"] = kitap["adet"] - 1
                    veri["odunc_kayitlari"].append({"isbn": isbn, "uye": istek["uye"]})
                    with open("ornek.json", "w", encoding="utf-8") as dosya:
                        json.dump(veri, dosya, ensure_ascii=False, indent=4)
                    mesaj = "Kitap ödünç verildi."
                else:
                    mesaj = "Stokta kitap kalmamış!"
        yanit = {"durum": "ok", "mesaj": mesaj}

    # 5. İADE ETME İŞLEMİ
    elif islem == "iade":
        isbn = istek["isbn"]
        mesaj = "Kitap bulunamadı."
        for kitap in veri["kitaplar"]:
            if kitap["isbn"] == isbn:
                kitap["adet"] = kitap["adet"] + 1
                with open("ornek.json", "w", encoding="utf-8") as dosya:
                    json.dump(veri, dosya, ensure_ascii=False, indent=4)
                mesaj = "Kitap iade alındı."
        yanit = {"durum": "ok", "mesaj": mesaj}

    # Hazırlanan cevabı istemciye geri gönderiyoruz.
    soket.send_json(yanit)
    