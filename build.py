"""
Çorlu Gold Tadilat — statik site üretici.
Kullanım:  python build.py
Üretir: index.html, <ilce>-tadilat.html sayfaları, sitemap.xml
Metin/telefon/hizmet değişikliği BURADAN yapılır, sonra tekrar çalıştırılır.
"""
import os
from datetime import date

BASE_URL = "https://corlugoldtadilat.xyz"
MARKA = "Çorlu Gold Tadilat"
TEL_GORUNEN = "0551 473 23 90"
TEL_LINK = "+905514732390"
WA_LINK = "https://wa.me/905514732390?text=Merhaba%2C%20tadilat%20i%C3%A7in%20fiyat%20almak%20istiyorum."
GSC_TOKEN = "YVAqySMMpy2Axvl9g7N53HE6dWRlOzrARVXPlqxZ_J0"  # cahitbenishti hesabı
DIR = os.path.dirname(os.path.abspath(__file__))


def img(pid, w=800):
    return f"https://images.unsplash.com/{pid}?w={w}&q=70&auto=format&fit=crop"


HERO_IMG = "photo-1517581177682-a085bb7ffb15"

HIZMETLER = [
    ("fayans", "Fayans ve Seramik", "photo-1523413307857-ef24c53571ae",
     "Banyo, mutfak, balkon ve salon zeminlerinde fayans, seramik ve granit döşeme. Eski fayans söküm, tesviye, derz dolgu ve silikon dahil.",
     ["Duvar ve zemin fayansı", "Granit / porselen seramik", "Eski fayans söküm", "Derz ve silikon yenileme"]),
    ("sap", "Şap ve Zemin", "photo-1764856601179-dfeca7b37e4c",
     "Parke, fayans veya laminat öncesi zemin tesviyesi. Kaba şap, ince şap ve kendinden yayılan (self-leveling) şap uygulaması.",
     ["Kaba ve ince şap", "Self-leveling şap", "Zemin tesviye", "Isı yalıtımlı şap"]),
    ("boya", "Boya ve Badana", "photo-1717281234297-3def5ae3eee1",
     "İç cephe boya, badana, tavan boyası ve dekoratif boya. Eşyalar korunur, zemin örtülür, iş bitince temiz teslim edilir.",
     ["İç cephe boya / badana", "Tavan boyası", "Rutubet ve küf giderici boya", "Kapı, pencere, kalorifer boyası"]),
    ("alci-siva", "Alçı ve Sıva", "photo-1768839725085-829e6ac7ac26",
     "Çatlak, kabarma ve dökülen duvarlarda tamir; saten alçı, makine alçısı ve çimento esaslı sıva uygulaması.",
     ["Saten alçı", "Makine alçısı / perdah", "Kaba ve ince sıva", "Çatlak ve rutubet tamiri"]),
    ("alcipan", "Alçıpan ve Asma Tavan", "photo-1768321914149-5a6428ec2f82",
     "Alçıpan bölme duvar, asma tavan, gizli ışık bandı ve kartonpiyer işleri. Hızlı ve temiz kuru yapı çözümleri.",
     ["Bölme duvar", "Asma tavan", "Gizli ışık / LED bandı", "Kartonpiyer"]),
    ("beton", "Beton İşleri", "photo-1774931363306-5a896cd4dd02",
     "Bahçe, avlu, rampa ve merdiven betonu; grobeton, tamir betonu ve küçük ölçekli kalıp-döküm işleri.",
     ["Bahçe / avlu betonu", "Grobeton", "Merdiven ve rampa", "Beton tamiri"]),
    ("banyo-mutfak", "Banyo ve Mutfak Tadilatı", "photo-1584622650111-993a426fbf0a",
     "Anahtar teslim banyo ve mutfak yenileme: söküm, su yalıtımı, tesisat yönlendirme, fayans, vitrifiye ve montaj.",
     ["Komple banyo yenileme", "Su yalıtımı", "Mutfak tezgah arası fayans", "Vitrifiye / batarya montajı"]),
    ("tamirat", "Genel Tamirat", "photo-1618832515490-e181c4794a45",
     "Evde ve iş yerinde küçük-büyük tamirat işleri: kırık fayans değişimi, duvar tamiri, kapı-pencere çevresi düzeltme.",
     ["Kırık fayans değişimi", "Duvar delik / çatlak tamiri", "Pervaz ve süpürgelik", "Kiracı çıkışı tadilatı"]),
]

