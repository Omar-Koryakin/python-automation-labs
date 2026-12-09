"""The checks of this lab. Each one works out the right answer from the data itself, then compares it with yours."""
from pathlib import Path

import pandas as pd


class NotYet(AssertionError):
    """A check that is not passed yet: shown as one friendly line, without the long error printout."""


def _show_short(shell, etype, value, tb, tb_offset=None):
    print(str(value))
    return []


try:   # inside Jupyter: show a failed check as one line
    get_ipython().set_custom_exc((NotYet,), _show_short)  # noqa: F821
except Exception:
    pass

_walks = pd.read_csv("data/walks.csv", parse_dates=["date"])
_GOAL = 30
_daily = _walks.groupby("date")["minutes"].sum()
_full = _daily.reindex(pd.date_range(_daily.index.min(), _daily.index.max()), fill_value=0)


def _streak(series):
    met = series >= _GOAL
    block = (met != met.shift()).cumsum()
    return int(met.groupby(block).cumsum().max())


_weekly = _full.resample("W").sum()

_EXPECT = {
    1: (len(_daily), "Group the walks by date and add the minutes, then count the rows of that series with len()."),
    2: (int((_daily >= 60).sum()), "Compare daily with 60 (daily >= 60) and add up the True values with sum()."),
    3: (int((_full == 0).sum()), "Reindex daily with pd.date_range(first, last) and fill_value=0, then count the days equal to 0."),
    4: (_streak(_full), "Reindex with the missing days first, or the streak looks too long. Then block = (met != met.shift()).cumsum() and met.groupby(block).cumsum().max()."),
    5: (int((_weekly >= 300).sum()), "daily.resample(\"W\").sum() gives the weeks. Count the ones that are 300 or more."),
    6: (True, "Draw plt.bar(...), plt.axhline(300, ...), then plt.savefig(\"walking-weeks.png\") before plt.show()."),
    7: (_walks.groupby("client")["minutes"].sum().idxmax(), "Use the walks table: group by client, add the minutes and take idxmax()."),
}


def _same(a, e):
    if hasattr(a, "tolist") and not isinstance(a, str):
        a = a.tolist()
    if isinstance(e, bool):
        return bool(a) is True and isinstance(a, bool)
    if isinstance(e, float):
        return isinstance(a, (int, float)) and abs(a - e) < 0.005
    return a == e or str(a) == str(e)


def check(number, answer):
    expected, hint = _EXPECT[number]
    if answer is None:
        raise NotYet(f"Question {number}: no answer yet. {hint}")
    if number == 6 and not Path("walking-weeks.png").exists():
        raise NotYet(f"Question {number}: the picture walking-weeks.png is not there yet. {hint}")
    if not _same(answer, expected):
        raise NotYet(f"Question {number}: not yet. {hint}")
    print(f"Question {number}: Correct.")
