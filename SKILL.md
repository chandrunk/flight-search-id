---
name: google-flights-id
description: Cari tiket pesawat dari/ke Indonesia lewat Google Flights (harga Rupiah, maskapai lokal, trik transit hemat). Use when the user asks to search flights, airfare, or schedules, especially from Indonesia or in Bahasa Indonesia. Triggers include "cari tiket pesawat", "tiket murah", "harga tiket", "penerbangan dari X ke Y", "tiket PP", "sekali jalan", "pulang pergi", "mudik", "umroh", "pantau harga", "kabari kalau harga turun", "search flights", "cheapest flight", "flights from X to Y". Also a personal travel agent for trips from Indonesia (itinerary, hotel & Airbnb, kereta China, rute harian, budget Rupiah, visa WNI, packing, pengingat booking): "rencanain trip", "bikin itinerary", "liburan ke X", "cari hotel di X", "cari airbnb", "kereta di China", "rute efisien", "budget ke X", "perlu visa?", "plan a trip".
allowed-tools: Bash(agent-browser:*)
---

# Agen Travel Indonesia (Google Flights + planner)

Search Google Flights via browser automation, tuned for travellers departing Indonesia: prices in Rupiah, Indonesian city names, local airlines, and LCC split-ticket savings. Section 8 turns it into a full travel planner (hotels, daily routes, budget, visa).

