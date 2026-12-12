import time

alfabe = "ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZabcçdefgğhıijklmnoöprsştuüvyz"
ters = "ZYVÜUTŞSRPÖONMLKJİIHĞGFEDÇCBAzyvüutşsrpöonmlkjiıhğgfedçcba"

dosya_adi = input("Şifrelenecek dosya adı (örnek: giris.txt): ")
with open(dosya_adi, "r", encoding="utf-8") as f:
    metin = f.read()

# Şifreleme
t1 = time.time()
sifreli = ""
for harf in metin:
    if harf in alfabe:
        sifreli += ters[alfabe.index(harf)]
    else:
        sifreli += harf
sure_sifrele = time.time() - t1

with open("sifreli.txt", "w", encoding="utf-8") as f:
    f.write(sifreli)

# Şifre çözme
with open("sifreli.txt", "r", encoding="utf-8") as f:
    okunan_sifreli = f.read()

t1 = time.time()
cozulen = ""
for harf in okunan_sifreli:
    if harf in alfabe:
        cozulen += ters[alfabe.index(harf)]
    else:
        cozulen += harf
sure_coz = time.time() - t1

with open("cozulmus.txt", "w", encoding="utf-8") as f:
    f.write(cozulen)

with open("atbash_rapor.txt", "w", encoding="utf-8") as f:
    f.write(f"Giriş: {dosya_adi}\n")
    f.write(f"Şifreleme Süresi: {sure_sifrele}\n")
    f.write(f"Çözme Süresi: {sure_coz}\n")

print("Şifreleme ve çözme tamamlandı.")