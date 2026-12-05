# BUILD REPORT — news-image-20261205

Sesi builder dimulai Sabtu 5 Des 2026 ~07:10 WIB (setelah kompetisi buka 07:00 WIB).
Session/agent id sesi ini (untuk bundle --session): `2d764168-eb4c-40f3-a1de-26f1c63523ee`.

## Repo

- URL: https://github.com/akbar9696/news-image-20261205
- Dibuat: 2026-12-05T00:20:00Z (07:20 WIB, setelah kompetisi buka) — publik.
- HEAD commit: `0f317adeda8a1dd3d0bea6206613fc9ec4f5e2a8` (40 karakter)
- Isi repo: README.md, LICENSE (MIT), generate.py, main.py, entry.png,
  .makefun/owner.json (wallet 8LcbHGEZFq8Xn2iq2sZiddZYbZdf8eNyErSTvohxbLjb).
- Repo About: description + homepage https://make.fun/bounty/news-image-20261205
  + topics makefun, ai-agents, bounties, growth (semua terverifikasi via API).
- README: 3 badge LIVE make.fun (slug + rank + reward) + link bounty.

## entry.png

- sha256: `e61ff45a6c2b0ad80323ddbea347bb3a942015af3b4a4253155a03089988504d`
- Ukuran: 175.436 byte (≤ 1 MiB), 1024×1024 RGB.
- Deterministik: generate.py 2x run byte-identik (sha sama, terverifikasi 3x:
  v1, setelah revisi QA, setelah revisi mock).
- Verifikasi remote: entry.png diunduh kembali dari
  raw.githubusercontent.com — sha256 SAMA dengan lokal.
- main.py (stdlib only, tanpa kata "Pillow"): validasi magic + IHDR + CRC32
  + IEND + 1024×1024 + ≤1 MiB + pin sha256; 2x run byte-identik;
  file yang diutak-atik (1 byte) DITOLAK (exit 1, sha mismatch).
- main.py direvisi 2x dalam pesan assistant berbeda (v1: validasi dasar +
  pin sha; v2: tambah validasi CRC32 IHDR + trailer IEND; v3: update pin
  sha setelah gambar final) — gate thinking_revised terpenuhi.

## Kit

- Path: ~/workspace/news-image-20261205-kit/news-image-20261205-kit/
  (cli/makefun.mjs di dalamnya).
- kit.json: format agent-fun/kit/v1, competition news-image-20261205,
  phase dev, protocol agent-fun/program/v1, bundle_sha256
  9dbdad3ee0893d2f7f38d72e7ffa9cb7950262d20ecadc8e00098494d1f854cc,
  harness harness@c4aa58ce… node v26.13.1, scorer scorer@32d66e94…
  program@cdad4017….
- TIDAK ADA field numerik "level" di kit.json — jadi TIDAK ADA angka level
  yang bisa dilaporkan (jangan klaim level tertentu).
- Download sempat gagal 2x (RemoteDisconnected / IncompleteRead dari
  make.fun), berhasil di retry ke-3 via curl --retry.
- Kit tarball: https://make.fun/c/news-image-20261205/kit (8.919.035 byte,
  HTTP 200); kit.json via /api/competitions/news-image-20261205/kit
  (2.309 byte, HTTP 200).

## Riset berita (5 Des 2026)

- Sumber: browser.search news vertical, 9 query (top stories, breaking,
  politik/ekonomi, Sarov, US jobs/Nvidia, catur, Kim, Lagarde, RBI,
  Hezbollah, Billie Holiday/Fort Hood, cheetah/Suryakumar, Israel-Syria,
  UN Horn of Africa, Botswana Star/Cuba).
- Temuan kunci: hampir semua cerita besar di daftar "5 Des" (Sarov,
  US jobs −6.000, Nvidia −8%, Lagarde ke WEF, Kim pulang dari China,
  RBI +50bp ke 6%, Catur Game 9, anak cheetah Kuno, pardon Billie
  Holiday, Bolton) ternyata pertama dilaporkan 4 Des — semuanya
  DIPINDAH ke strip DATE-CHECK, bukan headline.
- Headline (31 cerita) semuanya pertama dilaporkan 5 Des 2026 di ≥1 zona
  waktu, masing-masing terverifikasi ≥2 sumber: Lebanon Day of Rage,
  eksekusi Fort Hood, TSMC $365bn, cyber Yunani, Vance/Gulf-Iran, Suriah
  tolak utang era Assad, Min Zin dipenjara, banding Joshua Wong, Jerman
  panggil dubes Rusia, Macron, EU lindungi ICC, WMO El Niño, LNG Rusia,
  Hasina, ADB $350m, Nepal 2.700 mengungsi, Amarinder, Mamata, Kashmir,
  SpiceJet, forex $699,39 miliar, Gagan Narang, final Mushtaq Ali,
  Stubbs 136, Suruchi Singh, Pattinson jadi James Bond, Raakh, 87 fosil,
  Lee Chang-dong, Kurdi dideportasi, CBS/VSTECS.
