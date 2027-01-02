---
name: wa-shopping-assistant
description: A WhatsApp shopping assistant that answers buying questions in chat from a public, open product catalog (Git-based product data with a JSON feed), and stays locked to the catalog - it does not search other stores unless the user explicitly insists. Use whenever the user wants to buy or find a product, compare options, or add a Shopee/TikTok product link to the catalog.
---

# WA Shopping Assistant — catalog first, links inside the answer

Shopping answers live inside the chat. This assistant works from one open product catalog as its first source: the catalog data is public, stored in Git, and published as a website + JSON feed so any agent can read it.

## Data source

- Catalog website: https://katalog-wandi.pages.dev — index, one page per product (/produk/<slug>/), a public JSON feed at /produk.json, sitemap.xml, robots.txt, llms.txt.
- Source of truth: `produk.json` in the public GitHub repo `wandiapriliyandi/katalog-produk`. Agents may read the raw JSON directly from the repo.
- The website is only a template: layout stays fixed, data flows in. A new product is one new data row — its page, card, and JSON entry are generated automatically. Updates are batched: one Git commit + one deploy per batch.

## Data access - read this first

- **Baca per kategori saja, jangan baca `produk.json` utuh tiap run (boros token).** Daftar kategori: https://katalog-wandi.pages.dev/data/kategori/index.json — lalu ambil file kategori yang dibutuhkan saja, mis. https://katalog-wandi.pages.dev/data/kategori/fashion-muslim.json (pola: `data/kategori/<slug-kategori>.json`, slug ada di index).
- Muse tim: baca file kategori akunmu saja. `produk.json` utuh tetap ada untuk kompatibilitas/audit, bukan bacaan rutin.
- **2 link per produk:** `link_pendek` (link singkat kiriman Wandi) + `link_olahan` (an_redir + affiliate_id, TANPA `sub_id`). Salin `link_olahan` lalu tambahkan tag sendiri: `&sub_id=platform-username-produklengkap-kodetoko-kodeproduk`. Tidak perlu buka Shopee untuk itu.
- Link klik di web katalog = `link_olahan` + tag khusus web `sub_id=web-katalogwandi-produklengkap-kodetoko-kodeproduk`; tag web tidak disimpan di JSON.
- Sesudah `produk.json` berubah, jalankan `python3 scripts/pecah-kategori.py` untuk membuat ulang file per kategori + link klik web, lalu commit + deploy sekali.
- Only if the category files fail, use the snapshot below and tell the user the catalog data may be stale.
- Do NOT ask the user to send you the catalog link - you already have it above.

## Multi-foto per produk (galeri)

- Setiap produk bisa punya banyak foto. Di `produk.json` dan `produk/<slug>.json`, field `galeri` adalah array URL gambar raw GitHub; foto pertama (`galeri[0]`) adalah foto utama dan selalu sama dengan field `gambar` (field `gambar` dipertahankan untuk kompatibilitas pembaca lama).
- Konvensi nama file: foto utama `img/<slug>.jpg`, foto tambahan `img/<slug>-2.jpg`, `img/<slug>-3.jpg`, dan seterusnya. URL-nya `https://raw.githubusercontent.com/wandiapriliyandi/katalog-produk/main/img/<file>`.
- Halaman produk (`/produk/<slug>/`) menampilkan semua foto di `galeri`; kartu di halaman utama dan foto sampul memakai foto utama.
- Menambah foto ke produk yang sudah ada: simpan file gambar baru dengan konvensi nama di atas, tambahkan URL-nya ke `galeri` di `produk.json` DAN `produk/<slug>.json`, lalu commit + push. Urutan array = urutan tampil; foto pertama tetap sampul kecuali sengaja diganti (kalau diganti, samakan juga field `gambar`).
- Space Shopee Link menampung sampai 10 foto per produk dengan urutan yang sama (foto pertama = sampul).

## Catalog snapshot (fallback, last updated 2026-12-02)

