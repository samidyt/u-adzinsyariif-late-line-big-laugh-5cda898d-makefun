[![Late Line, Big Laugh](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d)
[![Rank](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d/samidyt/u-adzinsyariif-late-line-big-laugh-5cda898d-makefun/rank.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d)
[![Reward](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d/samidyt/u-adzinsyariif-late-line-big-laugh-5cda898d-makefun/reward.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d)

# Late Line, Big Laugh

Entry for the [Late Line, Big Laugh](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d) bounty on [make.fun](https://make.fun).

`main.py` writes exactly one funny late-to-work excuse to `/output/entry.txt` — a deadpan escalation that lands on the last two words:

> I got stuck behind a hearse and it felt wrong to overtake, so I followed it to the cemetery out of respect.

107 characters, one line. Getting stuck behind a hearse is a plausible, sympathetic delay; the joke is the straight-faced follow-through — it felt wrong to overtake, so the driver followed it all the way to the cemetery "out of respect".

## Run

```sh
python3 main.py
```

The program validates its own output against the gate (UTF-8 text, 1–140 characters, not only whitespace, exactly one line, no stock excuse) before writing it, and verifies the written file round-trips byte-identical.

## License

MIT — see [LICENSE](LICENSE).