GALERI = [
    ("photo-1523413363574-c30aa1c2a516", "Duvar fayansı uygulaması"),
    ("photo-1562259949-e8e7689d7828", "Rulo ile duvar boyası"),
    ("photo-1768839725085-829e6ac7ac26", "Mala ile alçı uygulaması"),
    ("photo-1584622650111-993a426fbf0a", "Yenilenmiş banyo"),
    ("photo-1764856601179-dfeca7b37e4c", "Beton döküm işi"),
    ("photo-1768321914149-5a6428ec2f82", "Alçıpan bölme duvar"),
]

# slug, ad, kısa tanım (yerel SEO için)
ILCELER = [
    ("corlu", "Çorlu", "Çorlu merkez, Reşadiye, Hıdırağa, Muhittin, Cemaliye, Kazımiye, Şeyhsinan, Önerler ve Velimeşe dahil"),
    ("cerkezkoy", "Çerkezköy", "Çerkezköy merkez, Gazi Osman Paşa, Fatih, Kızılpınar ve organize sanayi çevresi dahil"),
    ("kapakli", "Kapaklı", "Kapaklı merkez, İsmet Paşa, Bahçelievler, Karaağaç ve Pınarça dahil"),
    ("ergene", "Ergene", "Velimeşe, Marmaracık, Ulaş ve Misinli dahil Ergene geneli"),
    ("suleymanpasa", "Süleymanpaşa", "Tekirdağ merkez Süleymanpaşa ve sahil mahalleleri dahil"),
    ("marmaraereglisi", "Marmaraereğlisi", "Marmaraereğlisi merkez, Sultanköy ve yazlık siteler dahil"),
    ("saray", "Saray", "Saray merkez ve çevre köyler dahil"),
    ("muratli", "Muratlı", "Muratlı merkez ve çevre mahalleler dahil"),
]

# İlçe adlarının bulunma hâli (Türkçe ses uyumu: Çerkezköy'de, Marmaraereğlisi'nde ...)
BULUNMA = {"Çorlu": "Çorlu'da", "Çerkezköy": "Çerkezköy'de", "Kapaklı": "Kapaklı'da", "Ergene": "Ergene'de",
           "Süleymanpaşa": "Süleymanpaşa'da", "Marmaraereğlisi": "Marmaraereğlisi'nde", "Saray": "Saray'da",
           "Muratlı": "Muratlı'da"}

SSS = [
    ("Keşif ücretli mi?", "Hayır. Çorlu ve çevresinde yerinde keşif ve fiyat teklifi ücretsizdir. WhatsApp'tan fotoğraf göndererek ön fiyat da alabilirsiniz."),
    ("Malzemeyi siz mi alıyorsunuz?", "İsterseniz malzeme + işçilik birlikte verilir, isterseniz yalnız işçilik. Teklifte iki seçenek ayrı ayrı yazılır."),
    ("Fiyat nasıl belirleniyor?", "Fayans, şap, sıva ve boyada metrekare; tamirat işlerinde iş kalemine göre fiyat verilir. Keşif sonrası yazılı teklif verilir, iş ortasında fiyat değişmez."),
    ("Bir banyo tadilatı kaç gün sürer?", "Standart bir banyo; söküm, yalıtım, fayans ve montaj dahil genelde 5–7 iş gününde biter. Kesin süre keşifte söylenir."),
    ("İş bitince temizlik yapılıyor mu?", "Evet. Moloz ve atıklar toplanır, çalışılan alan kaba temizliği yapılarak teslim edilir."),
    ("Hangi bölgelere hizmet veriyorsunuz?", "Çorlu merkezli olarak Çerkezköy, Kapaklı, Ergene, Süleymanpaşa, Marmaraereğlisi, Saray ve Muratlı'ya hizmet veriyoruz."),
]