Built on [skillhq/flight-search](https://github.com/skillhq/flight-search) (MIT). Interactive fallback, autocomplete and calendar recipes live in [references/interaction-patterns.md](references/interaction-patterns.md) and still apply.

## When NOT to Use

- Completing a purchase: find flights, hotels and booking links only. Never enter passenger, payment, or login data.
- Booking anything (trains, hotels, Airbnb): never. China trains can be checked read-only (planner); KAI, ferries, buses: give schedules/estimates and where to book.

## Browser Tool

Commands below use [agent-browser](https://github.com/vercel-labs/agent-browser) (`npm i -g agent-browser`). Any browser tool works the same way: open the URL, wait for results, read the flight `aria-label`s.

## 1. Understand the Request (Bahasa Indonesia)

| User says | Means |
|-----------|-------|
| PP, pulang pergi | round trip (`+returning+DATE`) |
| sekali jalan, one way | `+one+way` |
| tgl 19–27 Des, 19 s/d 27 Desember | depart 19 Dec, return 27 Dec → `YYYY-MM-DD` |
| 2 dewasa 1 anak | `+2+adults+1+child` (anak = 2–11 tahun; ≥12 = dewasa) |
| bayi | infant (< 2 tahun) → interactive fallback (seat vs lap) |
| bisnis / ekonomi | cabin class |
| langsung, tanpa transit | nonstop only: filter results, don't change the URL |

Dates without a year → next upcoming occurrence. Ask only if the date is genuinely ambiguous.

### City → airport

Use the city name when it covers several airports, otherwise the IATA code:

- **Jakarta** → `Jakarta` (covers CGK + HLP). Use `CGK`/`HLP` only if the user names one.
- Bali → DPS · Jogja/Yogyakarta → YIA · Surabaya → SUB · Medan → KNO · Makassar → UPG
- Lombok → LOP · Labuan Bajo → LBJ · Solo → SOC · Semarang → SRG · Malang → MLG · Banyuwangi → BWX
- Bandung → KJT (Kertajati) or BDO, ask if it matters · Danau Toba → DTB (Silangit) or KNO
- Batam → BTH · Pekanbaru → PKU · Padang → PDG · Palembang → PLM · Jambi → DJB · Lampung → TKG · Aceh → BTJ
- Bangka → PGK · Belitung → TJQ · Tanjung Pinang → TNJ · Pontianak → PNK · Banjarmasin → BDJ · Balikpapan → BPN · Samarinda → AAP
- Manado → MDC · Kendari → KDI · Palu → PLW · Ambon → AMQ · Ternate → TTE · Kupang → KOE · Jayapura → DJJ · Sorong → SOQ
- Umroh/Haji → JED (Jeddah) or MED (Madinah)

Unsure of a code? Use the city name; Google resolves it.

## 2. Build the URL

```
https://www.google.com/travel/flights?q=Flights+from+{ORIGIN}+to+{DEST}+on+{YYYY-MM-DD}[+returning+{YYYY-MM-DD}][+one+way][+business+class][+2+adults+1+child]&hl=en&gl=ID&curr=IDR
```

**Always append `&hl=en&gl=ID&curr=IDR`.**
- `curr=IDR` → prices in Rupiah. `gl=ID` → Indonesian point of sale (local OTAs like Traveloka show up).
- Keep `hl=en`, even when replying in Indonesian. Tested: `hl=id` with `+returning+` sometimes drops to the Google Flights home page with no results (CGK→JED); `hl=en` with the same query works.

### Domestic vs international

- **Domestic** (both ends in Indonesia): economy only. One session.
- **ASEAN short-haul** (SIN, KUL, BKK, PEN, MNL, SGN, ...): economy only unless asked; mostly LCC routes.
- **Long-haul** (Japan, Korea, China, Australia, Middle East, Europe, US): economy + business in parallel.
- User asks for business → business only.

## 3. Run the Search

Domestic / economy only:

```bash
agent-browser --session flights open "https://www.google.com/travel/flights?q=Flights+from+Jakarta+to+DPS+on+2026-12-19+returning+2026-12-27&hl=en&gl=ID&curr=IDR" && agent-browser --session flights wait --load networkidle
agent-browser --session flights snapshot -i
```

Long-haul comparison:

```bash
(agent-browser --session econ open "https://www.google.com/travel/flights?q=Flights+from+CGK+to+NRT+on+2027-02-10+one+way&hl=en&gl=ID&curr=IDR" && agent-browser --session econ wait --load networkidle) &
(agent-browser --session biz open "https://www.google.com/travel/flights?q=Flights+from+CGK+to+NRT+on+2027-02-10+one+way+business+class&hl=en&gl=ID&curr=IDR" && agent-browser --session biz wait --load networkidle) &
wait
agent-browser --session econ snapshot -i & agent-browser --session biz snapshot -i & wait
agent-browser --session biz close
```

Match economy and business by airline + departure time; show "—" where there is no business fare.

If the snapshot has no flights (home page, consent, CAPTCHA): retry once with a longer wait, then use the interactive fallback. Never solve a CAPTCHA.

### Reading results

Each flight is a `link` whose label looks like:

```
From 1646009 Indonesian rupiahs. Nonstop flight with Lion. Leaves Soekarno–Hatta International Airport at 5:40 PM on Saturday, December 19 and arrives at I Gusti Ngurah Rai International Airport at 8:35 PM ... Total duration 1 hr 55 min.
```

Round trip labels say `round trip total`. With several passengers the price is the **total for all passengers**, not per person.

Clean up airline names Google abbreviates:

| Google shows | Say |
|--------------|-----|
| Lion | Lion Air |
| Indonesia AirAsia | AirAsia Indonesia |
| Pelita Air Service, Pt | Pelita Air |
| Citilink Indonesia | Citilink |

Other local carriers appear as-is: Garuda Indonesia, Batik Air, Super Air Jet, Wings Air, Sriwijaya Air, NAM Air, TransNusa. "Price unavailable" flights: drop them.

### Histori harga (price insight)

Run this on the results page of every search, in the same session, right after the snapshot. For long-haul, run it on the `econ` session only. It costs one call and answers "is this price cheap?" without monitoring anything:

```bash
agent-browser --session flights eval "(async()=>{const q=()=>document.querySelectorAll('g[aria-label*=\" - IDR\"]'),b=[...document.querySelectorAll('button')].find(e=>/price history/i.test(e.getAttribute('aria-label')||e.innerText));if(b){b.click();for(let k=0;k<20&&!q().length;k++)await new Promise(r=>setTimeout(r,500))}const t=document.body.innerText,i=t.indexOf('Price insights'),h=[...q()].map(e=>{const[d,p]=e.getAttribute('aria-label').split(' - ');return[d,+p.replace(/\D/g,'')]});return JSON.stringify({insight:i<0?null:t.slice(i+15,i+600).split(/Price history for|Track prices/)[0].trim().replace(/(\s*IDR\s?[\d,]+){2}$/,''),history:h})})()"
```

The chart points are SVG `<g>` elements labelled `60 days ago - IDR 3,783,900` with a **non-breaking space** after `IDR`, so match on `" - IDR"` and strip non-digits. Never add a trailing space to the selector: it then matches nothing.

What comes back (tested Jakarta→DPS PP 19–27 Des, Nov 2026):
- `insight`: `Prices are currently typical for your search / The least expensive flights for similar trips to Denpasar usually cost between IDR 2,350,000–3,400,000. / IDR 3,290,437 is typical`. Level is one of **low / typical / high**.
- `history`: one point per day, `["60 days ago", 3783900] ... ["Today", 3290437]`. This is the cheapest fare for the whole search on each day, not for one flight.

Not every route has a history: popular routes do, thinner ones (tested PDG→KUL) show only the level line, with no "View price history" button and `history: []`. Report what exists; never invent a range.

From the history, compute: lowest and highest of the last 60 days, today vs. lowest (% above), and the trend over the last 14 days (naik / turun / stabil, ±5%). The booking panel of a single flight shows the same insight block, so a second read there is not needed.

### Tanggal fleksibel (cari tanggal termurah)

Use when the user has no fixed dates ("tanggal bebas", "fleksibel", "kapan yang paling murah").

1. Default trip length ~7 days for PP unless the user says otherwise; say the assumption in the reply.
2. Search one anchor date pair in the target month (URL as usual), then open the **Date grid**: a 7×7 matrix, departure columns × return rows, readable as text:
   ```bash
   agent-browser --session flights eval "(async()=>{[...document.querySelectorAll('button')].find(e=>/date grid/i.test(e.innerText||e.getAttribute('aria-label')))?.click();const d=()=>[...document.querySelectorAll('[role=dialog]')].find(e=>/Price graph/.test(e.innerText)&&/IDR/.test(e.innerText));for(let k=0;k<30&&!d();k++)await new Promise(r=>setTimeout(r,500));await new Promise(r=>setTimeout(r,1500));return d()?.innerText})()"
   ```
   The page holds several hidden `[role=dialog]`s (passengers, calendar), so pick the one with "Price graph". Its text lists 7 departure dates, 7 return dates, then 49 `IDR` prices row by row (row = return date, column = departure).
   Google sells only ~330 days ahead; later dates show "Requested flight date is too far in the future".
   Shift the anchor ±7 days and repeat to cover more weeks. Don't use the "Price graph": its bars are unlabelled SVG and synthetic hovers/clicks close the dialog.
3. Pick the 3–5 cheapest cells and **verify each with a real search**. Grid prices can be stale: tested Jakarta→KMG, the grid said 20→29 Jan Rp 4.352.322, the real search's cheapest was Rp 6.087.500.
4. Report the verified pairs, cheapest first, and skip ones with silly layovers (total trip > ~16h or an overnight layover) unless the saving is big; mention them separately. Note holidays nearby (Imlek, Nataru, Lebaran) and which months you didn't check.

## 4. Split-Ticket Check (hemat lewat hub)

Google only sells itineraries that airlines publish together. From smaller Indonesian cities to abroad, the result list is often thin and expensive, while two separate LCC tickets via a hub cost much less.

Tested (Feb 2027): PDG→BKK on Google showed 1 option, Garuda via Jakarta with a 14h layover, **Rp 4.914.400**. PDG→KUL (Lion Air, Rp 1.226.670) + KUL→BKK (Thai Vietjet, Rp 1.976.272) = **Rp 3.202.942**, about 35% cheaper.

**Run this check when** the origin is not CGK/DPS/SUB/KNO, the destination is international, and Google returns fewer than ~5 results, only connections over 8h, or prices far above typical.

1. Pick hubs that fly from the origin city: KUL and SIN (AirAsia, Scoot, Lion group), CGK, DPS, SUB.
2. Search each leg as a one-way. Same date if the second leg leaves at least 4h after the first lands; otherwise use the next day for leg 2.
3. Sum the cheapest feasible pair and compare with Google's own best.

**Always warn in the reply** when suggesting split tickets:
- Tiket terpisah: if leg 1 is late and you miss leg 2, the second airline owes you nothing.
- Bagasi harus diambil dan check-in ulang; transit internasional = keluar imigrasi dulu (cek visa/izin masuk negara transit).
- Sisakan minimal 4 jam antar penerbangan; LCC jarang memasukkan bagasi ke harga dasar.

## 5. Output (Bahasa Indonesia)

Reply in Indonesian unless the user wrote in English. Compact list, no tables (renders badly in chat apps):

```
✈️ Jakarta → Bali · Sab, 19 Des · sekali jalan · 1 dewasa

1. Lion Air — Langsung · 1j 55m
   17.40 WIB → 20.35 WITA · Rp 1.646.009

2. Garuda Indonesia — Langsung · 2j
   19.20 WIB → 22.20 WITA · Rp 1.696.384

3. Pelita Air — Langsung · 1j 50m
   19.25 WIB → 22.15 WITA · Rp 1.798.651
```

Rules:
- Rupiah with dot thousands: `Rp 1.646.009`. Never "IDR 1646009".
- 24-hour times with a dot (`17.40`). Times are local at each airport, so label the zone on domestic routes crossing zones: **WIB** (Sumatra, Java, West/Central Kalimantan), **WITA** (Bali, NTB, NTT, South/East/North Kalimantan, Sulawesi), **WIT** (Maluku, Papua). Explain if the clock gap and the duration disagree.
- Stops: `Langsung`, `1 transit (KUL, 3j 55m)`, `2 transit`. Mention long layovers (>6h) and overnight ones.
- Business comparison line: `Ekonomi: Rp 7.857.991 · Bisnis: Rp 21.300.000 (+171%)`.
- Right after the list, a price-history block (omit lines that have no data):

```
📊 Histori harga (60 hari)
   Sekarang: Rp 3.290.437 — wajar (biasanya Rp 2,35–3,4 jt)
   Termurah 60 hari: Rp 2.508.575 · termahal: Rp 3.783.900
   Tren 14 hari: stabil
```

  Translate the level: low → **murah**, typical → **wajar**, high → **mahal**. Advice: murah → "harga bagus, layak pesan sekarang"; wajar → mention the 60-day low so the user can decide; mahal → suggest the Date grid / ±2–3 days, offer a daily watch (section 7), or Google's "Track prices" (the user turns it on in their own Google account). Never promise that prices will drop: history is not a forecast.
- Round trip: the list shows the outbound leg only. Before recommending one, open it (section 6) to see the return leg and booking-page price; flag returns before 06.00 or overnight.
- Several passengers: prices are the total; add per person (`Rp 9.800.000 total · ±Rp 4,9 jt/orang`).
- After the list, one short paragraph: best pick (cheapest vs. best time vs. full-service), plus the reminder that Google prices usually exclude checked baggage on LCCs (AirAsia, Citilink, Lion group, Super Air Jet): "cek bagasi di halaman booking".
- Peak periods (Lebaran/mudik, Nataru 20 Des–5 Jan, libur sekolah Jun–Jul, long weekends): mention that the "Date grid" view or ±2–3 days often saves a lot, and offer to check.
- End with: "Mau link booking untuk salah satunya? Sebutkan nomornya."

## 6. Booking Links

When the user picks a flight, click its result link, wait ~5s, and read the booking panel ("Booking options"). Providers seen on `gl=ID`: the airline itself, Traveloka, Agoda, Trip.com, Teaflight, and more behind "more booking options".

Round trip: clicking the outbound opens the return list; click a return to reach the booking page. The price can move between steps (tested: Rp 4.799.255 in the list, Rp 5.090.557 on the booking page), so quote the booking-page price. The itinerary can also vanish ("no longer available"): say so and offer the next option.

**Bagasi & fasilitas** (when the user asks what a fare includes, or before giving links): on the booking page, read the text between "Selected flights" and "Booking options", after clicking every `button[aria-expanded=false]` whose aria-label mentions "flight details". It has:
- Bag lines, e.g. `1 free carry-on` / `1st checked bag available for a fee` / `Bag fee info isn't available when booking with <OTA>`
- Per leg: aircraft + flight number, legroom (`Below average legroom (28 in)`), `Often delayed by 30+ min`, `Overnight`, layover length

Google gives no weights or fee amounts. Add them from the airline's own bundle names, flagged as "cek ulang di situs maskapai": Scoot Fly = cabin 10 kg, no checked bag (FlyBag/FlyBagEat add ~20 kg); AirAsia Low Fare = cabin 7 kg, no checked bag (Value Pack adds 20 kg + meal + seat). On LCCs, meals, seat choice and changes are also extra. Full-service carriers (Garuda, Singapore Airlines, XiamenAir, Hainan, THAI) usually include checked bags and meals; check the bag line anyway.

```
📋 Opsi booking — Lion Air CGK→DPS 17.40

1. Agoda — Rp 1.564.796
2. Teaflight — Rp 1.616.600
3. Lion Air (langsung maskapai) — Rp 1.646.009
4. Traveloka — Rp 1.646.100
```

Sort by price, include each provider's "Continue" URL, and note that booking direct with the airline is easier for reschedule/refund even when an OTA is slightly cheaper. tiket.com may not appear on Google; mention the user can compare there themselves. Close the session after the user has the links or declines.

## 7. Pantau Harga (scheduled watch)

Use when the user says "pantau harga", "kabari kalau turun", or accepts an offer to watch a route. It is a daily re-run of the search, not real time.

**Defaults** (the user chose these; change only if they ask):
- Check **1x sehari jam 08.00** local time. Never more often than every 6 hours: Google shows CAPTCHAs to frequent automated searches.
- Notify only when **today's price ≤ 95% of the lowest price this watch has recorded**, or when Google's level **changes to low** (not every day it stays low).
- Stop on the departure date.

**Before creating it**, confirm in one line: route, dates, passengers, cabin, schedule, notify rule. Ask only for what is missing (usually route and dates).

**State**: one JSON Lines file per watch at `~/.flight-watch/<ORIG>-<DEST>-<DEPART>[-<RETURN>].jsonl`, one line per run:

```json
{"checked":"2026-12-01T08:03+07:00","price":3290437,"level":"typical","airline":"Lion Air","dep":"17.40"}
```

`price` = the `Today` point of the price history when present (cheapest fare for the whole search), else the cheapest result in the list.

**Scheduling**: use whatever scheduler the agent has, e.g. scheduled tasks in the Claude desktop app, or system cron running the agent headless. Each run starts with no memory, so the task prompt must contain everything. Template:

```
Pantau harga tiket: {ORIG}→{DEST}, {DEPART}[ s/d {RETURN}], {PAX}, {CABIN}.
1. Kalau hari ini sudah lewat {DEPART}: kabari "Pantauan {ORIG}→{DEST} selesai", lalu matikan task ini. Stop.
2. Pakai skill google-flights-id: buka URL {URL} dan jalankan langkah "Histori harga".
   Kalau halaman kosong, CAPTCHA, atau gagal: tulis baris {"checked":..., "error":"..."} ke file state, tanpa retry, tanpa notifikasi. Stop.
3. Baca ~/.flight-watch/{FILE}.jsonl (boleh belum ada). min = harga terendah dari baris sebelumnya yang punya "price".
4. Tambahkan baris hari ini.
5. Kabari HANYA jika (min ada dan harga ≤ 0.95 × min) atau (level = "low" dan level baris sebelumnya bukan "low"):
   "✈️ {ORIG}→{DEST} {tgl}: Rp X (turun Y% dari terendah Rp Z) · {maskapai} {jam} · level: murah/wajar/mahal"
   Selain itu: diam, jangan kirim apa pun.
```

**Flexible dates** ("pantau September–Oktober"): instead of step 2, read the Date grid for anchors covering the range (one per week, skip "too far in the future" ones), verify the 3 cheapest cells with real searches (only trips ≤ ~16h), and store `"pair":"DEPART/RETURN"` in each line. File name uses the range: `<ORIG>-<DEST>-<YYYY>-<MM>-<MM>.jsonl`. Stop on the first departure date of the range.

**Notify** with the PushNotification tool when available (and as the run's final message); otherwise the final message only.

After creating it, tell the user: the schedule, where the state file lives, that runs need the app/computer to be on (a missed run happens at the next launch), and how to stop it.

## 8. Travel Planner

When the user asks to plan a trip (itinerary, hotel, Airbnb, kereta China, rute, budget, visa, packing, "rencanain", "liburan ke X"), follow [references/travel-planning.md](references/travel-planning.md). Flights inside the plan use sections 2–7 of this file: Date grid for flexible dates, booking-page price + bagasi for the chosen flight, and offer a price watch.

## Fallback: Interactive Form

Needed for infants (seat vs lap), premium economy, multi-city, or when the URL path fails twice. Follow [references/interaction-patterns.md](references/interaction-patterns.md). Airport autocomplete accepts Indonesian city names ("Yogyakarta", "Labuan Bajo").
