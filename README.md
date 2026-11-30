# ✈️ flight-search-id

Skill agent untuk cari tiket pesawat dari Indonesia via Google Flights: harga Rupiah, nama kota lokal, maskapai Indonesia, zona WIB/WITA/WIT, dan cek tiket terpisah lewat hub (KUL/SIN) yang sering lebih murah dari kota kecil.

Fork dari [skillhq/flight-search](https://github.com/skillhq/flight-search) (MIT). Alur travel planner terinspirasi dari [infometa/travel-planning](https://www.skillsdirectory.com/skills/infometa-travel-planning).

## Contoh

- "cari tiket Jakarta ke Bali PP 19–27 Des, 2 dewasa 1 anak"
- "tiket termurah Padang ke Bangkok 10 Feb"
- "Surabaya ke Tokyo sekali jalan, bandingkan ekonomi dan bisnis"
- "rencanain trip 6 hari ke Yunnan bulan Oktober, berdua, budget hemat, makanan halal"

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
- Travel planner: itinerary per hari, budget Rupiah, visa untuk paspor Indonesia, timeline booking, packing, versi WhatsApp