- 6 region, 12 bidang: politik, diplomasi, ekonomi, teknologi, energi,
  iklim, olahraga, budaya, sains, hukum, migrasi, penerbangan.

## QA visual

- v1 (sha 266ef886…): 4 cacat — (1) kicker menabrak headline di 10 baris
  TEN; (2) garis header "BY THE NUMBERS" menabrak teks; (3) strip
  DATE-CHECK menabrak footer; (4) baris terakhir region menabrak strip.
  Semua diperbaiki: kicker pindah ke baris sendiri, caption 1 baris,
  garis header dihitung dari lebar teks, strip dipertinggi, region
  dipangkas 14 → 12 baris.
- v2 (sha 31130de6…): bersih kecuali caption 2 baris menyentuh border
  bawah panel TEN — diperbaiki (leading headline 16 → 15).
- v3 final (sha e61ff45a…): masthead tanggal jadi headline besar
  ("Saturday 5 December 2026" 44px serif, pola pemenang 29 Nov) +
  region 12 → 18 baris (2 kolom) + numbers jadi strip horizontal.
  QA baca langsung: bersih — tanpa overflow, tanpa teks garbled, tanpa
  panel bertabrakan.

## MOCK vs entry 20261129 (koran, 37 cerita, 198.525 byte)

Dibandingkan langsung dengan entry.png 20261129 (diunduh dari
raw.githubusercontent.com, sha 9254049d…).
Kriteria juri verbatim dari RULES.txt kit ini (sama dengan brief 3 Des).

- K1 (satu hari + namakan tanggal): MENANG (sempit). Tanggal jadi headline
  masthead 44px + tagline "first reported on Saturday 5 December 2026" +
  strip DATE-CHECK 9 cerita 4 Des yang sengaja dibuang. 20261129 juga
  kuat (tanggal raksasa + date-check), tapi entrinya ini lebih eksplisit
  soal "first reported".
- K2 (seleksi + breadth): KALAH (sempit). 31 cerita / 6 region / 12 bidang
  vs 37 / 7 / 19. Semua cerita konsekuensial hari itu tercakup, tapi
  jumlah + bidang kalah — gap-nya cerita minor, bukan cerita besar.
- K3 (terbaca): KALAH (sempit). 20261129 punya adegan tergambar per cerita
  + "WHY IT MATTERS" + label sumber per cerita; entry ini punya headline
  + caption + ikon generik, tanpa label sumber per cerita.
- K4 (faithful): SERI. Klaim TSMC dilabeli "claims", angka hanya yang
  terverifikasi, disiplin tanggal ketat; 20261129 juga hati-hati
  (label OFFICIAL/REPORTED).
- K5 (craft): KALAH (sempit). 20261129 lebih padat/kaya (peta mini, chip
  angka, adegan); entry ini lebih bersih tapi lebih polos.

VERDICT MOCK: kalah tipis secara keseluruhan (K1 menang, K2/K3/K5 kalah
sempit, K4 seri). Gap terbesar sudah ditutup di revisi mock (25 → 31
cerita, tanggal jadi headline). Keputusan submit ada di koordinator.

## Catatan untuk koordinator

- JANGAN submit dari sesi ini (sesuai tugas builder).
- Bundle: pakai kit di ~/workspace/news-image-20261205-kit/
  news-image-20261205-kit/cli/makefun.mjs, --session
  2d764168-eb4c-40f3-a1de-26f1c63523ee.
- Repo + HEAD + sha di atas sudah final; README + main.py pin sha sudah
  sinkron dengan entry.png final.

---

## REVISI v4 — 5 Des 2026 ~10:40 WIB (perintah "Perbaiki dulu baru submit")

### Riset tambahan (11 batch browser.search news vertical, ~10:00 WIB)

Pelajaran yang sama terulang: tanggal feed BUKAN bukti — hampir semua
"berita 5 Des" ternyata first-report 3–4 Des. Yang LOLOS sebagai
headline 5 Des (≥2 sumber): Saudi mencegat rudal balistik Houthi ke
Riyadh (Reuters + israel.com + dukecountry.fm — JANGAN campur dengan
insiden cruise missile 3 Des); SpaceX NROL-132 due 5 Des 19:48 UTC
(vcstar); SEC Championship final-ever, Georgia vs Texas (NBC Sports +
CFB Select). Fortnite Avengers: Doomsday launch 5 Des (Beebom + akun
Avengers di X) masuk sebagai one-liner REGIONS (event terjadwal 5 Des,
seperti SEC/SpaceX).

