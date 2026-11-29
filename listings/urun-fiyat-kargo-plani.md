# Ürün, fiyat ve kargo planı (29 Kasım 2026)

## Ürün
- Printify "Matte Canvas, Stretched, 1.25"" (blueprint 1159), sağlayıcı **Jondo** (ID 105). Üretim merkezleri: ABD, Kanada, Avustralya, İngiltere, İspanya.
- Neden: dünya geneline gönderen az sayıdaki kanvas seçeneğinden; Printify'ın en çok satan posteri (Matte Vertical Posters) sadece ABD'ye gönderiyor.
- Kenarlar: Printify tasarımı ön yüze yerleştiriyor, kanvas kenarları **beyaz**. Açıklama ve detay görseli bunu söylüyor ("clean white edges").

## Kargo (Etsy)
- Profil: **"Free Shipping Canvas"** (ID 321177092221), Printify'dan bağımsız. Tüm bölgeler $0. Kanvaslar + yastıklar kullanıyor (son kontrol: 29 Kasım, 20 ilan).
- Ücretsiz: ABD, Kanada, İngiltere, AB ülkeleri, Norveç/İsviçre/İzlanda/Lihtenştayn, Avustralya. Geri kalan kapalı.
- Taşıyıcı: ABD için USPS Ground Advantage, uluslararası için USPS First Class Mail International ("Other" seçeneği Etsy'de 400 hatası veriyor).
- Profil: **"Free Shipping Mug US"** (çıkış 28273, sadece ABD, USPS Ground Advantage, $0). Kupalar kullanıyor (5 ilan).
- Printify ürünü yayınladığında ilan Printify'ın kendi profiline geçer → her yayından sonra ilanı doğru ücretsiz profile geri al (script: pipeline/etsy_fix2.js, window.SHIP_PROFILE).
- İşlem süresi: kanvas "Made to order 3-5 days", yastık/kupa "Made to order 2-5 days" (Printify profilleri).

## Jondo maliyet ve kargo (USD, ilk ürün, Standard)
| Boyut | Üretim | ABD | AB | UK | CA | AU | EFTA |
|---|---|---|---|---|---|---|---|
| 8x10 | 14.81 | 11.89 | 8.09 | 8.39 | 15.69 | 18.29 | 19.39 |
| 12x16 | 22.22 | 13.59 | 9.79 | 10.29 | 17.39 | 20.19 | 21.09 |
| 16x20 | 29.63 | 13.59 | 9.79 | 10.29 | 17.39 | 20.19 | 21.09 |
| 18x24 | 33.59 | 16.79 | 13.19 | 13.79 | 20.59 | 24.09 | 24.39 |
| 24x36 | 53.30 | 18.29 | 14.49 | 15.19 | 21.99 | 25.59 | 25.89 |
- ABD siparişlerine 17 Ocak 2027'ye kadar +$0.40 Printify ek ücreti.

## Satış fiyatları (kargo dahil)
- Kanvas: 8x10 $67.99 · 12x16 $84.99 · 16x20 $99.99 · 18x24 $113.99 · 24x36 $154.99
- Yastık: 16" $54.99 · 18" $59.99
- Kupa: 11oz $24.99 · 15oz $29.99
- Mağaza para birimi **USD** (29 Kasım'da TRY'den değiştirildi). Ödemede ~%2,5 kur çevirme ücreti; kanvasta en kötü bölgede kâr yine ~%28.
- Etsy kesinti varsayımı (Türkiye): %6,5 işlem + %6,5 ödeme + sabit ücret + ~%2,27 düzenleyici ücret, üzerine %20 KDV; $0.20 ilan ücreti.

## Yastık ve kupa (29 Kasım 2026, "matching" set)
- Yastık: Printify "Spun Polyester Square Pillow", sağlayıcı **MWW On Demand** (ID 10). Sadece 16" ($18.21) ve 18" ($20.38). Çift yüz baskı, fermuar + iç yastık dahil.
  - Kargo: ABD $10.89/$12.09, AB $13.89, diğer $17.39. En kötü bölgede kâr ~%11-15 → düşük ama pozitif.
- Kupa: Ceramic Mug 11oz/15oz (blueprint 478), sağlayıcı **Printful** (ID 410). 11oz $5.02, 15oz $6.57.
  - Kargo: ABD $7.29/$9.39, Kanada $15.49, diğer $22.09 → **sadece ABD'ye** satılıyor.
  - Baskı dosyası 1.94 oranında (15oz alanı), 11oz'da "Fill" ile üst/alt ~%5 kırpılıyor. Sanat iki panel halinde (sol ve sağ yan), ortası yumuşak renk geçişi.
- Tasarımlar (kanvaslarla aynı, açıklamada "matching canvas" notu):
  - Yastık: Textured Heart, Lovebirds, Penguins, Swans, Chickadees.
  - Kupa: Coffee for Two, Book Heart, Penguins, Two Dogs, Cat Couple.
- Fotoğraflar: kendi mockup'larımız (yastık 5, kupa 4; ilki ürün yakın çekim / iki kupa) + Printify'ın kendi görünümleri (yastık ön+yan, kupa sol+sağ).
- Printify ↔ Etsy ID eşleşmesi: listings/printify-products-2026-11-29.json. Metinler: listings/products-2026-11-29.json.

## İlan ayarları (her ilanda)
- Who made it: I did · How: "an item that my shop alters" · Araçlar: Computerized tools + An AI generator.
- Üretim ortağı: **Printify** (Yorba Linda, CA), alıcıya "Canvas printing partner" olarak görünüyor, isim gizli.
- Alıcıya giden metin ve görsellerde yapay zekâ ya da Printify geçmiyor. GPSR (AB) Printify'da işaretli.
- İade: 30 gün, iade kargosu alıcıda. Yenileme: manuel.

## Sezon planı
- Noel'e özel ürün yok (yeni mağaza, son kargo tarihleri ~17 Aralık).
- Ana: Sevgililer Günü / aşk temalı kanvas + eşleşen yastık/kupa. Yan: kış temalı, tarihsiz kanvas.
- Sonra: battaniye (Sherpa, MWW) – 50x60 çözünürlük düşük, şimdilik ertelendi.

## Yayındaki ilanlar (29 Kasım 2026, 25 adet, hepsi aktif)
- Kanvas 1. tur (12): Dog, Cat, Coffee, Textured Heart, Lovebirds, Wine, Book, Dancing Couple, Winter Birds, Vintage Winter Botanical, Snowy Cabin, Deer Birch.
- Kanvas 2. tur (3): Swans Heart Misty Lake, Penguins Snowfall Love, Red Tulips Vintage Pitcher.
- Yastık (5) ve kupa (5): yukarıdaki liste.
- Kanvaslar: 8 fotoğraf + video, 13 etiket, ücretsiz kargo. Yastık/kupa: 7/6 fotoğraf, 13 etiket, ücretsiz kargo; video henüz yok.
- Kaynaklar: GitHub splewn/etsy-tasarimlar (designs/, mockups/, products/, listings/, pipeline/).

## Yapılan kurulum
- Printify "My new store" → Etsy'ye bağlı. Printify GPSR → "EU".
- Etsy Almanya EPR: Packaging, DE4139628009499. Fransa/İspanya EPR: Printify numara vermiyor, boş.
