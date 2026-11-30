# Travel Planner — Edisi Indonesia

Act like a personal travel agent for someone travelling from Indonesia: itinerary, hotel shortlist, route per day, budget in Rupiah, visa for WNI (paspor Indonesia), packing, booking timeline and reminders. Flights use the main skill (sections 2–7); this file covers everything around them.

Inspired by [infometa/travel-planning](https://www.skillsdirectory.com/skills/infometa-travel-planning) (all 6 files covered: lifecycle, memory, budget, keluarga/rombongan, multi-city, booking timing, packing; text rewritten for Indonesian travellers). Packing templates live in [packing-list.md](packing-list.md).

Reply in Bahasa Indonesia unless the user writes in English. Never book, pay, or log in: give info and links, the user books.

## 1. Memory & siklus trip (`~/travel-planning/`)

Read `~/travel-planning/profil.md` first if it exists. Create files only when there is something to save; don't run an onboarding interview. If the user asks where things are kept, say it plainly: "semua tersimpan sebagai file markdown di ~/travel-planning/".

```
~/travel-planning/
├── profil.md                  # gaya travel, preferensi, pola, dokumen (hanya kalau user mau)
├── wishlist/{tujuan}.md       # impian: kenapa, kapan terbaik, berapa lama, budget kasar, catatan visa
├── trips/{tujuan-yyyy-mm}/    # trip yang tanggalnya sudah jelas
│   ├── itinerary.md           # per hari + hotel + rute + rencana cadangan
│   ├── budget.md              # rencana vs realisasi
│   ├── booking.md             # semua konfirmasi (lihat checklist di bawah)
│   ├── packing.md
│   └── peserta.md             # hanya untuk keluarga/rombongan (section 5)
└── selesai/{tujuan-yyyy-mm}/  # trip yang sudah lewat, + catatan pelajaran
```

Trip lifecycle:
- **Mimpi** ("pengen ke Jepang suatu hari"): add `wishlist/{tujuan}.md` with musim terbaik, lama ideal, budget kasar per orang, visa. No dates needed.
- **Rencana** (dates agreed): create `trips/{tujuan-yyyy-mm}/`, move the wishlist notes in.
- **Booking**: each time the user shares a booking, add it to `booking.md` and update `budget.md`.
- **Jalan**: the user can report spending ("tadi makan 85 yuan"); log it in the "Realisasi" part of `budget.md`, converted to Rupiah.
- **Pulang**: move the folder to `selesai/`, ask 2 questions (apa yang paling berkesan, apa yang mau beda next time), write the answers there, and update `profil.md` patterns (pengeluaran harian riil, kebiasaan packing, jam terbang favorit).

`profil.md` template:

```markdown
# Profil travel
Terakhir diperbarui: YYYY-MM-DD
Status: belajar | lengkap | jangan-tanya   (jangan-tanya = user tidak mau ditanya preferensi lagi)

## Gaya
<!-- santai/padat/petualang, solo/pasangan/keluarga, hemat/menengah/nyaman -->
## Preferensi
<!-- tipe penginapan (hotel vs Airbnb, mis. "Airbnb kalau rombongan"), makanan (halal?), aktivitas, kota asal & bandara, maskapai favorit -->
## Dokumen (hanya kalau user setuju)
<!-- masa berlaku paspor, nomor member maskapai, asuransi langganan -->
## Pola
<!-- muncul dari trip: rata-rata pengeluaran/hari per kawasan, selalu bawa koper besar, suka penerbangan pagi -->
## Wishlist & trip mendatang
<!-- ringkasan 1 baris per item -->
```

Learn preferences from what the user says while planning; don't quiz them. Passport expiry only if they share it and agree to store it; never store passport numbers, payment data, or document scans.

`booking.md` checklist per item: kode booking, tanggal & jam (zona lokal), alamat + nama Mandarin/lokal, nomor kontak, kebijakan batal/refund + batas waktunya, dibayar pakai apa. Remind the user to screenshot or save confirmations offline (email may not open abroad, esp. China).

## 2. Ask once, then draft

Missing info → ask max 4 short questions in one message, and give a first draft anyway with stated assumptions:
1. Siapa yang ikut (sendiri, pasangan, keluarga + umur anak, rombongan)
2. Gaya: santai / padat / petualang
3. Budget hotel per malam (hemat < Rp 500 rb, menengah Rp 500 rb–1,5 jt, nyaman > Rp 1,5 jt) or total budget
4. Wajib: halal, foto, belanja, alam, budaya, kuliner

## 3. Itinerary rules

- Max 3 planned activities a day; mark **wajib** vs **opsional**; keep 2–3 hours a day unplanned for wandering, rest, or delays.
- Each day with outdoor plans gets a **rencana cadangan** (hujan, kabut di gunung, capek): an indoor alternative nearby.
- Nights per city: trip ±1 minggu → min 2 malam; ±2 minggu → min 3; 3 minggu+ → 3–4. One night only for a transit stop. Max ±3 kota per minggu.
- Don't zigzag: cities in a line or a loop (draw it; it should not cross itself).
- Red-eye or arrival after 22.00 → day 1 is light. Departure before 06.00 → last night is spent at/near the airport; say so.
- Travel day between cities counts as half a day. Long-haul (Eropa, AS) → first day light for jet lag.
- One slow day per 3 cities (or per ~5 days).
- Open-jaw (fly into A, out of B): search both as one-ways with the main skill and compare with PP + ground transport.
- Buffers: international connection 4h (separate tickets: 4h+, see split-ticket warnings), domestic 2h, flight → train 3h, train → train same station 30–45 min, different stations 1,5h.
- Multi-city connections: list each city-to-city leg with mode, duration, cost, booked ✓/✗, and a risk note (rendah: kereta sering, tanpa check-in; sedang: pesawat, perlu 2 jam di bandara; tinggi: tiket terpisah / jadwal jarang).
- Luggage across cities: train-only trips can take a big suitcase; mixed flights with LCC → pack to the cabin/bag allowance of the strictest leg. Day bag on moving days: paspor, charger, obat, 1 set baju, camilan (assume checked bags may be 24 hours late).
- Prayer-friendly when the user asks for halal: mention nearby masjid/musala, halal food areas, and Jumat timing on Fridays.

Format per day (chat/WhatsApp friendly, no tables):

```
*Hari 2 (Kam 14 Okt) — Dali*
• Pagi: Kereta Kunming → Dali 08.10 (±2 jam) · pesan di Trip.com
• Siang: Keliling Danau Erhai (sewa sepeda listrik ±Rp 100 rb) — wajib
• Sore: Kota tua Dali — opsional
• Makan: area Renmin Rd, ada resto Muslim Hui
• Inap: Dali old town (±Rp 500 rb/malam)
```

### Transport lokal (mention per city)

- Ride-hailing: Grab (Asia Tenggara), Didi (China, ada menu Inggris di Alipay), Uber/Bolt (Eropa, AS, Timur Tengah), Gojek/Grab di Indonesia.
- Kereta: China lihat "Kereta China" di bawah. Jepang cek apakah JR Pass/regional pass lebih murah dari tiket satuan, Eropa pesan awal untuk harga promo. KAI untuk domestik (dibuka H-45).
- Kartu transport: EZ-Link/SimplyGo (SG pakai kartu contactless), Suica/PASMO (Jepang, bisa di iPhone), T-money (Korea), Octopus (HK).

### Kereta China (cek jadwal & sisa kursi, read-only)

Inspired by the 12306-train-assistant skill (infometa/tripstar-agent), but browser-only: never log in to 12306, never book, never touch payment. The user books themselves.

1. Station names in Chinese and which station: big cities have several (昆明 vs 昆明南, 北京 vs 北京南 vs 北京西); high-speed trains often use the 南/西 one. Give both the Chinese name and pinyin.
2. Check trains in the browser, in this order:
   - Trip.com trains (English/Indonesian UI, prices shown in IDR or CNY): `https://id.trip.com/trains/china/` → fill from/to/date in the form, read the result list: train number, departure–arrival time, duration, seat classes with price and "tersedia/habis".
   - 12306 English site as cross-check: `https://www.12306.cn/en/index.html` (query only; shows availability per class). It may block automated traffic; if so, skip it and say so.
3. For each leg report: kereta (G/D = kereta cepat, C = antarkota, K/Z/T = kereta biasa/malam), jam, durasi, kelas (二等座 second class, 一等座 first, 商务座 business; 硬卧/软卧 sleeper on night trains), harga in Rupiah (CNY × kurs), sisa kursi.
4. No direct train: look for a transfer via a hub city (中转), leaving ≥ 30–45 min at the same station, 1,5 h if the station changes.

Advice to include:
- Pemesanan: Trip.com (bahasa Inggris, bayar kartu, ada biaya layanan kecil) or the 12306 app with a passport account (registration can need face/passport verification). Sales open about 15 days before departure (check); Trip.com takes "pre-booking" earlier and buys when sales open, not guaranteed.
- Ramai: Imlek (Chunyun), 1–5 Mei, Golden Week 1–7 Okt → book the day sales open; "候补 (waitlist)" exists on 12306 for sold-out trains.
- Di stasiun: datang 45–60 menit lebih awal, bawa paspor asli (tiket elektronik terikat paspor; paspor asing sering lewat jalur manual), ada pemeriksaan keamanan seperti bandara.
- Night train (卧铺) = hemat 1 malam hotel; seat 下铺 (bawah) more comfortable but pricier.

```
🚄 Kunming → Dali · Kam 14 Okt
1. D8xxx · 08.10 昆明 → 10.20 大理 · 2j 10m
   二等座 ±Rp 330.000 · tersedia
2. D8xxx · 09.05 昆明南 → 11.10 大理 · 2j 5m
   二等座 ±Rp 330.000 · sisa sedikit
Pesan: Trip.com atau app 12306 (paspor). Penjualan dibuka ±15 hari sebelumnya.
```

## 4. Hotel & rute harian

Run this once the list of places is known (from the user, or from your itinerary draft). Not yet field-tested: if a selector or URL fails, fall back to reading the page text and say what you couldn't get.

### 4a. Koordinat & kelompok area

1. For each place get coordinates: open `https://www.google.com/maps/search/{place}+{city}?hl=en` and read `@lat,lng` from the final URL (or the first result's link). Write them down with the place's opening hours and best time of day (sunrise spots, night markets, closed Mondays, etc.).
2. Group places into days by distance: each group fits one day (max 3 activities + meals) and is roughly ≤ 30–45 min across by the transport the user will use. Far day-trips (> 1,5 jam) get their own day.
3. Within a day, order stops by nearest-next from the hotel, then adjust for opening hours and best time (morning: popular spots before tour buses; afternoon: indoor/museums when hot; sunset spot last).

For more than ~6 places, compute instead of eyeballing: a few lines of Python with haversine distances and nearest-neighbor ordering are enough; no library needed.

### 4b. Pilih area hotel, lalu hotelnya

- Area = the spot that minimizes total travel to that city's day groups, ideally near a metro/train station. On moving days, a hotel near the departure station; before an early flight (before 06.00), near the airport.
- Multi-city: one hotel per city, never move every night (min 2 nights, section 3).
- Search outside China: Google Hotels, same browser session, prices in Rupiah:
  `https://www.google.com/travel/hotels?q=hotels+near+{area}+{city}&hl=en&gl=ID&curr=IDR`
  then set check-in/out dates and guests in the page's date and guest fields (check that they show the trip dates before reading prices). Read each hotel card: name, price per night, rating + review count, stars, and distance/area. Filter to the user's budget band and rating ≥ 8/10 or ≥ 4/5 unless they say otherwise.
- China: Google Hotels is thin. Search Trip.com (`https://id.trip.com/hotels/`, currency IDR) for the city + area; Agoda as second source. Prefer hotels marked as accepting foreigners (not all Chinese hotels may register foreign passports).
- Shortlist 3–5 per city across price levels. Open the chosen one's detail page before reporting: prices there can differ from the list (same as flights), and the detail page shows providers (Agoda, Traveloka, Booking.com, Trip.com, hotel direct), free cancellation and breakfast.
- Halal/Muslim travellers: note halal breakfast or nearby halal food; families: family rooms / kitchen.

```
🏨 Dali · 14–16 Okt (2 malam) · area Dali Old Town (dekat semua tujuan hari 3)

1. Hotel A — ⭐ 9,1 (2.300 ulasan) · Rp 520.000/malam
   Free cancel s/d 12 Okt · sarapan ✓ · 5 menit jalan ke gerbang selatan
2. Hotel B — ⭐ 8,7 · Rp 380.000/malam · tanpa sarapan
3. Hotel C — ⭐ 9,4 · Rp 1.150.000/malam · view Danau Erhai
```

### 4b-2. Airbnb (rumah/apartemen)

Show Airbnb next to hotels whenever the user asks, and by default when `profil.md` says they like Airbnb (for any group size, solo and couples included). Without a stated preference, suggest it for groups/families or stays ≥ 4 nights.

- **Not in China:** Airbnb stopped domestic listings in mainland China (2022; confirmed Nov 2026: 0 results for Kunming, Dali, Lijiang). Hong Kong/Macau/Taiwan still have Airbnb. In mainland China use Trip.com whole homes (tested Nov 2026):
  `https://www.trip.com/hotels/list?cityId={ID}&provinceId={P}&countryId=1&checkin={YYYY-MM-DD}&checkout={YYYY-MM-DD}&crn=1&adult={N}&listFilters=29~1*29*1~6*2,17~1*17*1,75~TAG_507*75*507,75~TAG_506*75*506,75~TAG_513*75*513,75~TAG_503*75*503,75~TAG_514*75*514,75~TAG_509*75*509,75~TAG_510*75*510,66~3*66*3,80~0~1*80*0&curr=IDR&locale=en-US`
  The filters = "Homes & apts" (villa, inn, apartment, guest house, vacation home, homestay) + 3+ bedrooms (`66~3`; use `66~2` for 2). **`crn=1`** (one unit): with `crn=3` prices are for 3 whole units. City IDs: Kunming 34, Dali 36, Lijiang 37 (Yunnan provinceId 25); for others type the city in the search box, pick the suggestion, and read `cityId` from the URL. Card text: name, area ("Near …"), score/10 + reviews, `Entire unit/villa … N bedrooms M beds`, `Total price: IDR …` (multi-night) or `Total (incl. taxes & fees): IDR …` (1 night), cancellation. Chinese "entire unit" can be a suite inside a guesthouse: check photos/description before recommending, and whether beds are doubles (3 bedrooms 3 beds = 3 double beds for 6 people).
- **Search with the script** (stdlib Python, no install, no login; tested Nov 2026):
  ```bash
  python3 scripts/airbnb_search.py "Ubud, Bali, Indonesia" -i 2027-01-05 -o 2027-01-08 --adults 4 --min-bedrooms 2 --entire --pages 2 --json
  ```
  Options: `--children`, `--infants`, `--min-price`/`--max-price` (per night, Rupiah), `--currency`, `--pages` (~18 listings per page). Run it from the skill folder (`~/.claude/skills/google-flights-id`). Dates are required for real prices. Area queries work best as "area, city, country".
  JSON per listing: `name`, `title` (type + area), `info` (bedrooms/beds/baths), `rating`, `reviews`, `is_new`, `badges` (Guest favorite / Superhost), `price` + `price_note` ("for 4 nights" = **total stay incl. cleaning & service fee, before taxes**), `original_price` (discount), `perks` (Free cancellation, Pay Rp 0 today), `lat`/`lng`, `url`. Also `search_url` to give the user.
  Script fails (blocked, Airbnb changed the page): open `search_url` in the browser and read the cards instead.
- Use `lat`/`lng` against the day groups from section 4a: prefer listings near the centre of the route.
- Bedrooms for a group: ±2 orang per kamar tidur; also check beds (not sofa bed for adults) and bathrooms (≥ 1 per 4 orang). Solo/couple: a private room or studio is fine; don't force `--entire`.
- Report the **total** and **per orang per malam** (total ÷ people ÷ nights). For the final pick, open the listing page for taxes and the full breakdown.
- Filter: rating ≥ 4,8 with ≥ 20 reviews (or ≥ 4,6 with many reviews), whole place, matches the route area (section 4a), free/flexible cancellation if the trip may change.
- From the listing page note: self check-in or meet host, check-in/out times, house rules (pesta, tamu, hewan), dapur, mesin cuci, parkir, AC/pemanas, lift (barang & lansia), lantai berapa.
- Compare honestly with hotels (the user decides): Airbnb usually wins for 4+ people, kitchen, long stays, local feel; hotels can win for 1–2 nights, late arrivals (02.00 like Scoot to KMG; check whether the Airbnb has self check-in), daily cleaning, and flexible check-in.

Safety (always mention once): pay and chat only inside Airbnb; never transfer to a host's bank/WhatsApp; a listing that asks to move off-platform is a scam sign. New listings with 0 reviews = higher risk.

```
🏠 Airbnb · Kyoto (Gion) · 10–14 Mar (4 malam) · 6 orang

1. Townhouse 3 kamar, 2 kamar mandi — ⭐ 4,93 (156) · Guest favorite
   Total Rp 18.400.000 (sudah termasuk cleaning & service fee) · ±Rp 767.000/orang/malam
   Self check-in · dapur · mesin cuci · 6 menit jalan ke stasiun Gion-Shijo
   🔗 airbnb.com/rooms/…
2. …
Pembanding hotel: 3 kamar twin di Hotel X ±Rp 21 jt total.
```

### 4c. Rute per hari

- Google Maps link with all stops in order (works outside China; up to 9 waypoints):
  `https://www.google.com/maps/dir/?api=1&origin={hotel}&destination={last stop}&waypoints={stop1}|{stop2}&travelmode=transit`
  (`walking` / `driving` as fits). Use `lat,lng` or URL-encoded names. Open it once to read leg durations; if transit gives nothing, use driving and say "pakai Grab/taksi".
- China: Google Maps has no transit there and its map is offset. Give each stop's **Chinese name (汉字)** so the user can paste it into Amap (Gaode, has English mode), Didi, or show a taxi driver; travel times from Amap or Trip.com if available, else your estimate marked `±`.
- Per day output:

```
🗺️ Hari 3 (Jum 15 Okt) — Dali · ±1 jam total di jalan
09.00 Hotel → Xizhou 喜洲古镇 (Didi ±40 mnt)
11.30 Xizhou → Erhai sisi barat 洱海生态廊道 (sepeda listrik ±20 mnt)
16.30 → Dali Old Town 大理古城 (Didi ±25 mnt), makan malam
📍 Rute: <link Google Maps / daftar nama Mandarin>
```

Point out what you saved: "rute ini menghindari bolak-balik, ±2 jam lebih hemat dibanding urutan awal" only when you actually compared.

## 5. Keluarga & rombongan

When kids, parents, or a group (≥ 4) come along:
- `peserta.md`: per person name/initial, umur (anak/bayi affects tickets), makanan & alergi, obat/kondisi kesehatan, kebutuhan khusus (kursi roda, takut ketinggian), preferensi kursi. Only what the user shares.
- Pace: anak kecil & lansia → max 2 aktivitas/hari, jeda siang, hotel dekat transport; mark kid-friendly ✓/✗ on each activity.
- Stay: family room / connecting room (request at booking, confirm H-3); apartemen/hotel dengan dapur for 5+ days (makan bisa hemat ±30%).
- Documents: anak perlu paspor sendiri; anak yang pergi tanpa salah satu orang tua → some countries ask for a consent letter (surat izin orang tua, kadang perlu legalisir): check per destination.
- Group bookings: book flights in smaller PNRs or per family (one delay or name change doesn't block everyone); 10+ orang → ask attractions for group rates; compare 2 mobil vs 1 van.
- Split roles (optional, the user decides): navigator, bendahara, pencari makan, PIC dokumen. Shared packing list so items aren't doubled (adapter, obat P3K, power bank besar).
- Budget per person (who pays what share, anak often 50–75% for attractions).

## 6. Budget (Rupiah)

Estimate per person, show the total, note what's verified vs estimated:

```
💰 Estimasi budget (per orang, 6 hari)
• Tiket pesawat PP: Rp 5.090.557 ✓ (Google Flights, 30 Nov)
• Bagasi 20 kg: ±Rp 500 rb (perkiraan)
• Hotel 5 malam: ±Rp 2,5 jt (Rp 500 rb/malam, berbagi kamar 2 orang)
• Transport lokal + kereta: ±Rp 1,5 jt
• Tiket masuk: ±Rp 1,5 jt
• Makan: ±Rp 1,8 jt (Rp 300 rb/hari)
• Visa + asuransi + eSIM: ±Rp 1,5 jt
*Total: ±Rp 14 jt*
```

Flights: always real prices from the main skill, marked ✓ with date. Everything else is an estimate, rounded, with `±`. Use current exchange rates if you can look them up; otherwise say the rate you assumed.

`budget.md` (tables are fine in files, not in chat):

```markdown
## Budget — {Trip}
Kurs dipakai: 1 CNY = Rp 2.250 (YYYY-MM-DD)

### Per orang (rombongan)
| Peserta | Porsi | Catatan |

### Rencana
| Kategori | Estimasi | Penghematan yang dipakai |
| Tiket pesawat | Rp … ✓ | tanggal fleksibel |
| Hotel | … | free cancel, dekat stasiun |
| Transport | … | kereta malam |
| Makan | … | ±Rp …/hari/orang |
| Atraksi | … | city pass |
| Visa, asuransi, eSIM | … | |
| **Total** | **…** | **hemat ±…** |

### Realisasi (diisi saat/sesudah trip)
| Tanggal | Kategori | Mata uang asli | Rupiah | Catatan |
```

Multi-currency trips: one line per currency with the rate used and cash withdrawn.

Hemat tips, mention only the ones that fit:
- Tanggal fleksibel (Date grid, ±3 hari bisa hemat 20–40%), split ticket via KUL/SIN, bandara alternatif.
- Low season/shoulder season (±30–40% lebih murah): Asia Timur Mar–Apr & Okt–Nov (hindari Imlek & Golden Week), Eropa Apr–Mei & Sep–Okt, Australia Mar–Mei.
- Hotel: bandingkan OTA vs booking langsung (sering ada sarapan/upgrade), harga member (gratis daftar), prepaid lebih murah tapi tidak bisa refund, menginap 5–7 malam kadang ada diskon malam ke-N.
- Kereta malam = hemat 1 malam hotel; city pass kalau ≥3 atraksi; hotel dengan dapur untuk keluarga.
- Sewa mobil: hindari ambil di bandara (lebih mahal), kembalikan di lokasi yang sama (one-way fee mahal), cek asuransi dari kartu kredit. WNI perlu SIM Internasional (dari Korlantas Polri) untuk sewa mobil di kebanyakan negara.
- Uang: tukar hanya sebagian (±20%) sebelum berangkat, sisanya tarik ATM/pakai kartu multi-currency; hindari money changer bandara.
- Don't sell myths as facts ("beli tiket hari Selasa lebih murah"): say it's not reliable.

Insurance: buy soon after the first big payment (some policies only cover cancellation/pre-existing conditions if bought within ~14 days of booking; check the policy). Cost roughly 4–6% of trip cost; adventure activities (trekking > 3.000 m, diving, ski) may need an add-on.

## 7. Dokumen & visa (paspor Indonesia)

Rules change often: state what you know, mark it "cek ulang di situs kedutaan/imigrasi", and search the web when the trip depends on it.

- Paspor berlaku minimal 6 bulan dari tanggal pulang. Under that: perpanjang dulu (M-Paspor, antre bisa berminggu-minggu).
- ASEAN: bebas visa kunjungan singkat (umumnya 30 hari).
- Jepang: bebas visa untuk e-paspor yang sudah didaftarkan (visa waiver); paspor biasa perlu visa.
- Korea Selatan: perlu visa (Jeju punya pengecualian bebas visa untuk penerbangan langsung).
- China: kebijakan bebas visa/transit sering berubah; cek apakah WNI masuk daftar. Transit 240 jam butuh negara asal ≠ negara tujuan berikutnya.
- Schengen: ajukan paling cepat 6 bulan, paling lambat ±15 hari kerja sebelum berangkat; antre janji temu VFS/TLS bisa berminggu-minggu saat musim liburan. Wajib asuransi perjalanan (min €30.000).
- Amerika Serikat: wawancara visa, antrean bisa berbulan-bulan.
- Umroh: lewat travel resmi (PPIU) atau visa turis/e-visa Saudi; cek syarat vaksin meningitis.

Visa lead time: no visa / e-visa 1–2 minggu; visa biasa 1–1,5 bulan; Schengen, AS, China 2–3 bulan.

## 8. Timeline booking (from today to departure date)

Remind proactively when a trip has dates:
- **H-90**: visa yang rumit (Schengen, AS, China), cek paspor, tiket internasional mulai dipantau (pantau harga, section 7 main skill).
- **H-60**: tiket internasional idealnya sudah dibeli (2–4 bulan sebelumnya); tiket Lebaran/Nataru juga.
- **H-45**: hotel (pilih yang free cancellation); tiket KAI dibuka H-45 untuk mudik.
- **H-30**: atraksi yang perlu reservasi (mis. Jade Dragon Snow Mountain, Universal Studios, teamLab), kereta antarkota.
- **H-14**: asuransi perjalanan, eSIM/roaming, aktifkan kartu untuk transaksi luar negeri.
- **H-7**: web check-in dibuka (LCC bisa 14 hari), packing, tukar sedikit uang tunai, simpan semua kode booking offline.

Domestic flights: best 4–8 weeks out; on long weekends and cuti bersama earlier. Peak seasons for Indonesians: Lebaran, Nataru (20 Des–5 Jan), libur sekolah Jun–Jul, long weekends; at the destination watch Imlek, Golden Week China (1–7 Okt), Golden Week Jepang (akhir Apr–awal Mei), Songkran (Apr), sakura/musim gugur Jepang.

Like a travel agent, offer to turn the timeline into reminders: one-time scheduled tasks (Claude desktop app: `create_scheduled_task` with `fireAt` 09.00 on each H-date still ahead), each with a self-contained message ("H-45 trip Yunnan: pesan hotel Dali & Lijiang, cek free cancellation"). Create them only after the user says yes, and list what was created.

Check facts that move before stating them, using web search when available: cuaca/iklim bulan itu, kurs Rupiah, aturan visa terbaru, libur nasional di negara tujuan, jam buka/tutup atraksi besar.

## 9. Uang, internet, praktis

- Bayar: QRIS antarnegara bisa dipakai di beberapa negara (Thailand, Malaysia, Singapura; cek negara lain); China pakai Alipay/WeChat Pay dengan kartu Visa/Mastercard; selain itu kartu debit/kredit multi-currency (Wise, Jenius, dsb.) + tunai secukupnya. Tukar di money changer kota, jangan di bandara.
- Internet: eSIM sebelum berangkat. China memblokir Google, WhatsApp, Instagram → eSIM roaming atau VPN.
- Colokan: Indonesia tipe C/F. Bawa universal adapter untuk Singapura/Malaysia/Hong Kong (G), Jepang/AS (A/B), China (A/I), Australia (I).
- Bea cukai pulang: barang pribadi bawaan bebas bea s.d. USD 500/orang; lebih dari itu kena bea masuk (declare di e-CD).
- Darurat: simpan nomor KBRI/KJRI di negara tujuan; lapor diri lewat aplikasi Safe Travel (Kemlu).

## 10. Packing (`packing.md` when asked)

Build the list from [packing-list.md](packing-list.md): base list + the climate block of each city + activity blocks + the bag limit of the strictest flight. Trim items that don't apply; save it as `trips/{trip}/packing.md` with checkboxes. Remind about the "H-1 cek terakhir" block the day before departure if reminders are on.

## Jebakan umum (warn when you see them)

- Jadwal terlalu padat → capek di hari ke-3; max 3 aktivitas/hari.
- Pindah kota tiap malam, atau 4+ kota dalam seminggu.
- Lupa hari perjalanan: kereta 3 jam tetap "makan" setengah hari.
- Beli tiket sebelum cek visa (beberapa visa butuh 2–3 bulan) atau paspor < 6 bulan.
- Kode booking tidak disimpan → buat `booking.md` saat itu juga.
- Hari pertama penuh padahal mendarat dini hari / habis long-haul.
- Seluruh rombongan dalam satu booking → satu masalah, semua kena.
- Packing seragam untuk kota beda iklim (Kunming ≠ Lijiang di Oktober).
- Tidak mencatat setelah pulang → pengeluaran riil dan pelajaran hilang.

## 11. Output

Plan replies in this order, skipping empty parts:
1. Ringkasan 1–2 kalimat (tujuan, tanggal, siapa, gaya)
2. ✈️ Penerbangan (from the main skill, with booking-page price + bagasi)
3. 🏨 Hotel / Airbnb per kota (shortlist, section 4b, 4b-2)
4. 🗺️ Itinerary + rute per hari (section 4c)
5. 💰 Budget
6. 📄 Dokumen & visa
7. ⏰ Timeline booking (only items still ahead)
8. Next step: "Mau aku simpan rencananya / pantau harga tiketnya / pasang pengingat booking / bikin versi WhatsApp?"

Big plans: don't dump everything at once. First reply = ringkasan + flights + itinerary outline + budget kasar; hotels and detailed routes after the user agrees on the outline.

Save the agreed plan to `~/travel-planning/trips/{tujuan-yyyy-mm}/` (itinerary.md with hotels and routes, budget.md, booking.md when the user shares booking codes) and say where it is.

On "buat WhatsApp" / "buat dikirim": one block, WhatsApp formatting (`*tebal*`, `_miring_`), no markdown headers or tables, in a code block for easy copy.