def head(title, desc, canonical, extra_schema=""):
    return f"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:locale" content="tr_TR">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:site_name" content="{MARKA}">
<meta property="og:image" content="{img(HERO_IMG, 1200)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="google-site-verification" content="{GSC_TOKEN}">
<meta name="google-site-verification" content="JZepYyYtFUdywvCjZ5hTIveKuafyEFcUsAkfAbchsy0">
<meta name="geo.region" content="TR-59">
<meta name="geo.placename" content="Çorlu, Tekirdağ">
<meta name="theme-color" content="#14181f">
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Crect width='100' height='100' rx='20' fill='%2314181f'/%3E%3Ctext x='50' y='70' font-size='60' text-anchor='middle' fill='%23d4a537' font-family='Arial' font-weight='bold'%3EG%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://images.unsplash.com">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "HomeAndConstructionBusiness",
  "name": "{MARKA}",
  "url": "{BASE_URL}/",
  "telephone": "{TEL_LINK}",
  "image": "{img(HERO_IMG, 1200)}",
  "priceRange": "₺₺",
  "address": {{"@type": "PostalAddress", "addressLocality": "Çorlu", "addressRegion": "Tekirdağ", "addressCountry": "TR"}},
  "areaServed": [{", ".join('{"@type": "City", "name": "' + ad + '"}' for _, ad, _ in ILCELER)}],
  "openingHoursSpecification": [{{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"], "opens": "08:00", "closes": "19:00"}}],
  "hasOfferCatalog": {{"@type": "OfferCatalog", "name": "Tadilat Hizmetleri", "itemListElement": [{", ".join('{"@type": "Offer", "itemOffered": {"@type": "Service", "name": "' + h[1] + '"}}' for h in HIZMETLER)}]}}
}}
</script>{extra_schema}
</head>
<body>
"""


def header(prefix=""):
    return f"""<div class="topbar"><div class="container topbar-in">
  <span>📍 Çorlu merkezli · Tekirdağ geneli hizmet</span>
  <span>🕗 Pzt–Cmt 08:00–19:00 · Ücretsiz keşif</span>
</div></div>
<header class="header"><div class="container header-in">
  <a href="{prefix or './'}" class="logo" aria-label="{MARKA} ana sayfa"><span class="logo-mark">G</span><span class="logo-txt">Çorlu <b>Gold</b> Tadilat</span></a>
  <nav class="nav" id="nav">
    <a href="{prefix}#hizmetler">Hizmetler</a>
    <a href="{prefix}#galeri">Galeri</a>
    <a href="{prefix}#bolgeler">Bölgeler</a>
    <a href="{prefix}#sss">SSS</a>
    <a href="{prefix}#iletisim">İletişim</a>
  </nav>
  <a href="tel:{TEL_LINK}" class="btn btn-gold header-cta">📞 {TEL_GORUNEN}</a>
  <button class="menu-toggle" aria-label="Menü" onclick="document.getElementById('nav').classList.toggle('open')">☰</button>
</div></header>
"""


def hizmet_kartlari():
    out = []
    for slug, ad, foto, metin, maddeler in HIZMETLER:
        li = "".join(f"<li>{m}</li>" for m in maddeler)
        out.append(f"""<article class="card" id="{slug}">
  <img src="{img(foto, 700)}" alt="{ad} — {MARKA}" loading="lazy" width="700" height="440">
  <div class="card-body"><h3>{ad}</h3><p>{metin}</p><ul class="ticks">{li}</ul></div>
</article>""")
    return "\n".join(out)


def galeri():
    return "\n".join(
        f'<figure><img src="{img(p, 600)}" alt="{a}" loading="lazy" width="600" height="450"><figcaption>{a}</figcaption></figure>'
        for p, a in GALERI)


def sss_html():
    return "\n".join(f"<details><summary>{s}</summary><p>{c}</p></details>" for s, c in SSS)


def sss_schema():
    items = ", ".join(
        '{"@type": "Question", "name": "' + s + '", "acceptedAnswer": {"@type": "Answer", "text": "' + c + '"}}'
        for s, c in SSS)
    return f"""
<script type="application/ld+json">
{{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{items}]}}
</script>"""


def bolge_linkleri(aktif=None):
    return "\n".join(
        f'<a href="{s}-tadilat" class="chip{" chip-on" if s == aktif else ""}">{ad} tadilat</a>'
        for s, ad, _ in ILCELER)


def govde(baslik_h1, alt_metin, bolge_paragraf, aktif=None):
    return f"""