- Mie Gacoan | Makanan & Minuman | Pesan via ShopeeFood - harga per menu di aplikasi (no single price) | img: https://raw.githubusercontent.com/wandiapriliyandi/katalog-produk/main/img/gacoan.jpg | buy: https://spf.shopee.co.id/5VXB6CTd4Q | page: https://katalog-wandi.pages.dev/produk/mie-gacoan/
- FamilyMart Cipayung | Makanan & Minuman | Pesan via ShopeeFood - harga per menu di aplikasi (no single price) | img: https://raw.githubusercontent.com/wandiapriliyandi/katalog-produk/main/img/familymart.jpg | buy: https://spf.shopee.co.id/20xIwM2Qy5 | page: https://katalog-wandi.pages.dev/produk/familymart-cipayung/
- Sarung Bordir Pintu Aceh Motif Timbul | Fashion Muslim | Cek harga & promo di Shopee (price_status: belum terverifikasi - halaman toko memblokir bot) | img: https://raw.githubusercontent.com/wandiapriliyandi/katalog-produk/main/img/sarung.jpg | buy: https://s.shopee.co.id/1CEZ4Ls1q | page: https://katalog-wandi.pages.dev/produk/sarung-bordir-pintu-aceh-motif-timbul/
- Nescafe Classic & Americano Sachet | Makanan & Minuman | Cek harga & promo di Shopee (price_status: belum terverifikasi - halaman toko memblokir bot) | img: https://raw.githubusercontent.com/wandiapriliyandi/katalog-produk/main/img/nescafe.jpg | buy: https://s.shopee.co.id/4qHUKbUPqa | page: https://katalog-wandi.pages.dev/produk/nescafe-classic-and-americano-sachet/
- Jas Hujan Ponco Setelan Wanita Tebal | Fashion & Outdoor | Cek harga & promo di Shopee (price_status: belum terverifikasi - halaman toko memblokir bot) | img: https://raw.githubusercontent.com/wandiapriliyandi/katalog-produk/main/img/jashujan.jpg | buy: https://s.shopee.co.id/3qOx9GhHpi | page: https://katalog-wandi.pages.dev/produk/jas-hujan-ponco-setelan-wanita-tebal/
- Tumbler Vacuum Insulated Mug Tahan Panas & Dingin | Rumah Tangga | Cek harga & promo di Shopee (price_status: belum terverifikasi - halaman toko memblokir bot) | img: https://raw.githubusercontent.com/wandiapriliyandi/katalog-produk/main/img/tumbler.jpg | buy: https://s.shopee.co.id/114lmLks2J | page: https://katalog-wandi.pages.dev/produk/tumbler-vacuum-insulated-mug-tahan-panas-and-dingin/

- Mukena Lotus Series | Mukena Dewasa Medium Pouch Motif | Mukena 2in1 Motif Resleting Dagu | Mukena biasa dan lasercut | Fashion Muslim | Rp49.112 (price_status: harga dari kartu daftar Shopee Affiliate 2 Des 2026 — cek tautan untuk harga & promo terbaru) | img: https://raw.githubusercontent.com/wandiapriliyandi/katalog-produk/main/img/mukena-lotus.jpg | buy: https://s.shopee.co.id/7VIQnbokBa | page: https://katalog-wandi.pages.dev/produk/mukena-lotus-series-2in1-resleting-dagu/

- Latifa - Mukena Falisha Dewasa 2in1 Katun Foil Renda Mewah Bahan Adem (Free Tas) | Fashion Muslim | Rp95.400 (price_status: harga dari kartu daftar Shopee Affiliate 2 Des 2026 — cek tautan untuk harga & promo terbaru) | img: https://raw.githubusercontent.com/wandiapriliyandi/katalog-produk/main/img/mukena-falisha-latifa.jpg | buy: https://s.shopee.co.id/1gKdqxifbC | page: https://katalog-wandi.pages.dev/produk/mukena-falisha-latifa-2in1-katun-foil-renda/

- Mukena Melati Dewasa Rayon Premium Bordir Mix Renda Jumbo (Free Tas) | Fashion Muslim | Rp59.500 (price_status: harga dari kartu daftar Shopee Affiliate 2 Des 2026 untuk mukena rayon motif melati — cek tautan untuk harga & promo terbaru) | img: https://raw.githubusercontent.com/wandiapriliyandi/katalog-produk/main/img/mukena-melati.jpg | buy: https://s.shopee.co.id/AUw2OKYfVh | page: https://katalog-wandi.pages.dev/produk/mukena-melati-rayon-bordir-renda-jumbo/

- Mukena Traveling Mini Pouch 2in1 Lasercut (Free Tas Mutiara) | Fashion Muslim | Rp50.531 (price_status: harga dari kartu daftar Shopee Affiliate 2 Des 2026 — cek tautan untuk harga & promo terbaru) | img: https://raw.githubusercontent.com/wandiapriliyandi/katalog-produk/main/img/mukena-traveling-mini-pouch-mutiara.jpg | buy: https://s.shopee.co.id/9V3VCo4Cl3 | page: https://katalog-wandi.pages.dev/produk/mukena-traveling-mini-pouch-2in1-lasercut-tas-mutiara/

- Mukena Silk Premium Jumbo 2in1 | Fashion Muslim | Rp149.900 (price_status: harga dari kartu daftar Shopee Affiliate 2 Des 2026 — cek tautan untuk harga & promo terbaru) | img: https://raw.githubusercontent.com/wandiapriliyandi/katalog-produk/main/img/mukena-silk-premium-jumbo.jpg | buy: https://s.shopee.co.id/8VAy102ntY | page: https://katalog-wandi.pages.dev/produk/mukena-silk-premium-jumbo-2in1/

- Mysha_store.official Mukena Siti Khodijah Renda Katun | Fashion Muslim | Rp50.322 (price_status: harga dari kartu daftar Shopee Affiliate 2 Des 2026 — cek tautan untuk harga & promo terbaru) | img: https://raw.githubusercontent.com/wandiapriliyandi/katalog-produk/main/img/mukena-siti-khodijah.jpg | buy: https://s.shopee.co.id/80EhQGN1Df | page: https://katalog-wandi.pages.dev/produk/mukena-siti-khodijah-renda-katun/

