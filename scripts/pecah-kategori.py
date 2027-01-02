#!/usr/bin/env python3
"""Pecah produk.json jadi JSON per kategori + tag link klik web.

Jalankan dari root repo: python3 scripts/pecah-kategori.py
- data/kategori/index.json : daftar kategori + jumlah + file
- data/kategori/<slug>.json: hanya produk kategori itu
- Tiap produk memuat 2 link jelas: link_pendek (kiriman Wandi) dan
  link_olahan (an_redir + affiliate_id, TANPA sub_id; tim tambah tag sendiri).
- HTML web: href link pendek diganti link_olahan + sub_id khusus web
  (web-katalogwandi-<produk>-<kodetoko>-<kodeproduk>). Tag web tidak
  disimpan di JSON.
Produk tanpa link_olahan dilaporkan dan href-nya dibiarkan apa adanya.
"""
import json, pathlib, re, sys, urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent

def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

def link_pendek(p):
    if p.get("link_pendek"):
        return p["link_pendek"]
    tautan = p.get("tautan") or []
    return tautan[0] if tautan else p.get("link")

def kode_toko_produk(link_olahan):
    q = urllib.parse.parse_qs(urllib.parse.urlparse(link_olahan).query)
    origin = q.get("origin_link", [""])[0]
    m = re.search(r"-i\.(\d+)\.(\d+)", origin) or re.search(r"/(\d+)/(\d+)(?:\?|$)", origin)
    if m:
        return m.group(1), m.group(2)
    # ShopeeFood: tidak ada shopid/itemid, pakai merchantId/storeId dari origin
    oq = urllib.parse.parse_qs(urllib.parse.urlparse(origin).query)
    if oq.get("merchantId") and oq.get("storeId"):
        return oq["merchantId"][0], oq["storeId"][0]
    return None

def main():
    data = json.loads((ROOT / "produk.json").read_text())
    produk = data["produk"]
    tanpa_olahan, tanpa_pendek = [], []
    for p in produk:
        lp = link_pendek(p)
        if lp:
            p["link_pendek"] = lp
        else:
            tanpa_pendek.append(p["slug"])
        if not p.get("link_olahan"):
            tanpa_olahan.append(p["slug"])
        elif "sub_id=" in p["link_olahan"]:
            sys.exit(f"link_olahan {p['slug']} mengandung sub_id, harus tanpa tag")
    data["jumlah_produk"] = len(produk)
    (ROOT / "produk.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")

    per_kategori = {}
    for p in produk:
        per_kategori.setdefault(p["kategori"], []).append(p)
    out = ROOT / "data" / "kategori"
    out.mkdir(parents=True, exist_ok=True)
    for lama in out.glob("*.json"):
        lama.unlink()
    index = []
    for kategori in sorted(per_kategori):
        slug = slugify(kategori)
        isi = {
            "kategori": kategori,
            "slug_kategori": slug,
            "jumlah_produk": len(per_kategori[kategori]),
            "sumber": "https://katalog-wandi.pages.dev/produk.json",
            "catatan_link": "link_pendek = link kiriman Wandi; link_olahan = tanpa tag, tambahkan &sub_id=platform-username-produklengkap-kodetoko-kodeproduk sendiri",
            "produk": per_kategori[kategori],
        }
        (out / f"{slug}.json").write_text(json.dumps(isi, ensure_ascii=False, indent=2) + "\n")
        index.append({"kategori": kategori, "slug": slug,
                      "jumlah_produk": len(per_kategori[kategori]),
                      "file": f"data/kategori/{slug}.json",
                      "url": f"https://katalog-wandi.pages.dev/data/kategori/{slug}.json"})
    (out / "index.json").write_text(json.dumps({
        "jumlah_produk": len(produk), "jumlah_kategori": len(index),
        "sumber": "https://katalog-wandi.pages.dev/produk.json",
        "kategori": index}, ensure_ascii=False, indent=2) + "\n")

    # Link klik web: href pendek -> link_olahan + tag khusus web
    peta = {}
    for p in produk:
        if not p.get("link_olahan"):
            continue
        kode = kode_toko_produk(p["link_olahan"])
        if not kode:
            print("KODE TIDAK KETEMU:", p["slug"]); continue
        produk_lengkap = re.sub(r"[^a-z0-9]", "", p["slug"].lower())
        url_web = p["link_olahan"] + f"&sub_id=web-katalogwandi-{produk_lengkap}-{kode[0]}-{kode[1]}"
        for pendek in set((p.get("tautan") or []) + [p.get("link"), p.get("link_pendek")]):
            if pendek:
                peta[pendek] = url_web.replace("&", "&amp;")
    html_files = [ROOT / "index.html"] + sorted(ROOT.glob("produk/*/index.html")) \
        + sorted(ROOT.glob("kategori/*/index.html"))
    berubah = []
    for f in html_files:
        if not f.exists():
            continue
        teks = f.read_text(errors="ignore")
        baru = teks
        for pendek, url_web in peta.items():
            baru = baru.replace(f'href="{pendek}"', f'href="{url_web}"')
        if baru != teks:
            f.write_text(baru)
            berubah.append(str(f.relative_to(ROOT)))
    pathlib.Path("/tmp/katalog-html-berubah.txt").write_text("\n".join(berubah) + "\n")
    print(f"produk={len(produk)} kategori={len(index)} html_berubah={len(berubah)}")
    print("tanpa_link_olahan:", tanpa_olahan)
    print("tanpa_link_pendek:", tanpa_pendek)

if __name__ == "__main__":
    main()