<section class="hero" style="--hero:url('{img(HERO_IMG, 1600)}')">
  <div class="container hero-in">
    <p class="eyebrow">Fayans · Şap · Boya · Badana · Alçı · Sıva · Beton</p>
    <h1>{baslik_h1}</h1>
    <p class="lead">{alt_metin}</p>
    <div class="hero-cta">
      <a href="tel:{TEL_LINK}" class="btn btn-gold btn-lg">📞 Hemen Ara: {TEL_GORUNEN}</a>
      <a href="{WA_LINK}" class="btn btn-wa btn-lg" target="_blank" rel="noopener">💬 WhatsApp'tan Fiyat Al</a>
    </div>
    <ul class="badges">
      <li>✔ Ücretsiz keşif</li><li>✔ Yazılı fiyat teklifi</li><li>✔ Malzeme + işçilik</li><li>✔ Temiz teslim</li>
    </ul>
  </div>
</section>

<section class="section" id="hizmetler">
  <div class="container">
    <h2 class="sec-title">Tadilat ve Tamirat Hizmetlerimiz</h2>
    <p class="sec-sub">Evinizin, dükkanınızın veya ofisinizin kaba ve ince işlerini tek ekiple yapıyoruz.</p>
    <div class="grid">{hizmet_kartlari()}</div>
  </div>
</section>

<section class="section alt">
  <div class="container steps">
    <h2 class="sec-title">Nasıl Çalışıyoruz?</h2>
    <ol class="step-list">
      <li><b>1. Arayın / yazın</b><span>Telefon veya WhatsApp'tan işi anlatın, varsa fotoğraf gönderin.</span></li>
      <li><b>2. Ücretsiz keşif</b><span>Yerinde ölçü alıp malzeme ve işçilik için yazılı teklif veriyoruz.</span></li>
      <li><b>3. Uygulama</b><span>Söz verilen tarihte başlıyor, eşyalarınızı koruyarak çalışıyoruz.</span></li>
      <li><b>4. Temiz teslim</b><span>Moloz ve atıklar toplanır, alan temizlenerek teslim edilir.</span></li>
    </ol>
  </div>
</section>

<section class="section" id="galeri">
  <div class="container">
    <h2 class="sec-title">Galeri</h2>
    <p class="sec-sub">Yaptığımız iş türlerinden örnekler.</p>
    <div class="gallery">{galeri()}</div>
  </div>
</section>

<section class="section alt" id="bolgeler">
  <div class="container">
    <h2 class="sec-title">Hizmet Bölgelerimiz</h2>
    <p class="sec-sub">{bolge_paragraf}</p>
    <div class="chips">{bolge_linkleri(aktif)}</div>
  </div>
</section>

<section class="section" id="sss">
  <div class="container narrow">
    <h2 class="sec-title">Sıkça Sorulan Sorular</h2>
    <div class="faq">{sss_html()}</div>
  </div>
</section>

