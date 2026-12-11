# Minneapolis Money Ledger

Live: https://minneapolis-money-ledger.vercel.app

A nonpartisan guide to the City of Minneapolis budget and the 2027 budget proposals, built from public records.

## Layout

- `index.html`, `data.json`, `og.jpg`: the served site (generated, don't hand-edit)
- `source/src/`: page template, styles and page code
- `source/scripts/build_data.py`: builds `data.json` from `source/research/raw/cgr/` (city budget book text) and the figures in the script
- `source/scripts/build.py`: assembles `index.html` from `source/src/` and `data.json`
- `source/research/NOTES.md`: research notes and sources; `source/REVIEW.md`: the independent fact-check
- `source/scripts/cg_*.py`, `cg2txt.py`: one-off crawlers used to collect the budget book; they still point at the original working folder

## Update

```
python3 source/scripts/build_data.py
python3 source/scripts/build.py
```

Status of the 2027 budget lives in `build_data.py` (the as-of date and amendment statuses). Update it after council actions, rebuild, and check pages at phone and desktop sizes before publishing.