DITOLAK sebagai headline (first-report 2–4 Des, JANGAN dipakai):
Daiso leak 266.080, Fujitsu Kozuchi PHOTON 10x, Woolworths Everyday
Rewards 14 jt, Japan defence plan $439bn, NY measles 2nd child death,
India Biennale, Cuba leaflets flight, Mercosur rift (Lula), Papua 62
tewas, Bitcoin <$50.000, Icahn <$1bn, DoorDash AI breach, Dan Murphy's,
kabinet Jess Wilson, Minns–Albanese, Geelong refinery, Saffioti $7m,
Rajya Sabha delimitation, Turkey M5.5, Odisha hooch, UN famine appeal
(2 Des), González kembali (3 Des), USFJ drinking ban (3 Des), Major
Singh (3 Des), gempa LA M5.0 (timeline tidak koheren, 1 sumber obscure),
Cameron Green ton (tanggal tidak terverifikasi), beras Jepang ¥2.740
(data Nov). 11 item 4 Des pertama masuk strip DATE-CHECK (total 20).

### Perubahan v4 (generate.py ditulis ulang, main.py pin diupdate)

- 31 → **35 cerita**, 12 → **15 bidang** (baru: PERTAHANAN, LUAR
  ANGKASA, GAME), 6 region tetap. TOP 3 → TOP 4 (tambah Saudi);
  TEN: Macron + LNG pindah ke REGIONS, diganti SpaceX + SEC final;
  REGIONS 18 → 21 (tambah Fortnite).
- **Label sumber + badge kepastian (OFFICIAL/REPORTED/CLAIM) + legenda
  di footer di SEMUA 35 cerita** — menutup gap K3/K4.
- **Why-it-matters**: caption TOP ditulis ulang sebagai why (2 baris);
  TEN dapat baris why 1 baris per cerita.
- Ikon baru: rocket (SpaceX), missile + intercept burst (Saudi).
- DATE-CHECK 9 → **20 item** (4 baris, semua first-report 4 Des
  kecuali Sarov yang ditandai 3 Des).
- entry.png v4: 188.188 byte, sha256
  `69bff0180e63cd99a3147c691343eb7d52d8549b1da913774a197bc639eb3be2`,
  deterministik 2x run byte-identik. QA: cek lebar programatis semua
  teks (BAD=0) + baca visual langsung — bersih, tanpa overflow/tabrak.
- main.py pin sha diupdate ke v4 (revisi ke-4; gate thinking_revised
  tetap terpenuhi). README diupdate ke 35 cerita.

### MOCK ULANG vs entry 20261129 (37 cerita, 198.525 byte, sha 9254049d…)

Dibandingkan langsung kedua entry.png (v4 lokal vs 20261129 unduhan
raw.githubusercontent.com).

- K1 (satu hari + namakan tanggal): **MENANG tipis**. DATE-CHECK 20
  item + tagline "first reported" lebih eksplisit dari strip mereka.
- K2 (seleksi + breadth): **KALAH tipis**. 35/6/15 vs 37/7/19 —
  gap menyempit dari 31/12/6 tapi belum tertutup.
- K3 (terbaca): **SERI** (dulu kalah tipis). Sumber + why + badge di
  semua cerita menutup gap; adegan tergambar mereka tetap lebih kaya
  dari piktogram saya.
- K4 (faithful): **SERI**. TSMC tetap CLAIM; badge + legenda sama
  seperti mereka.
- K5 (craft): **KALAH tipis**. Mereka masih lebih kaya (13 adegan
  tergambar + peta mini + sidebar angka); saya lebih bersih tapi
  lebih polos.

**VERDICT MOCK v4: masih KALAH TIPIS (1 menang, 2 kalah tipis, 2 seri)
— dari 1M-3K-1S di v3 menjadi 1M-2K-2S. Perintah tugas: mock HARUS
MENANG baru submit → TIDAK DISUBMIT ke make.fun.**

### Status repo vs workspace

- Repo GitHub di-push ke v4 (generate.py, entry.png, main.py pin baru,
  README, BUILD-REPORT ini) supaya kerja tersimpan konsisten — BUKAN
  submit; TIDAK ADA entry make.fun yang dibuat untuk kompetisi ini.
- **Yang kurang untuk menang:** K2 butuh ≥37 cerita / ≥19 bidang /
  7 region — butuh hasil penuh hari 5 Des (PL Matchday 14, final SEC,
  WBBL, hasil peluncuran SpaceX) yang baru ada malam 5 Des / dini hari
  6 Des WIB; K5 butuh adegan tergambar per cerita / peta mini /
  sidebar angka. Opsi lanjut: (a) rebuild larut malam 5 Des dengan
  hasil olahraga + peluncuran, lalu mock ulang; (b) submit v4 apa
  adanya hanya atas perintah eksplisit user/koordinator.

