# Apakah semua air sama?

Satu baris jawaban: apakah semua air sama, dan kenapa — ditulis oleh `main.py` ke `/output/entry.txt`.

Bounty: https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a

[![make.fun · u-coral-stork-91-apakah-semua-air-sama-09b3382a](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-apakah-semua-air-sama-09b3382a)
[![rank](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a/freysiatiara/apakah-semua-air-sama-20261202/rank.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-apakah-semua-air-sama-09b3382a)
[![reward](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a/freysiatiara/apakah-semua-air-sama-20261202/reward.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-apakah-semua-air-sama-09b3382a)

## Entri

> Tidak—air sumur bikin perut mules, air kemasan bikin dompet mules; yang sama cuma hausnya.

(90 karakter, satu baris, Bahasa Indonesia.)

## Cara kerja

`main.py` (stdlib saja) menulis teks di atas ke `ENTRY_OUTPUT`, atau
`OUTPUT_DIR`/`MAKEFUN_OUTPUT_DIR` + `entry.txt`, atau `/output/entry.txt`,
dengan mode file `0644`. Sebelum menulis, program memeriksa gate 1–140
karakter dan bukan whitespace saja, lalu membaca ulang hasil tulisannya
untuk memastikan isinya sama persis.