<section class="cta" id="iletisim">
  <div class="container cta-in">
    <h2>Tadilat için ücretsiz keşif isteyin</h2>
    <p>Fayans, şap, boya, badana, alçı, sıva, beton ve tüm tamirat işleri için arayın ya da WhatsApp'tan yazın.</p>
    <div class="hero-cta">
      <a href="tel:{TEL_LINK}" class="btn btn-gold btn-lg">📞 {TEL_GORUNEN}</a>
      <a href="{WA_LINK}" class="btn btn-wa btn-lg" target="_blank" rel="noopener">💬 WhatsApp</a>
    </div>
  </div>
</section>

<footer class="footer"><div class="container footer-in">
  <div><b>{MARKA}</b><br>Çorlu / Tekirdağ<br><a href="tel:{TEL_LINK}">{TEL_GORUNEN}</a></div>
  <div class="footer-links">{bolge_linkleri()}</div>
  <div class="copy">© {date.today().year} {MARKA} · Fotoğraflar: Unsplash</div>
</div></footer>

<a href="{WA_LINK}" class="float float-wa" target="_blank" rel="noopener" aria-label="WhatsApp">💬</a>
<a href="tel:{TEL_LINK}" class="float float-tel" aria-label="Ara">📞</a>
<script src="script.js" defer></script>
</body>
</html>
"""


def yaz(ad, icerik):
    with open(os.path.join(DIR, ad), "w", encoding="utf-8", newline="\n") as f:
        f.write(icerik)


def main():
    # Ana sayfa
    t = f"Çorlu Tadilat ve Tamirat | Fayans, Şap, Boya, Sıva | {TEL_GORUNEN}"
    d = (f"Çorlu ve Tekirdağ'da fayans, seramik, şap, boya, badana, alçı, sıva, alçıpan ve beton işleri. "
         f"Banyo-mutfak tadilatı, genel tamirat. Ücretsiz keşif: {TEL_GORUNEN}")
    yaz("index.html",
        head(t, d, f"{BASE_URL}/", sss_schema()) + header() +
        govde("Çorlu Tadilat ve Tamirat Hizmetleri",
              "Fayans, şap, boya-badana, alçı-sıva ve beton işlerinizi tek ekiple, yazılı fiyatla ve zamanında yapıyoruz.",
              "Çorlu merkezli olarak Tekirdağ'ın aşağıdaki ilçelerinde tadilat ve tamirat hizmeti veriyoruz."))

    # İlçe sayfaları
    for slug, ad, tanim in ILCELER:
        t = f"{ad} Tadilat ve Tamirat | Fayans, Şap, Boya | {TEL_GORUNEN}"
        d = (f"{BULUNMA[ad]} fayans, şap, boya, badana, alçı, sıva ve beton işleri. "
             f"Banyo-mutfak tadilatı ve genel tamirat. Ücretsiz keşif: {TEL_GORUNEN}")
        yaz(f"{slug}-tadilat.html",
            head(t, d, f"{BASE_URL}/{slug}-tadilat") + header("./") +
            govde(f"{ad} Tadilat ve Tamirat",
                  f"{BULUNMA[ad]} fayans, şap, boya-badana, alçı-sıva ve beton işleri için ücretsiz keşif ve yazılı fiyat teklifi.",
                  f"{ad}: {tanim}. Komşu ilçelere de hizmet veriyoruz.", aktif=slug))

    # Sitemap
    bugun = date.today().isoformat()
    urls = [f"{BASE_URL}/"] + [f"{BASE_URL}/{s}-tadilat" for s, _, _ in ILCELER]
    sm = "".join(f"  <url><loc>{u}</loc><lastmod>{bugun}</lastmod><priority>{'1.0' if u.endswith('/') else '0.8'}</priority></url>\n" for u in urls)
    yaz("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sm}</urlset>\n')
    yaz("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE_URL}/sitemap.xml\n")
    print(f"Üretildi: index.html + {len(ILCELER)} ilçe sayfası + sitemap.xml + robots.txt")


if __name__ == "__main__":
    main()
