# From the wall to the date

[![CI](https://github.com/felipearocha/integrity-weekly-04-from-the-wall-to-the-date/actions/workflows/ci.yml/badge.svg)](https://github.com/felipearocha/integrity-weekly-04-from-the-wall-to-the-date/actions/workflows/ci.yml)

Week of 2026-12-07 to 2026-12-11. Working notes on one integrity engineering problem: the posts, the code behind the numbers, and tests that hold the code to a hand calculation.

## Run it

```
pip install -r requirements-dev.txt
pytest -q
python code/noise_floor.py
```

Python 3.11 or newer.

## Code

| File | What it computes |
|---|---|
| [`code/noise_floor.py`](code/noise_floor.py) | Measurement repeatability from repeat readings, and the noise it puts on a rate. |

Each script states its basis in the docstring, runs on synthetic data, and checks its own result against a hand calculation. The tests also confirm the printed output is the one published.

## Posts

| Day | Post | Format |
|---|---|---|
| Monday | [Which t-min Is in Your Database?](posts/176_which_tmin.md) | text-only |
| Tuesday | [The CML That Was Filed Under the Wrong Class](posts/177_cml_under_the_wrong_class.md) | video |
| Wednesday | [The Outlet Pressure Looked Safe. The Valve Was Cavitating.](posts/178_cavitating_valve.md) | single image |
| Thursday | [Why the Short Term Rate Changes Every Year](posts/179_short_term_rate_noise.md) | single image |
| Friday | [11.4 mm Found, 12.0 mm Required, Friday Afternoon](posts/180_below_minimum_friday.md) | single image |

## Scope and limits

- All data and drawings are synthetic. No plant, tag or operating data from any facility.
- The code is a worked example for engineers, not a certified calculation. Confirm every requirement against the edition of the standard that governs your equipment.
- Short quotations from standards are identified with their section. Standards are the property of their publishers and are not reproduced here.

## License

MIT for the code. See [LICENSE](LICENSE).
