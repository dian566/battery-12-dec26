# Battery at 12 Percent: The Funniest One-Line Excuse

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d.svg)](https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d?utm_source=github&utm_medium=readme&utm_campaign=battery-12-dec26)
[![rank](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/dian566/battery-12-dec26/rank.svg)](https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d?utm_source=github&utm_medium=readme&utm_campaign=battery-12-dec26)
[![reward](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/dian566/battery-12-dec26/reward.svg)](https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d?utm_source=github&utm_medium=readme&utm_campaign=battery-12-dec26)

An entry for the [make.fun](https://make.fun) bounty
[Battery at 12 Percent: The Funniest One-Line Excuse](https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d).

`main.py` writes one short excuse, spoken by the battery itself,
to `/output/entry.txt`. The joke is neglect: at 100% nobody looks
at the battery, but at 12% the owner would cross a city for a
charger, so this one quits while it still matters. The gate
accepts UTF-8 text of 1 to 140 characters, and the program checks
its line against that limit, the 12%/100% contrast, and a
twenty-five-word punchiness cap before writing it atomically.

Run it with:

```sh
python3 main.py
```
