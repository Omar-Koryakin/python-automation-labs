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

_orders = pd.read_csv("data/orders_2026_h1.csv", parse_dates=["order_date"])
_rev = _orders["qty"] * _orders["unit_price"]

_EXPECT = {
    1: (len(_orders[_orders["order_date"].dt.month == 4]), "Count only the rows whose month is 4."),
    2: (_orders["country"].value_counts().index[0], "Use value_counts on the country column and take the first name."),
    3: (round(_orders[_orders["channel"] == "web"]["qty"].mean(), 2), "Filter the web rows first, then the mean of qty, rounded to 2 decimals."),
    4: (list(_orders.assign(r=_rev).sort_values("r", ascending=False)["order_id"].head(5)),
        "Make revenue = qty * unit_price, sort it from the biggest down, and take the first five order ids as a list."),
    5: (_orders["order_date"].value_counts().index[0].strftime("%Y-%m-%d"),
        "Count the orders per date with value_counts, take the first date and write it as text with strftime."),
}


def check(number, answer):
    expected, hint = _EXPECT[number]
    if answer is None:
        raise NotYet(f"Question {number}: no answer yet. {hint}")
    if hasattr(answer, "tolist") and not isinstance(answer, str):
        answer = answer.tolist()
    if isinstance(expected, float):
        ok = isinstance(answer, (int, float)) and abs(answer - expected) < 0.005
    elif isinstance(expected, list):
        ok = [int(a) for a in answer] == [int(e) for e in expected] if isinstance(answer, list) else False
    else:
        ok = answer == expected or str(answer) == str(expected)
    if not ok:
        raise NotYet(f"Question {number}: not yet. {hint}")
    print(f"Question {number}: Correct.")