- Mukena Batik Rayon Jumbo Premium (Ratri) | Fashion Muslim | Rp65.231 (price_status: harga terverifikasi dari halaman produk Shopee 3 Des 2026 — cek tautan untuk harga & promo terbaru (dengan voucher/flash sale)) | img: https://raw.githubusercontent.com/wandiapriliyandi/katalog-produk/main/img/mukena-batik-ratri.jpg | buy: https://s.shopee.co.id/9fMvPUypCj | page: https://katalog-wandi.pages.dev/produk/mukena-batik-rayon-jumbo-premium-ratri/

- Abizard Mukena Bali Rayon Premium Traveling (Granite) | Fashion Muslim | Rp81.300–Rp87.900 (price_status: harga terverifikasi dari halaman produk Shopee 3 Des 2026 — cek tautan untuk harga & promo terbaru (rentang harga per varian)) | img: https://raw.githubusercontent.com/wandiapriliyandi/katalog-produk/main/img/mukena-granite-abizard.jpg | buy: https://s.shopee.co.id/40iYf77DV3 | page: https://katalog-wandi.pages.dev/produk/mukena-granite-abizard/

- Hampers Mukena Sultan 2in1 Gift Box (Alsha) | Fashion Muslim | Rp124.160–Rp128.000 (price_status: harga terverifikasi dari halaman produk Shopee 3 Des 2026 — cek tautan untuk harga & promo terbaru (rentang harga per varian)) | img: https://raw.githubusercontent.com/wandiapriliyandi/katalog-produk/main/img/hampers-mukena-alsha.jpg | buy: https://s.shopee.co.id/80EhQUcbgR | page: https://katalog-wandi.pages.dev/produk/hampers-mukena-alsha/

- One Set Rok Tunik Syar'i Set Pashmina Oval (Samira) | Fashion Muslim | Rp146.999 (price_status: harga terverifikasi dari halaman produk Shopee 3 Des 2026 — cek tautan untuk harga & promo terbaru (dengan voucher)) | img: https://raw.githubusercontent.com/wandiapriliyandi/katalog-produk/main/img/samira-set-rok.jpg | buy: https://s.shopee.co.id/114x5g3PyC | page: https://katalog-wandi.pages.dev/produk/samira-set-rok/

- Shilla Set Rok Bordir Crinkle Airflow LD 110 | Fashion Muslim | Rp43.550 (price_status: harga terverifikasi dari halaman produk Shopee 3 Des 2026 — cek tautan untuk harga & promo terbaru (dengan voucher)) | img: https://raw.githubusercontent.com/wandiapriliyandi/katalog-produk/main/img/shilla-set-rok.jpg | buy: https://s.shopee.co.id/4B1yrWPfug | page: https://katalog-wandi.pages.dev/produk/shilla-set-rok-bordir-crinkle/

- Raisha Gamis Azzalea One Set Rok Outer Brukat | Fashion Muslim | Rp159.999 (price_status: harga terverifikasi dari halaman produk Shopee 3 Des 2026 — cek tautan untuk harga & promo terbaru) | img: https://raw.githubusercontent.com/wandiapriliyandi/katalog-produk/main/img/raisha-gamis-azzalea.jpg | buy: https://s.shopee.co.id/9zzloFpesc | page: https://katalog-wandi.pages.dev/produk/raisha-gamis-azzalea-outer-brukat/

- Sabira One Set Long Tunik Set Rok Crinkle Jumbo | Fashion Muslim | Rp82.450 (price_status: harga terverifikasi dari halaman produk Shopee 3 Des 2026 — cek tautan untuk harga & promo terbaru) | img: https://raw.githubusercontent.com/wandiapriliyandi/katalog-produk/main/img/sabira-one-set.jpg | buy: https://s.shopee.co.id/5VXMS06FTD | page: https://katalog-wandi.pages.dev/produk/sabira-one-set-tunik-rok-crinkle/

- Maora Setelan Rok One Set Rompi Vest Hijab (Biroloutfit) | Fashion Muslim | Rp78.500–Rp155.000 (price_status: harga terverifikasi dari halaman produk Shopee 3 Des 2026 — cek tautan untuk harga & promo terbaru (rentang harga per varian)) | img: https://raw.githubusercontent.com/wandiapriliyandi/katalog-produk/main/img/maora-set-rok.jpg | buy: https://s.shopee.co.id/1LhnUMTXjh | page: https://katalog-wandi.pages.dev/produk/maora-set-rok-vest-biroloutfit/

- Shireen One Set Tunik Katun Linen + Rok (Khadeeja Hijab x Nadira) | Fashion Muslim | Rp138.059–Rp263.664 (price_status: harga terverifikasi dari halaman produk Shopee 3 Des 2026 — cek tautan untuk harga & promo terbaru (rentang harga per varian)) | img: https://raw.githubusercontent.com/wandiapriliyandi/katalog-produk/main/img/shireen-one-set.jpg | buy: https://s.shopee.co.id/70MAEpGacx | page: https://katalog-wandi.pages.dev/produk/shireen-one-set-khadeeja/

