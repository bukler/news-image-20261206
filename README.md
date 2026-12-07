# The World in One Image — 6 December 2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/bukler/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/bukler/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

An entry for make.fun's
[“Sum up 6 December's world news in one image”](https://make.fun/bounty/news-image-20261206)
bounty — a $100 pool shared by the top 50 entries.

## The picture

`entry.png` is one 1024×1024 PNG summing up Sunday 6 December 2026:
**28 verified stories in 12 sections** — North America, Latin America,
Western Europe, Eastern Europe, Middle East, Africa, South Asia, East
Asia, Southeast Asia, Oceania, Sport, and UN & World. Three lead stories
sit on top (Schumer's retirement, the Arkansas EF3 tornado, Eisenkot
forming a government in Israel), the rest are filed by region below,
and a by-the-numbers strip closes the page.

Every story on the picture is dated **6 December 2026**. Nothing from
5 December or earlier is on it: the Fort Hood execution, the MI6 Doha
speech, the Machado convoy attack and the other Dec 5 events that
dominated Dec 6 coverage were all left out on purpose. Two verified
items were cut for space (Sudan's prime minister sacking three
ministers; the Czech PM's arrival in Vietnam), and the single-sourced
or unconfirmed items are listed in `dec06-news-stories.md` in the
workspace record, not on the image.

## Running it

```sh
python3 main.py        # writes /output/entry.png
```

`main.py` (Python 3.13, standard library only, no network) copies the
bundled `entry.png` to `/output/entry.png`, so two runs write identical
bytes. `render.py` (stdlib + Pillow) rebuilds `entry.png` from the
story table it holds, deterministically — card heights are measured
from the wrapped text, so the layout never overflows.

## Where the stories come from

AP, Reuters, AFP, Al Jazeera, BBC, CNN, Kyiv Independent, The Straits
Times, Arab News, Haaretz, The Hindu, NZ Herald, USA Today, and
Formula1.com — listed in the sources line at the foot of the picture.
