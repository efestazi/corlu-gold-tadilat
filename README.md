# Çorlu Gold Tadilat

Tadilat/tamirat tanıtım sitesi: fayans, şap, boya, badana, alçı, sıva, beton.

- Canlı: https://corlugoldtadilat.xyz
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

## Arama motoru bildirimi (IndexNow)

Bing / Yandex için IndexNow anahtar dosyası: `22f3829b320e631c24947c7cc6050419.txt` (silmeyin). Büyük bir içerik değişikliğinden sonra
yayın bittikten sonra şu adrese site haritasındaki URL'ler gönderilebilir: `https://api.indexnow.org/indexnow`
(gövde: `{"host":"corlugoldtadilat.xyz","key":"22f3829b320e631c24947c7cc6050419","keyLocation":"https://corlugoldtadilat.xyz/22f3829b320e631c24947c7cc6050419.txt","urlList":[...]}`).
Google için Search Console + `sitemap.xml` kullanılır. Sayfalarda puan/yorum şeması (AggregateRating) kullanılmaz —
gerçek Google yorumları gelmeden eklenmemeli.
