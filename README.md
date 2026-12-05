# Saturday 5 December 2026 — 35 stories in one image

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/akbar9696/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/akbar9696/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

One image that sums up the world's news of **Saturday 5 December 2026**:
35 stories, 6 regions, 15 fields, every one first reported on that day.
Each story carries its source and a certainty tag: OFFICIAL = an
authority's own word, REPORTED = carried by named outlets, CLAIM = one
side's word, unverified.

## How it is laid out

- **Top:** the four biggest stories — Hezbollah's "Day of Rage"
  spreading across Lebanon, the first US military execution in 65 years
  set for today at Fort Hood, Trump claiming TSMC will invest $365bn
  in the US, and Saudi Arabia intercepting a Houthi missile aimed at
  Riyadh.
- **Middle:** ten pictured stories, numbered 1–10: a Chinese hacking
  group blamed for cyberattacks on Greek ministries, Vance coordinating
  Iran outreach with Gulf envoys, Syria refusing Assad-era debts,
  China jailing US researcher Min Zin, Joshua Wong's appeal, Germany
  summoning Russia's envoy, the SpaceX spy-satellite launch due
  tonight, the EU shielding the ICC, the WMO's El Niño warning, and
  the last SEC title game ever (Georgia v Texas).
- **Bottom:** twenty-one more stories listed by region in two columns,
  a "By the numbers" strip ($365bn, $350m, 2,700, 136, 65 yrs), and a
  date-check strip that names twenty big stories left out on purpose
  because they were first reported on 4 December — the US jobs report,
  Nvidia −8%, the RBI hike, Bitcoin below $50,000, the Daiso leak,
  Woolworths' 14m records, the Fujitsu 10x AI claim, Japan's $439bn
  defence plan, the New York measles death, the India Biennale, the
  Cuba leaflets flight, the Mercosur rift, Papua's 62 killed, and
  Icahn below $1bn, among others.

## The 35 stories

1. Hezbollah "Day of Rage" spreads; Lebanon PM calls off Qatar trip ·
2. First US military execution in 65 years, firing squad due 1 p.m. in
Texas · 3. Trump claims TSMC will invest $365bn in the US ·
4. Saudi Arabia intercepts Houthi missile aimed at Riyadh ·
5. Chinese hacking group blamed for Greek ministry cyberattacks ·
6. Vance meets Qatari and Emirati envoys on Iran outreach ·
7. Syria "will not pay" Assad-era debts to Russia and Iran ·
8. China jails US researcher Min Zin · 9. Joshua Wong appeals 10-year
sentence · 10. Germany summons Russia's envoy over the Kyiv embassy
blast · 11. SpaceX spy satellite launch due tonight, 19:48 UTC ·
12. EU prepares shield for the ICC amid US sanctions · 13. WMO:
El Niño may run on into 2027 · 14. Last SEC title game ever: Georgia
v Texas · 15. Hasina plans return to Bangladesh in early December ·
16. ADB approves $350m for schools in Bangladesh · 17. Nepal: 2,700
still displaced 3 months after floods · 18. Amarinder Singh rejoins
Congress ahead of Punjab polls · 19. Mamata apologises to Bengal
voters, warns INDIA bloc · 20. Kashmir rain and snow end a long dry
spell · 21. SpiceJet asks to pause flights 5–10 December ·
22. India's forex reserves $699.39bn, up $13.16bn on the year ·
23. Gagan Narang takes over as Olympic Association chief ·
24. Mushtaq Ali final: Baroda face Andhra · 25. Stubbs hits 136, best
ODI score by a South African No. 6 · 26. Suruchi Singh takes bronze
at the ISSF World Cup Final · 27. Pattinson named the new James Bond
· 28. "Raakh" wins best drama at the Asian Academy Creative Awards ·
29. 87 fossil skulls test six models of human evolution ·
30. Lee Chang-dong's "Possible Love" earns 3 Critics' Choice nods ·
31. Kurds in Turkey face deportation to Iran · 32. CBS: Nvidia
partner VSTECS linked to Chinese state, military · 33. Macron: hire
the young, don't blame AI · 34. Russian LNG exports up 12.4% ·
35. Fortnite's Avengers: Doomsday season launches today.

## Sources

Reuters · AP · BBC · NBC Sports · UN News · Xinhua · Jagran Josh ·
NewKerala · Beebom — 5 Dec 2026 editions. Every story was verified
against at least two sources and first reported on 5 December 2026 in
at least one time zone; stories first reported on 4 December or
earlier appear only in the date-check strip as deliberately excluded.

## How it is built

- `generate.py` draws the 1024×1024 front page from scratch with
  Pillow (flat drawn pictograms, DejaVu type) and writes `entry.png`
  (188,188 bytes, sha256
  `69bff0180e63cd99a3147c691343eb7d52d8549b1da913774a197bc639eb3be2`).
  Deterministic: two runs produce byte-identical output.
- `main.py` (Python 3.13, standard library only) validates the PNG
  (magic bytes, IHDR + CRC, IEND trailer, 1024×1024, under 1 MiB,
  pinned sha256) and copies it to `$MAKEFUN_OUTPUT_DIR/entry.png`
  (default `/output/entry.png`).

## Run it

```sh
python3 generate.py            # rebuild entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py   # write out/entry.png
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>
