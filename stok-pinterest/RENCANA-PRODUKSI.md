# Rencana Produksi Stok Foto — a91

Target Wandi (24 Des 2026): tiap link produk, 10 foto untuk masing-masing warna.
Contoh: 1 link 5 warna = 50 foto. Stok di repo `stok-pinterest/<slug-produk>/`,
dipakai bersama Pinterest + FB. Yang bikin stok a91 saja.

## Standar foto
- Hyperrealistis fotografi, seperti foto kamera sungguhan.
- Vertikal 2:3, resolusi minimal 2K, cek piksel sebelum simpan.
- Model wajib masker, hijab, tanpa teks overlay, kepala/kaki utuh.
- Warna persis varian katalog, produk tidak diubah bentuk/detailnya.
- Pose/latar/momen beda-beda tiap foto, tidak mengulang.
- Nama file: `<warna>-01.jpg` s.d. `<warna>-10.jpg`.

## Urutan kerja per link (satu-satu tuntas)
1. Ambil produk + link persis + daftar warna dari katalog (produk.json).
   Produk tanpa data warna: 10 foto warna sesuai foto produk, jangan mengarang warna.
2. Generate 10 foto warna pertama, cek visual: masker, warna cocok, produk cocok,
   kepala utuh, hyperrealistis. Yang gagal generate ulang, jangan disimpan.
3. Lanjut warna berikutnya sampai semua warna 10/10.
4. Catat di `stok.json`: produk, link, warna, jumlah foto, status belum dipakai.
5. Push repo. Baru lanjut link berikutnya.
6. Pemakaian: Pinterest pin dari stok ini (a93 upload), FB ambil dari stok ini,
   posting langsung jangan terjadwal. Status pemakaian dicatat di stok.json.

## Prioritas produk
1. Fashion muslimah yang sudah terbukti jalan di Pinterest/FB.
2. Produk fashion muslimah lain di katalog.
3. Non-fashion terakhir, model menyesuaikan produk.
Jangan produksi semua 198 sekaligus; selesaikan per link, laporkan tiap link tuntas:
nama produk, jumlah warna, total foto, bukti folder/push.

## Batas
- Jumlah tepat sesuai warna nyata, jangan menambah/mengurangi.
- Link wajib persis katalog, jangan mengarang.
- Berhenti dan lapor bila limit generate kena, jangan bakar kuota mengetes.
- Tiap hari masing-masing platform (Pinterest + FB) ada foto baru dari stok, jangan mengulang foto yang sama.

## Status per foto (wajib jelas)
Tiap foto dicatat sendiri di stok.json:
{file, produk, link, warna, pinterest: {sudah: false, tanggal: null, papan: null, url: null},
 fb: {sudah: false, tanggal: null, url: null}}
Foto yang sudah diposting ke Pinterest/FB ditandai + tanggal + URL postingan.
Ambil foto berikutnya yang belum diposting di platform itu, jangan mengulang.
Akun posting: Pinterest @salsaa9182, Facebook Page nsjxwt. Catat akun di status tiap foto.
