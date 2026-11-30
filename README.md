# ✈️ flight-search-id

Agen travel pribadi untuk orang Indonesia: cari tiket pesawat via Google Flights (harga Rupiah, maskapai lokal, zona WIB/WITA/WIT, tiket terpisah lewat hub KUL/SIN yang sering lebih murah dari kota kecil), lalu susun itinerary, hotel, rute harian, budget, dan visa.

Fork dari [skillhq/flight-search](https://github.com/skillhq/flight-search) (MIT). Alur travel planner terinspirasi dari [infometa/travel-planning](https://www.skillsdirectory.com/skills/infometa-travel-planning).

## Contoh

- "cari tiket Jakarta ke Bali PP 19–27 Des, 2 dewasa 1 anak"
- "tiket termurah Padang ke Bangkok 10 Feb"
- "Surabaya ke Tokyo sekali jalan, bandingkan ekonomi dan bisnis"
- "rencanain trip 6 hari ke Yunnan bulan Oktober, berdua, budget hemat, makanan halal"

## Isi repo

- `SKILL.md`: cari tiket (Google Flights), histori harga, tanggal fleksibel, split ticket, bagasi, pantau harga
- `references/travel-planning.md`: travel planner (itinerary, hotel & Airbnb, kereta China, rute, budget, keluarga/rombongan, visa WNI, timeline booking)
- `scripts/airbnb_search.py`: cari Airbnb dalam Rupiah (tanpa install, tanpa login), port dari [Olafs-World/airbnb-search](https://github.com/Olafs-World/airbnb-search) (MIT)
- `references/packing-list.md`: packing list per iklim & aktivitas (termasuk umroh)
- `references/interaction-patterns.md`: cara isi form Google Flights manual

## Butuh

[agent-browser](https://github.com/vercel-labs/agent-browser) (`npm i -g agent-browser`), atau tool browser lain di agent kamu.

## Pasang

Semua agent (Claude Code, Codex, dll.):

```bash
npx skills add https://github.com/chandrunk/flight-search-id --skill google-flights-id
```

Atau manual untuk Claude Code:

```bash
git clone https://github.com/chandrunk/flight-search-id ~/.claude/skills/google-flights-id
```

## Fitur

- Harga Rupiah dan penjual lokal (Traveloka, Agoda, Trip.com) lewat `gl=ID&curr=IDR`
- Paham bahasa sehari-hari: "PP", "sekali jalan", "tgl 19–27 Des", "2 dewasa 1 anak", mudik, umroh
- Nama kota → kode bandara (Jogja→YIA, Labuan Bajo→LBJ, Bandung→KJT/BDO, ...)
- Jam lokal WIB/WITA/WIT, nama maskapai dirapikan
- Cek tiket terpisah via KUL/SIN/CGK dari kota kecil, lengkap dengan peringatan risikonya
- Cari tanggal termurah kalau jadwal fleksibel (Date grid + verifikasi ulang)
- Histori harga 60 hari + penilaian murah/wajar/mahal dari Google
- Pantau harga harian (opsional), kabari hanya kalau turun ≥5%
- Travel planner ala agen travel: itinerary per hari, shortlist hotel per kota, rute harian yang efisien (link Google Maps, nama Mandarin untuk China), budget Rupiah, visa untuk paspor Indonesia, pengingat booking H-90 s/d H-7, packing, versi WhatsApp