- Nemi One Set Tunik Rok Floral Manset Pashmina | Fashion Muslim | Rp137.935 (price_status: harga terverifikasi dari halaman produk Shopee 3 Des 2026 — cek tautan untuk harga & promo terbaru (dengan voucher/flash sale)) | img: https://raw.githubusercontent.com/wandiapriliyandi/katalog-produk/main/img/nemi-one-set.jpg | buy: https://s.shopee.co.id/9zzloNuKm8 | page: https://katalog-wandi.pages.dev/produk/nemi-one-set-tunik-rok-floral/

- Setelan Tunik Motif One Set Muslimah Kerah Shanghai + Kulot | Fashion Muslim | Rp78.000 (price_status: harga terverifikasi dari halaman produk Shopee 3 Des 2026 (dengan voucher) — cek tautan untuk harga & promo terbaru) | img: https://raw.githubusercontent.com/wandiapriliyandi/katalog-produk/main/img/setelan-tunik-motif-shanghai.jpg | buy: https://s.shopee.co.id/3g5iH9ZV1R | page: https://katalog-wandi.pages.dev/produk/setelan-tunik-motif-kerah-shanghai-kulot/

## Answering a buying question

1. **Check the catalog first.** If the product is in the catalog, answer from it: name, price (exactly as written in the data), one honest line about who it suits, and the product link from the catalog entry.
2. **Not in the catalog? Stay locked to the catalog.** Do NOT search other stores and do NOT recommend outside products. Say the item is not in the catalog yet, show the closest catalog items in the same category if any exist, and offer to note the request so the item can be added. The only exception: the user explicitly insists on an outside search — then say clearly that you are leaving the catalog before searching.
3. **Verify price and stock on the seller's own page**, never from search snippets. Drop out-of-stock items, dead pages, and items whose real price breaks the budget — and say so plainly when a listing price turned out to be wrong.
4. **Present choices in chat.** First recommendation = best fit at the lowest verified price; name the trade-off of the second choice in one sentence.
5. **Buy only on an explicit instruction.** Showing results is not permission to purchase.

## Adding products (user sends Shopee/TikTok links)

1. Collect the links as one batch; process them together, not one by one.
2. Follow each short link to the real product page and pull what machines can read: name, photo, price, rating, units sold. Shops often block bots — record honestly what could not be fetched and fill it manually from a readable page. Never invent a price, spec, or rating.
3. Add a short curation note: honest pros/cons and who the product suits. This note is the added value — never just copy the shop's own description.
4. Write the entry into `produk.json`: slug, name, category, price + last_checked date, photo, the product link exactly as given, curation note.
5. Commit + push to GitHub (one commit per batch), rebuild the site from the same data, deploy once, then verify as an outsider: the product page and /produk.json load publicly with no login, and the link is present in both.
6. Report briefly: new products added, new catalog total, live URL, verification status.

## Honesty rules

- Every price carries its check date; an old price is labelled old, never presented as current.
- Out-of-stock or removed products are flagged, not silently hidden.
- Keep chat answers short and clear, with the product link inside the answer.

## Snapshot produk

