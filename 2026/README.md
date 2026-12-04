# Advent of Code 2026 — Python

## Setup (once)
```powershell
.\.venv\Scripts\Activate.ps1
```
(The venv already exists; recreate with `python -m venv .venv` then `pip install -r requirements.txt`.)

## Each day
1. Paste your puzzle input into `dayNN/input.txt` and the example into `dayNN/example.txt`.
2. Write `part1` / `part2` in `dayNN/dayNN.py`.
3. Run:
   - `python day01/day01.py` — real input
   - `python day01/day01.py -e` — example input
   - `pytest day01` — check against the expected example answers in `test_day01.py`

Need more days? `python new_day.py 13 14`
