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

_gym = pd.read_csv("data/gym_log.csv", parse_dates=["date"])
_lifts = _gym[_gym["exercise"] != "run"].copy()
_lifts["month"] = _lifts["date"].dt.month
_lifts["volume"] = _lifts["sets"] * _lifts["reps"] * _lifts["weight_kg"]
_lifts["week"] = _lifts["date"].dt.isocalendar().week.astype(int)
_squat = _lifts[_lifts["exercise"] == "squat"]
_best = _lifts.groupby(["exercise", "month"])["weight_kg"].max().unstack()
_rows = _lifts[_lifts["exercise"] == "row"]
_bench = _lifts[_lifts["exercise"] == "bench press"]
_runs = _gym[_gym["exercise"] == "run"]

_EXPECT = {
    1: (float(_squat[_squat["month"] == 10]["weight_kg"].max()), "Keep the squat rows of month 10, then take the max of weight_kg."),
    2: ((_best[10] - _best[9]).idxmax(), "Group by exercise and month, take the max weight, unstack, then subtract the column 9 from the column 10 and use idxmax."),
    3: (float(_rows[_rows["month"] == 9]["volume"].sum()), "volume = sets * reps * weight_kg. Keep the row exercise in month 9 and sum the volume."),
    4: (_rows.groupby("week")["weight_kg"].max().tolist(), "Make a week column, keep only the row exercise, group by week and take the max of weight_kg."),
    5: (True, "Draw the line, call plt.savefig(\"row-progress.png\") before plt.show(), then answer Path(\"row-progress.png\").exists()."),
    6: (_bench.loc[_bench["weight_kg"].idxmax(), "date"].strftime("%Y-%m-%d"), "Use idxmax on the weight of the bench rows, then .loc[...,\"date\"].strftime(\"%Y-%m-%d\")."),
    7: (int(_runs[_runs["date"].dt.month == 10]["minutes"].sum()), "Start from gym, not lifts: keep the runs of month 10 and sum the minutes."),
}


def _same(a, e):
    if hasattr(a, "tolist") and not isinstance(a, str):
        a = a.tolist()
    if isinstance(e, bool):
        return bool(a) is True and isinstance(a, bool)
    if isinstance(e, float):
        return isinstance(a, (int, float)) and abs(a - e) < 0.005
    if isinstance(e, (list, tuple)):
        return isinstance(a, (list, tuple)) and len(a) == len(e) and all(_same(x, y) for x, y in zip(a, e))
    return a == e or str(a) == str(e)


def check(number, answer):
    expected, hint = _EXPECT[number]
    if answer is None:
        raise NotYet(f"Question {number}: no answer yet. {hint}")
    if number == 5 and not Path("row-progress.png").exists():
        raise NotYet(f"Question {number}: the picture row-progress.png is not there yet. {hint}")
    if not _same(answer, expected):
        raise NotYet(f"Question {number}: not yet. {hint}")
    print(f"Question {number}: Correct.")
