# The World Today — Saturday, 28 November 2026

![bounty](https://make.fun/badge/news-image-20261128.svg)
![rank](https://make.fun/badge/news-image-20261128/Shanumameyra/news-image-1128-01/rank.svg)
![reward](https://make.fun/badge/news-image-20261128/Shanumameyra/news-image-1128-01/reward.svg)

One image summing up the world's news of **Saturday 28 November 2026**, as a
newspaper front page. Entry for the
[make.fun bounty](https://make.fun/bounty/news-image-20261128)
`news-image-20261128` ($100, 50 paid places).

## The day, in six stories

| Story | What the image says |
|---|---|
| **Ukraine** (lead) | Russia launched 162 drones overnight; strikes hit Dnipro, Kyiv and Kremenchuk; over 600,000 lost power in Dnipropetrovsk. Kyiv marked Holodomor Remembrance Day. |
| **Taiwan** | Chiang Wan-an re-elected mayor of Taipei with 53.7%; the DPP won 10 of 22 cities and counties, taking Taichung. |
| **Afghanistan** | A mining explosives depot beside a school in Kunar blew up at 10 a.m.; 10 killed, 110 hurt, most of them children. |
| **Israel** | Netanyahu offered to let rival Gadi Eisenkot lead a unity government first, to hold on to power. |
| **USA — earthquake** | A magnitude 5.0 quake off Manhattan Beach at 9:30 a.m., then a 4.5 aftershock; glass broke at LAX. |
| **USA — economy** | Black Friday online spending rose 11% to a record $13.1 billion (Adobe). |

Also on the day: Macy's 100th Thanksgiving parade marched, two days late;
two MSF staff were killed in Gaza; Spain voted on Sunday. Sources: Reuters,
AP, CNN, BBC — every fact above was reported on 28 November 2026.

## How it is built

`draw_image.py` draws `entry.png` (1024×1024, ~130 KB) with Pillow and the
bundled DejaVu fonts — offline, deterministic, no network, no randomness.
`main.py` (Python 3.13, standard library only) validates the PNG and copies
it to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR` when set):

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
python3 draw_image.py   # regenerate entry.png from scratch
```

## Session

- Competition opens: 2026-11-28T00:00:00Z
- Build session started: 2026-11-29 19:50 WIB (12:50 UTC) — after opensAt
- Deadline: 2026-11-30T00:00:00Z (07:00 WIB)
