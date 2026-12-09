"""The checks of this lab. Each one opens your saved picture, looks at the numbers behind your chart, and compares them
with the numbers it works out from the data itself."""
from pathlib import Path

import matplotlib.image as mpimg
import numpy as np
import pandas as pd
from matplotlib.figure import Figure


class NotYet(AssertionError):
    """A check that is not passed yet: shown as one friendly line, without the long error printout."""


def _show_short(shell, etype, value, tb, tb_offset=None):
    print(str(value))
    return []


try:   # inside Jupyter: show a failed check as one line
    get_ipython().set_custom_exc((NotYet,), _show_short)  # noqa: F821
except Exception:
    pass

_exp = pd.read_csv("data/expenses_2026.csv", parse_dates=["date"])
_exp["category"] = _exp["category"].str.strip().str.lower().replace({"shiping": "shipping"})
_visits = pd.read_csv("data/site_visits.csv", parse_dates=["date"])
_transfers = _exp[_exp["paid_by"] == "transfer"].groupby("category")["amount"].sum()
_monthly = _exp.groupby(_exp["date"].dt.month)["amount"].sum()
_card = _exp[_exp["paid_by"] == "card"]


def _picture(number, name):
    path = Path("output") / name
    if not path.exists():
        raise NotYet(f"Question {number}: the file output/{name} is not there. Save it with fig.savefig(OUT / \"{name}\") (or plt.savefig).")
    img = mpimg.imread(path)
    if img.ndim < 2 or img.shape[0] < 100 or img.shape[1] < 100:
        raise NotYet(f"Question {number}: output/{name} is too small to be a chart.")
    ink = float((img[..., :3].min(axis=2) < 0.95).mean()) if img.ndim == 3 else 1.0
    if ink < 0.01:
        raise NotYet(f"Question {number}: output/{name} is an empty picture. Call savefig BEFORE plt.show(): show clears the figure.")


def _axes(number, fig):
    if not isinstance(fig, Figure):
        raise NotYet(f"Question {number}: put the figure in the answer, for example answer_{number} = fig (or plt.gcf() before plt.show()).")
    if not fig.axes:
        raise NotYet(f"Question {number}: the figure is empty. Take it before plt.show(): answer_{number} = fig.")
    return fig.axes[0]


def _words(number, ax, both=True):
    if not ax.get_title().strip():
        raise NotYet(f"Question {number}: the chart has no title. ax.set_title(\"...\") (or plt.title).")
    if both and not (ax.get_xlabel().strip() and ax.get_ylabel().strip()):
        raise NotYet(f"Question {number}: label both sides: ax.set_xlabel(\"...\") and ax.set_ylabel(\"...\").")
    if not both and not (ax.get_xlabel().strip() or ax.get_ylabel().strip()):
        raise NotYet(f"Question {number}: the chart needs a label for the amounts, such as ax.set_xlabel(\"Amount in dollars\").")


def _close(a, b, tol=0.5):
    a, b = np.sort(np.asarray(a, dtype=float)), np.sort(np.asarray(b, dtype=float))
    return len(a) == len(b) and bool(np.allclose(a, b, atol=tol))


def check(number, answer):
    if number == 1:
        want = int(_exp["category"].nunique())
        if answer is None:
            raise NotYet("Question 1: no answer yet. Clean the names, then nunique() counts the different ones.")
        if answer != want:
            raise NotYet("Question 1: not yet. str.strip().str.lower() first, then replace({\"shiping\": \"shipping\"}), then nunique().")
        print("Question 1: Correct.")
    elif number == 2:
        ax = _axes(number, answer)
        _picture(number, "transfers.png")
        _words(number, ax, both=False)
        widths = [p.get_width() for p in ax.patches]
        heights = [p.get_height() for p in ax.patches]
        if len(ax.patches) != len(_transfers):
            raise NotYet(f"Question 2: your chart has {len(ax.patches)} bars and it should have {len(_transfers)}. Clean the category names first and use only the transfer payments.")
        if not (_close(widths, _transfers.values) or _close(heights, _transfers.values)):
            raise NotYet("Question 2: the bars do not show the money paid by transfer. Filter paid_by == \"transfer\", then groupby(\"category\")[\"amount\"].sum().")
        print("Question 2: Correct. The picture is saved and the bars match the data.")
    elif number == 3:
        ax = _axes(number, answer)
        _picture(number, "monthly.png")
        _words(number, ax)
        if not ax.lines:
            raise NotYet("Question 3: draw a line (ax.plot or plt.plot).")
        if not _close(ax.lines[0].get_ydata(), _monthly.values, tol=1.0):
            raise NotYet("Question 3: the line does not show the monthly totals. groupby the month (expenses[\"date\"].dt.month) and sum the amount.")
        print("Question 3: Correct.")
    elif number == 4:
        ax = _axes(number, answer)
        _picture(number, "card-amounts.png")
        _words(number, ax)
        if len(ax.patches) != 15:
            raise NotYet(f"Question 4: your histogram has {len(ax.patches)} bars. Use bins=15.")
        counted = sum(p.get_height() for p in ax.patches)
        if round(counted) != len(_card):
            raise NotYet(f"Question 4: your bars hold {round(counted)} payments and there are {len(_card)} card payments. Use only the rows where paid_by is card.")
        print("Question 4: Correct.")
    elif number == 5:
        ax = _axes(number, answer)
        _picture(number, "visits-vs-orders.png")
        _words(number, ax)
        if not ax.collections:
            raise NotYet("Question 5: draw dots with ax.scatter (or plt.scatter).")
        dots = np.asarray(ax.collections[0].get_offsets(), dtype=float)
        if len(dots) != len(_visits):
            raise NotYet(f"Question 5: your chart has {len(dots)} dots and there are {len(_visits)} days.")
        if not (_close(dots[:, 0], _visits["visits"]) and _close(dots[:, 1], _visits["web_orders"])):
            raise NotYet("Question 5: visits must go along the bottom (x) and web_orders up the side (y).")
        print("Question 5: Correct.")
    elif number == 6:
        want = round(float(_visits["visits"].corr(_visits["web_orders"])), 2)
        if answer is None:
            raise NotYet("Question 6: no answer yet. visits[\"visits\"].corr(visits[\"web_orders\"]), rounded to 2 decimals.")
        if not isinstance(answer, (int, float)) or abs(float(answer) - want) > 0.005:
            raise NotYet("Question 6: not yet. Use .corr() on the two columns and round to 2 decimals.")
        print("Question 6: Correct.")
