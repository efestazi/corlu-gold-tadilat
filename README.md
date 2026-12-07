# Çorlu Gold Tadilat

Tadilat/tamirat tanıtım sitesi: fayans, şap, boya, badana, alçı, sıva, beton.

- Canlı: https://corlu-gold-tadilat.vercel.app
- Repo: `efestazi/corlu-gold-tadilat` — `main`e push = Vercel otomatik yayın (Git bağlantısı 7 Ara 2026 kuruldu)
- Telefon / WhatsApp: 0551 473 23 90
- Hizmet bölgesi: Çorlu merkezli; Çerkezköy, Kapaklı, Ergene, Süleymanpaşa, Marmaraereğlisi, Saray, Muratlı

## Değişiklik nasıl yapılır

Tüm metin, telefon, hizmet, ilçe ve fotoğraf listesi `build.py` içinde. Düzenleyip:

```
python build.py
git add -A && git commit -m "..." && git push
```

`index.html`, `*-tadilat.html`, `sitemap.xml`, `robots.txt` üretilen dosyalardır — elle düzenlenmez.

## Fotoğraflar

Unsplash (ücretsiz lisans) üzerinden `images.unsplash.com` adresinden yüklenir. İşletmenin kendi iş fotoğrafları geldiğinde
`build.py` içindeki `HIZMETLER` / `GALERI` listelerine dosya adı yazılıp `img/` klasörüne konabilir.
