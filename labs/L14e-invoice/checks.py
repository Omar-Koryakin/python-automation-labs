"""The checks of this lab. Each one works out the right answer from the data itself, then compares it with yours."""
import re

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

_RATES = {"Gym app": 50, "Bakery website": 40, "School newsletter": 35}
_s = pd.read_csv("data/timesheet.csv")
_start = pd.to_datetime(_s["date"] + " " + _s["start"])
_end = pd.to_datetime(_s["date"] + " " + _s["end"])
_s["hours"] = (_end - _start).dt.total_seconds() / 3600
_negative = int((_s["hours"] < 0).sum())
_s["hours"] = _s["hours"].where(_s["hours"] > 0, _s["hours"] + 24)
_inv = _s.groupby("project")["hours"].sum().reset_index()
_inv["rate"] = _inv["project"].map(_RATES)
_inv["pay"] = _inv["hours"] * _inv["rate"]

_EXPECT = {
    1: (_negative, "Subtract the start from the end for every row, divide the seconds by 3600, then count the values below 0."),
    2: (float(_s[_s["project"] == "Gym app"]["hours"].sum()), "Add 24 to the negative hours first (where hours > 0 keeps the good ones), then filter the Gym app and sum."),
    3: (float(_inv["pay"].sum()), "Group the hours by project, map the rates (RATES), multiply hours by rate and sum the pay column."),
    4: (_inv.loc[_inv["pay"].idxmax(), "project"], "Take idxmax() of the pay column, then .loc[row, \"project\"] for the name."),
}


def _same(a, e):
    if hasattr(a, "tolist") and not isinstance(a, str):
        a = a.tolist()
    if isinstance(e, float):
        return isinstance(a, (int, float)) and abs(a - e) < 0.005
    return a == e or str(a) == str(e)


def _check_sheet(page):
    problems = []
    if not hasattr(page, "cell"):
        return ["answer_5 should be the sheet Invoice: load_workbook(\"invoice-freelance.xlsx\")[\"Invoice\"]"]
    if page["A1"].value in (None, "", "Juniper Lane Roasters"):
        problems.append("A1 still has the shop's title, write your own")
    for cell in ("B4", "B5", "B6"):
        if page[cell].value in (None, ""):
            problems.append(f"{cell} is empty (client, invoice number, date)")
    if page["B9"].value != "Hours" or page["C9"].value != "Rate per hour":
        problems.append("the headings B9 and C9 must say Hours and Rate per hour")
    for i, row in enumerate(_inv.itertuples(), start=10):
        name, hours, rate, total = (page.cell(row=i, column=c).value for c in (1, 2, 3, 4))
        if name != row.project:
            problems.append(f"row {i}: column A should be {row.project} (projects in alphabetical order, as groupby gives them)")
            continue
        if hours is None or abs(float(hours) - row.hours) > 0.005 or rate is None or float(rate) != row.rate:
            problems.append(f"row {i}: the hours and the rate of {row.project} are not right")
        ok = (isinstance(total, str) and re.fullmatch(rf"=\s*B{i}\s*\*\s*C{i}", total.replace("$", "")) is not None) or \
             (isinstance(total, (int, float)) and abs(total - row.pay) < 0.005)
        if not ok:
            problems.append(f"row {i}: column D should hold the line total, as the formula =B{i}*C{i}")
    if page["D21"].value in (None, "") or "SUM" not in str(page["D21"].value).upper():
        problems.append("the total formula in D21 was changed, leave it as the template has it")
    return problems


def check(number, answer):
    if number == 5:
        if answer is None:
            raise NotYet("Question 5: no answer yet. Fill the template, save invoice-freelance.xlsx and read the sheet Invoice back.")
        problems = _check_sheet(answer)
        if problems:
            raise NotYet("Question 5: not yet. " + "; ".join(problems) + ".")
        print("Question 5: Correct.")
        return
    expected, hint = _EXPECT[number]
    if answer is None:
        raise NotYet(f"Question {number}: no answer yet. {hint}")
    if not _same(answer, expected):
        raise NotYet(f"Question {number}: not yet. {hint}")
    print(f"Question {number}: Correct.")
