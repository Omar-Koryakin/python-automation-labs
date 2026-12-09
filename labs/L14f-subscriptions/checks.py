"""The checks of this lab. Each one works out the right answer from the data itself, then compares it with yours."""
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

_s = pd.read_csv("data/subscriptions.csv")
_TODAY = pd.Timestamp("2026-11-21")
_s["per_year"] = (_s["price_month"] * 12).round(2)
_s["renews_on"] = pd.to_datetime(_s["renews"], format="%d/%m/%Y", errors="coerce")
_s["days_left"] = (_s["renews_on"] - _TODAY).dt.days
_cancel = _s[(_s["price_month"] > 8) & _s["days_left"].between(0, 60)]

_EXPECT = {
    1: (round(float(_s[_s["paid_with"] == "credit"]["per_year"].sum()), 2), "Add per_year = price_month * 12 (rounded), filter paid_with == \"credit\" and sum the per_year column."),
    2: (int((_s["per_year"] > 100).sum()), "Compare per_year with 100 and add up the True values with sum()."),
    3: (int(_s["renews_on"].isna().sum()), "pd.to_datetime(..., format=\"%d/%m/%Y\", errors=\"coerce\") turns a date that does not exist into NaT. Count them with isna().sum()."),
    4: (int(_s["days_left"].between(0, 60).sum()), "days_left = (renews_on - TODAY).dt.days, then count the rows where days_left.between(0, 60) is True."),
    5: (sorted(_cancel["service"]), "You need two filters at once: price_month > 8 and days_left between 0 and 60. Join them with &, each in brackets. Then sort the names."),
    6: (round(float(_cancel["per_year"].sum()), 2), "Sum the per_year column of the services on the cancel list, rounded to 2 decimals."),
}


def _same(a, e):
    if hasattr(a, "tolist") and not isinstance(a, str):
        a = a.tolist()
    if isinstance(e, float):
        return isinstance(a, (int, float)) and abs(a - e) < 0.005
    if isinstance(e, (list, tuple)):
        return isinstance(a, (list, tuple)) and len(a) == len(e) and all(_same(x, y) for x, y in zip(a, e))
    return a == e or str(a) == str(e)


def check(number, answer):
    expected, hint = _EXPECT[number]
    if answer is None:
        raise NotYet(f"Question {number}: no answer yet. {hint}")
    if not _same(answer, expected):
        raise NotYet(f"Question {number}: not yet. {hint}")
    print(f"Question {number}: Correct.")