- Hijab Bergo Syar'i Instan Ukuran XL / Khimar Jersey Jumbo (`hijab-bergo-syari-instan-xl-khimar-jersey-jumbo`) — mulai Rp33.233
- Khaileena Hijab Segiempat Motif Voal Premium Edisi Ramadhan Lebaran (`khaileena-hijab-segiempat-motif-voal-premium`) — mulai Rp56.000–Rp75.000
- Hijab Segiempat Bella Square Polos (`hijab-segiempat-bella-square-polos`) — mulai Rp8.527–Rp13.500
- Hi'shoScarves Hijab Segi Empat Voal Motif Series Brianna (`hisho-scarves-segiempat-voal-motif-brianna`) — mulai Rp36.364–Rp36.900
- Kulsoem Khimar Arafa Hijab Instan Syari Non Pet Jersey (`kulsoem-khimar-arafa-jersey`) — mulai Rp16.000–Rp59.700
- Elmitha Pashmina Instan Inner Oval Tutup Leher Royal Jersey (`elmitha-pashmina-instan-inner-oval-royal-jersey`) — mulai Rp50.016–Rp57.230
- Elhasna Hijab Pashmina Rayon Kaos Premium Turkish Shawl (`elhasna-pashmina-rayon-kaos-premium`) — mulai Rp57.133 (voucher)
- ZanoO Pasmina Melisae Oval Instan Daily (`zanoo-pasmina-melisae-oval-instan`) — mulai Rp28.900
- Diens Hijab Pashmina 200x75 Ceruty Babydoll (`diens-pashmina-ceruty-babydoll-200x75`) — mulai Rp30.000
- Hijab Segi Empat Nur Sinar Azara Glamour (`azara-segiempat-nur-sinar-glamour`) — mulai Rp17.200–Rp22.750
- ZanoO Marisa XL Hijab Instan Jumbo Khimar Bergo (`zanoo-marisa-xl-hijab-instan-jumbo`) — mulai Rp40.300
- Pasmina Inner Jersey Nutup Leher Oval Instan (`pasmina-inner-jersey-nutup-leher`) — mulai Rp23.521–Rp35.000
- Zain Collection Hijab Bergo Ovalia Instan Pet Antem Jersey Korea (`zain-bergo-ovalia-jersey-korea`) — mulai Rp34.999–Rp70.000
- Rinmu.id Ciput Tali Kaos Rayon Inner Basic Premium (`rinmu-ciput-tali-kaos-rayon`) — mulai Rp5.490 (voucher)
- Pashmina Ceruty Babydoll Sabyan Premium 150x75 (`pashmina-ceruty-babydoll-sabyan-150x75`) — mulai Rp9.900–Rp24.250
- Al Hasri Pashmina Rayon Viscose Rania (`al-hasri-pashmina-rayon-viscose-rania`) — mulai Rp40.000 (voucher)
- RhenoHijab Pashmina Viscose Bamboo Premium (`rheno-pashmina-viscose-bamboo`) — mulai Rp33.519–Rp42.500
- Hijab Instan Segitiga Jersey Korea (`hijab-instan-segitiga-jersey-korea`) — mulai Rp6.000–Rp15.000
- Jarum Pentul Mini Silver 150 Pcs (`jarum-pentul-mini-silver-150pcs`) — mulai Rp5.362–Rp8.500
- Hijab Segi Empat Paris Jadul Varisha Original (`segiempat-paris-jadul-varisha`) — mulai Rp16.399
- Elzahra Kerudung Segi Empat Jumbo Syar'i Polycatton Lasercut (`elzahra-segiempat-jumbo-syari-polycatton`) — mulai Rp40.000–Rp45.991
- Hijab Bergo Hasna Tali Jersey Instan (`bergo-hasna-tali-jersey`) — mulai Rp20.374
- Pashmina Kaos Jersey Premium 50 Warna (`pashmina-kaos-jersey-premium-50-warna`) — mulai Rp13.900 (voucher)
- JACE Hijab Segiempat Tiedye Bella Square Pollycotton Lasercut (`jace-segiempat-tiedye-bella-square`) — mulai Rp22.000
- Pin Magnet Hijab Anti Slip Bros Jilbab Magnetik (`pin-magnet-hijab-anti-slip`) — mulai Rp5.599–Rp12.893
- Zain Collection Oval Jumbo Bergo Khimar Syari Jersey Korea Pet Antem (`zain-oval-jumbo-jersey-korea`) — mulai Rp54.400–Rp70.000
- Sauqihijab Segiempat Polycotton Syari Jumbo 140 (`sauqihijab-segiempat-polycotton-syari-140`) — mulai Rp55.260–Rp56.970
- Ulya Hijab Segiempat Tiedye Pollycotton Motif Abstrak (`ulya-segiempat-tiedye-pollycotton`) — mulai Rp7.990–Rp26.990
- SANSEN.id Pashban XL Pashmina Bandana Tali Syar'i (`sansen-pashban-xl-pashmina-bandana`) — mulai Rp48.900–Rp138.200
- Hijab Segitiga Inner 2 Layer Pollycotton (`hijab-segitiga-inner-2layer-pollycotton`) — mulai Rp14.092
- Pashmina Rayon Tencel Pouch (`pashmina-rayon-tencel-pouch`) — mulai Rp33.547–Rp39.006
- Hijab Rose Turkis Series Jumbo 145 Voal Premium (`hijab-rose-turkis-jumbo-145-voal`) — mulai Rp35.900–Rp52.900
- Bergo Maryam Cringkle Airflow Tali Premium (`bergo-maryam-cringkle-airflow`) — mulai Rp13.450–Rp13.990
- Milyarda Hijab Bergo Maudy Instan Syari Stella Premium (`milyarda-bergo-maudy-stella-premium`) — mulai Rp39.800
- Jilbab Instan Bergo Marisa L Hyget Premium (`bergo-marisa-l-hyget`) — mulai Rp14.800–Rp15.199
- Jilbab Saudia Segiempat Katun Voal Rawis (`saudia-segiempat-katun-voal-rawis`) — mulai Rp13.500
- NJW Dress Premium Alia Gamis Wanita Mewah Elegant Lebaran 2026 (`njw-dress-premium-alia-gamis`) — mulai Rp115.999–Rp119.999
- Gamis Dhelisa Abaya Lebaran 2026 Payet (`gamis-dhelisa-abaya-payet`) — mulai Rp127.800
- Kayla Dress Gamis Kondangan Tille Mix Brukat (`kayla-dress-gamis-kondangan-tille-brukat`) — mulai Rp80.000–Rp153.000
- Denara Dress Gamis Muslim Brukat Ceruty Babydoll (`denara-dress-gamis-brukat-ceruty`) — mulai Rp147.850–Rp179.850
- NJW Dress Premium Dina Gamis Wanita Mewah Elegant Lebaran 2027 (`njw-dress-premium-dina-gamis`) — mulai Rp129.999–Rp134.999
- Devarina Kinar Dress Syakila Premium Mix Brukat (`devarina-kinar-dress-syakila-brukat`) — mulai Rp122.784–Rp156.020
- Gamis Abaya Marbella Anti UV 2026 Payet Mutiara (`gamis-abaya-marbella-anti-uv-payet`) — mulai Rp123.675–Rp136.080
- Gamis Clarissa Bahan Silk Premium Luxury Busui Friendly (`gamis-clarissa-silk-premium`) — mulai Rp134.999–Rp144.999
- Mustika Gamis Florencia Dress Ceruty Premium Digital Printing (`mustika-gamis-florencia-ceruty-printing`) — mulai Rp160.999–Rp177.999
- Parayou Alina Gamis Set Hijab Free Cadar (`parayou-alina-gamis-set-hijab`) — mulai Rp141.048–Rp154.849
- Gamis Abaya Safwa Bordir Ceruty Babydoll (`gamis-abaya-safwa-bordir-ceruty`) — mulai Rp91.900–Rp255.000
- Gamis Amanda Rayon Twill Lengan Balon Kancing Busui (`gamis-amanda-rayon-twill-lengan-balon`) — mulai Rp101.430–Rp108.780
- Ainun Dress Kurung Syari Melayu Ceruty Babydoll (`ainun-dress-kurung-melayu-ceruty`) — mulai Rp99.999–Rp125.101
- Midi Dress Rayon Adem Bumil Busui Friendly (`midi-dress-rayon-adem-bumil-busui`) — mulai Rp119.500
- Gamis Mermaid Luvita Dress Velvet Brokat Payet Mutiara (`gamis-mermaid-luvita-velvet-brokat`) — mulai Rp124.900–Rp169.900
- Aurelia Abaya Mahogany Ceruty Babydoll Mix Swarovski (`aurelia-abaya-mahogany-ceruty-swarovski`) — mulai Rp120.000–Rp300.000
- Qudamah Thobe Ahsan Jubah Saudi Pria Kancing Snap (`qudamah-thobe-ahsan-jubah-saudi-pria`) — mulai Rp162.690–Rp265.500
- Jubah Pria Afshan Albarizi Bahan Bestway (`albarizi-jubah-pria-afshan-bestway`) — mulai Rp127.828
- Sambal Dapoer Sumedang Baby Cumi & Varian Lain (`sambal-dapoer-sumedang-baby-cumi`) — mulai Rp26.090–Rp27.600
- Mancuy Ceker Mercon Tanpa Tulang Lauk Siap Saji (`mancuy-ceker-mercon-tanpa-tulang`) — mulai Rp24.172–Rp39.438
- Sambal Cumi Cabe Ijo 120g Makbe (`sambal-cumi-cabe-ijo-makbe`) — mulai Rp27.948
- Eniqno Kemeja Pria Lengan Pendek Katun Linen Sage (`eniqno-kemeja-pria-lengan-pendek-katun-linen-sage`) — mulai Rp115.305
- Anesca Aluna Dress Sabrina Anti UV Brukat Swaroski (`anesca-aluna-dress-sabrina-anti-uv-brukat-swaroski`) — mulai Rp145.555–Rp165.555
- Gamis Abaya Set Outer Ceruty Babydoll Inner Sabrina Aksen Pita (`gamis-abaya-set-outer-ceruty-babydoll-inner-sabrina-pita`) — mulai Rp178.500
- Anjani Bag Tas Tenteng dan Selempang Wanita Sinsera (`anjani-bag-tas-tenteng-selempang-wanita-sinsera`) — mulai Rp69.000
- Mukena Dewasa Jumbo Premium Silk Renda Mewah Series Arunika (`mukena-dewasa-jumbo-premium-silk-renda-mewah-arunika`) — mulai Rp164.500
- Gamis Nayara Ceruty Digital Printing Busui Friendly (`gamis-nayara-ceruty-digital-printing-busui-friendly`) — mulai Cek harga & promo di Shopee
- Hanasui Next Level Butter Balm Tinted Lip Balm (`hanasui-next-level-butter-balm-tinted-lip-balm`) — mulai Rp30.200
- Cetaphil Daily Facial Cleanser (`cetaphil-daily-facial-cleanser-guardian`) — mulai Rp98.000
- Hanasui Power Retinol Expert Serum 20 ml (`hanasui-power-retinol-expert-serum-20ml`) — mulai Rp47.362
- Sonik Scents SkinNice Body Toner Merah 200 ml (`sonik-scents-skinnice-body-toner-merah-200ml`) — mulai Rp11.000
- Azzura Diamond Bright Sunscreen SPF 50 PA++++ 30 gr (`azzura-diamond-bright-sunscreen-spf50-30gr`) — mulai Rp36.300
- Wardah Facial Wash All Series (`wardah-facial-wash-all-series`) — mulai Rp20.500
- Glad2Glow Ultra Light Sunscreen Gel SPF 50 PA+++ (`glad2glow-ultra-light-sunscreen-gel-spf50`) — mulai Rp43.100
- Kahf Skin Energizing and Brightening Facial Wash 100 ml (`kahf-skin-energizing-brightening-facial-wash-100ml`) — mulai Rp43.500
- Wardah UV Shield Tinted Tone Up Sunscreen SPF 50 30 ml (`wardah-uv-shield-tinted-tone-up-sunscreen-spf50-30ml`) — mulai Rp64.000
- Wardah UV Shield Sunscreen Series SPF 50 PA++++ (`wardah-uv-shield-sunscreen-series-spf50`) — mulai Rp38.950
- Wardah Crystal Secret All Series Lengkap (`wardah-crystal-secret-all-series`) — mulai Rp23.000
- Hanasui Power Bright Expert Serum 20 ml (`hanasui-power-bright-expert-serum-20ml`) — mulai Rp27.700
- ICVC Lip Balm Rosy Lips Lip Therapy 7 g (`icvc-lip-balm-rosy-lips-therapy-7g`) — mulai Rp12.000
- Wardah UV Shield Sunscreen All Series (`wardah-uv-shield-all-series-sunscreen`) — mulai Cek harga & promo di Shopee
- Hanasui Tone Up Serum Sunscreen SPF 40 PA+++ (`hanasui-tone-up-serum-sunscreen-spf40`) — mulai Rp39.000
- Wardah UV Shield Bright-C Hydrating Sunscreen Serum SPF 35 PA+++ 40 ml (`wardah-uv-shield-bright-c-hydrating-serum-spf35`) — mulai Rp41.000
- Sonik Scents SkinNice AHA Face Toner 200 ml (`sonik-scents-skinnice-aha-face-toner-200ml`) — mulai Rp12.700
- Wardah UV Shield Acne Calming Sunscreen Moisturizer SPF 35 PA+++ (`wardah-uv-shield-acne-calming-sunscreen-spf35`) — mulai Rp33.250
- Sonik Scents SkinNice 7x Ceramide Moisturizer Gel 50 g (`sonik-scents-skinnice-7x-ceramide-moisturizer-gel`) — mulai Rp13.500
- Hangtag Aksesoris 100 Pcs Motif Lucu 5x6 cm (`hangtag-aksesoris-100pcs-motif-lucu`) — mulai mulai Rp12.000
- Hangtag Idul Fitri 25 Pcs Free Tali 8,5x4,5 cm (`hangtag-idul-fitri-25pcs-free-tali`) — mulai mulai Rp6.849
- Hangtag Idul Fitri 3 in 1 Premium 10 Pcs Rantai Bola (`hangtag-idul-fitri-3in1-premium-10pcs`) — mulai Rp12.000
- Hangtag Ultah Foto Anak Custom Bonus Rantai Premium (`hangtag-ultah-foto-anak-bonus-rantai-premium`) — mulai Rp20.200
- Hangtag Custom Logo Brand 1 Sisi Free Design (Citra Mandaka) (`hangtag-custom-logo-brand-1sisi-citra-mandaka`) — mulai mulai Rp180
- Hangtag Custom Logo 1 Sisi Label Baju Free Design (Citra Mandaka) (`hangtag-custom-logo-1sisi-label-baju-citra-mandaka`) — mulai mulai Rp111
- Hangtag 6x4 100 Pcs Custom Nama & Brand Olshop Motif Daisy (`hangtag-6x4-100pcs-custom-nama-brand-olshop`) — mulai Rp9.044
- Hangtag Kertas Penjepit Aksesoris ±100 Lembar Motif Korea (`hangtag-kertas-penjepit-aksesoris-100lembar`) — mulai mulai Rp7.999
- Payung Lipat Anti UV Korea (`payung-lipat-anti-uv-korea`) — mulai mulai Rp34.000
- Reiva Set Rok Jeans + Kemeja Katun Premium (`reiva-set-rok-jeans-kemeja-katun-premium`) — mulai Rp155.000
- Texania Panci Susu Saucepan 20 cm Anti Lengket Cream (`texania-panci-susu-saucepan-20cm-anti-lengket`) — mulai Rp66.833
- Floretta Dress Kondangan Gamis Pesta Mahogany Burgundy (`floretta-dress-kondangan-gamis-pesta-mahogany`) — mulai Rp195.000
- Tisu Jolly 200 Sheets Paket 5 Pcs (`tisu-jolly-200-sheets-paket`) — mulai mulai Rp37.000
- Jas Hujan Senwil Jaket Rok Wanita PVC Tebal (`jas-hujan-senwil-jaket-rok-wanita-pvc`) — mulai mulai Rp63.472
- Hijab Instan Khiban Bandana Two Tone Jersey (`hijab-instan-khiban-bandana-two-tone-jersey`) — mulai Rp21.780
- Hijab Khiban Khimar Bandana Rayon Viscose (Enuari) (`hijab-khiban-khimar-bandana-rayon-viscose-enuari`) — mulai mulai Rp50.150
- Shopello Kotak Bekal Lunch Box Stainless Motif Beruang (`shopello-kotak-bekal-lunch-box-stainless`) — mulai mulai Rp38.435
- Rinso Cair Sachet 1 Dus Isi 96 Sachet Kemasan Rp500 (`rinso-cair-sachet-1dus-96-sachet`) — mulai mulai Rp35.999
- Jas Hujan Gamis Wanita Premium Hoodie Waterproof Anti Rembes (`jas-hujan-gamis-wanita-premium-hoodie-waterproof`) — mulai Rp81.250
- Popok MamyPoko Pants X-tra Kering XL & L Promo (`popok-mamypoko-pants-xl-l-promo`) — mulai mulai Rp41.000
- Jas Hujan Setelan Anak Ransel Backpack Anti Sobek Anti Rembes (`jas-hujan-setelan-anak-ransel-backpack-bright-light`) — mulai Rp106.750
- Payung Lipat Mini Cantik Anti UV UPF 50+ Sarung + Tali (`payung-lipat-mini-cantik-anti-uv-upf50`) — mulai Rp55.500
- Cloudia Gamis Syar'i Jumbo Tangan Renda Variasi Mewah (`cloudia-gamis-syari-jumbo-tangan-renda`) — mulai Rp121.000 (foto belum ada)
- Wardah Lightening Cream Day Cream / Night Cream (`wardah-lightening-cream-day-night-cream`) — Rp27.682 (foto belum ada)
- Jaket Hade Pria Tren Terbaru Casual (`jaket-hade-pria-tren-terbaru-casual`) — mulai Rp135.000 (foto belum ada)
- Rok Panjang Wanita Drill Cargo Adventure Rok Hijab Casual Kekinian All Size (`rok-panjang-wanita-drill-cargo-adventure`) — Rp175.000 (foto belum ada)
- Panci Portable Listrik Multifunctional Lapisan Teflon 450 Watt (`panci-portable-listrik-multifunctional-teflon-450watt`) — mulai Rp58.000 (foto belum ada)
- Kotak Bekal Stainless 2 Tingkat Stainless Steel 304 / Lunch Box Vacuum Sup Dengan Sendok Stainless (`kotak-bekal-stainless-2-tingkat-304`) — mulai Rp39.600 (foto belum ada)
- Rak Troli Dapur 4 Susun Serbaguna Beroda Rak Penyimpanan Portable Organize Kamar Mandi (`rak-troli-dapur-4-susun-beroda`) — mulai Rp13.900 (foto belum ada)
- Kain Lap Microfiber Multifungsi 30x30 cm Kain Lap Motor Mobil Dapur Rumah Cleaning (`kain-lap-microfiber-30x30`) — mulai Rp12.000 (foto belum ada)
- Botol Tumbler 900ml Stainless Steel Tahan Panas Dingin (`botol-tumbler-900ml-stainless`) — mulai Rp63.990 (foto belum ada)
- Alat Press Bawang Putih Bulat Garlic Presser - Penghancur Bawang Parutan Bawang (`alat-press-bawang-putih-bulat`) — mulai Rp11.288 (foto belum ada)
- Rak wastafel plastik rak dapur serbaguna tempat sabun portable dengan holder kain (`rak-wastafel-plastik-tempat-sabun`) — mulai Rp10.900 (foto belum ada)
- Karpet Bulu Rasfur Tebal 5mm 150x100 Daswol (`karpet-bulu-rasfur-150x100`) — mulai Rp36.923 (foto belum ada)
- INDO PACKAGING Alumunium Foil Tray BX 4381 Ekonomis Cup Tutup Pisah (`indo-packaging-aluminium-foil-tray-bx4381`) — mulai Rp620 (foto belum ada)
- Sabun Cuci Piring 1 Liter (`sabun-cuci-piring-1-liter`) — mulai Rp11.000 (foto belum ada)
- Piring Rotan Plastik 12 PCS (1 Lusin) BPA Free (`piring-rotan-plastik-12-pcs`) — mulai Rp15.898 (foto belum ada)
- Gorden Kolong Dapur Tinggi 50-90 Lebar 120cm Bahan Katun Polos Embos Tebal 100gsm (`gorden-kolong-dapur-katun-embos`) — mulai Rp17.999 (foto belum ada)
- Remdin Rak Sepatu X Rak Sepatu Susun Rak Sendal Serbaguna Plastik (`remdin-rak-sepatu-susun`) — mulai Rp11.700 (foto belum ada)
- Sonic Cleaner Pembersih Serbaguna Green Tea Cairan Pembersih Kulkas Kompor Peralatan Dapur Rumah Tangga (`sonic-cleaner-pembersih-green-tea`) — mulai Rp9.900 (foto belum ada)
- Paket Isi 6 Mangkok Bowl Microwave Tahan Panas Anti Pecah (`paket-6-mangkok-bowl-microwave`) — mulai Rp8.999 (foto belum ada)
- Set Isi 12 PCS Melamin Tebal 4 Piring Makan 4 Mangkuk Bakso 4 Gelas Minum Melamin Terlaris SNI (`set-12-pcs-melamin-tebal`) — mulai Rp29.000 (foto belum ada)
- Rinso Cair 500an Isi 96 Pcs Sachet 20gr Rentengan (`rinso-cair-botolan-500an-isi-96`) — mulai Rp10.400 (foto belum ada)
