# Saturday 5 December 2026 — 31 stories in one image

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/akbar9696/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/akbar9696/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

One image that sums up the world's news of **Saturday 5 December 2026**:
31 stories, 6 regions, 12 fields, every one first reported on that day.

## How it is laid out

- **Top:** the three biggest stories — Hezbollah's "Day of Rage"
  spreading across Lebanon, the first US military execution in 65 years
  set for today at Fort Hood, and Trump claiming TSMC will invest
  $365bn in the US.
- **Middle:** ten pictured stories, numbered 1–10: a Chinese hacking
  group blamed for cyberattacks on Greek ministries, Vance coordinating
  Iran outreach with Gulf envoys, Syria refusing Assad-era debts,
  China jailing US researcher Min Zin, Joshua Wong's appeal, Germany
  summoning Russia's envoy, Macron on hiring the young, the EU
  shielding the ICC, the WMO's El Niño warning, and Russian LNG exports
  up 12.4%.
- **Bottom:** eighteen more stories listed by region in two columns, a
  "By the numbers" strip ($365bn, $350m, 2,700, 136, 65 yrs), and a
  date-check strip that names the big stories left out on purpose
  because they were first reported on 4 December — the Sarov blast, US
  jobs −6,000, Nvidia −8%, Lagarde to the WEF, Kim home from China, the
  RBI hike, Chess Game 9, the Kuno cheetah cubs, and the Billie Holiday
  pardon.

## The 31 stories

1. Hezbollah "Day of Rage" spreads; Lebanon PM calls off Qatar trip ·
2. First US military execution in 65 years, firing squad due 1 p.m. in
Texas · 3. Trump claims TSMC will invest $365bn in the US · 4. Chinese
hacking group blamed for Greek ministry cyberattacks · 5. Vance meets
Qatari and Emirati envoys on Iran outreach · 6. Syria "will not pay"
Assad-era debts to Russia and Iran · 7. China jails US researcher Min
Zin · 8. Joshua Wong appeals 10-year sentence · 9. Germany summons
Russia's envoy over the Kyiv embassy blast · 10. Macron: hire the
young, don't blame AI · 11. EU prepares shield for the ICC amid US
sanctions · 12. WMO: El Niño may run on into 2027 · 13. Russian LNG
exports up 12.4% · 14. Hasina plans return to Bangladesh in early
December · 15. ADB approves $350m for schools in Bangladesh ·
16. Nepal: 2,700 still displaced 3 months after floods ·
17. Amarinder Singh rejoins Congress ahead of Punjab polls ·
18. Mamata apologises to Bengal voters, warns INDIA bloc · 19. Kashmir
rain and snow end a long dry spell · 20. SpiceJet asks to pause
flights 5–10 December · 21. India's forex reserves $699.39bn, up
$13.16bn on the year · 22. Gagan Narang takes over as Olympic
Association chief · 23. Mushtaq Ali final: Baroda face Andhra ·
24. Stubbs hits 136, best ODI score by a South African No. 6 ·
25. Suruchi Singh takes bronze at the ISSF World Cup Final ·
26. Pattinson named the new James Bond · 27. "Raakh" wins best drama
at the Asian Academy Creative Awards · 28. 87 fossil skulls test six
models of human evolution · 29. Lee Chang-dong's "Possible Love" earns
3 Critics' Choice nods · 30. Kurds in Turkey face deportation to
Iran · 31. CBS: Nvidia partner VSTECS linked to Chinese state,
military.

## Sources

Reuters · AP · UN News · BBC · Xinhua · Jagran Josh · NewKerala —
5 Dec 2026 editions. Every story was verified against at least two
sources and first reported on 5 December 2026 in at least one time
zone; stories first reported on 4 December or earlier appear only in
the date-check strip as deliberately excluded.

## How it is built

- `generate.py` draws the 1024×1024 front page from scratch with
  Pillow (flat drawn pictograms, DejaVu type) and writes `entry.png`
  (175,436 bytes, sha256
  `e61ff45a6c2b0ad80323ddbea347bb3a942015af3b4a4253155a03089988504d`).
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
