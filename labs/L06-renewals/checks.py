"""The checks of this lab. Each one works out the right answer itself, then compares it with yours."""
import csv
from datetime import date, datetime, timedelta


class NotYet(AssertionError):
    """A check that is not passed yet: shown as one friendly line, without the long error printout."""


def _show_short(shell, etype, value, tb, tb_offset=None):
    print(str(value))
    return []


try:   # inside Jupyter: show a failed check as one line
    get_ipython().set_custom_exc((NotYet,), _show_short)  # noqa: F821
except Exception:
    pass

_today = date(2026, 12, 5)
_limit = _today + timedelta(days=45)
with open("data/subscriptions.csv", newline="") as _f:
    _subs = list(csv.DictReader(_f))

_soon, _bad, _weekend, _days = [], [], [], []
for _s in _subs:
    try:
        _d = datetime.strptime(_s["renews"], "%d/%m/%Y").date()
    except ValueError:
        _bad.append(_s["service"])
        continue
    if _today <= _d <= _limit:
        _soon.append(_s["service"])
    if _d.weekday() >= 5:
        _weekend.append(_s["service"])
    if _d >= _today:
        _days.append((_d - _today).days)
_credit = round(sum(float(_s["price_month"]) * 12 for _s in _subs if _s["paid_with"] == "credit"), 2)

_EXPECT = {
    1: (_soon, "Read each renews text with datetime.strptime(text, \"%d/%m/%Y\").date() and keep the service when today <= d <= limit. Keep the order of the file, and store the service names."),
    2: (_bad, "Put the strptime line inside try, and in except ValueError append the service name to bad. The date 31/02/2027 does not exist."),
    4: (_weekend, "d.weekday() is 5 for Saturday and 6 for Sunday, so test d.weekday() >= 5. Skip the row with the bad date with try and except, and store the service names."),
    5: (_credit, "Only the rows where paid_with is credit: add float(price_month) * 12 for each one, and round the total to 2 decimals."),
    6: (min(_days), "For every row that is not bad and not in the past, count the days until it, and keep the smallest. days_until(...) raises ValueError for the rows you must skip."),
}


def _fail(number, text):
    raise NotYet(f"Question {number}: not yet. {text}")


def check(number, answer):
    if number == 3:
        if answer is None or not callable(answer):
            _fail(3, "answer_3 must be your function itself, without brackets. days_until(text, today) turns the text into a date, "
                     "raises ValueError if the date is before today, and returns (d - today).days.")
        for text, want in [("10/12/2026", 5), ("05/12/2026", 0), ("14/01/2027", 40)]:
            try:
                got = answer(text, _today)
            except Exception as err:
                _fail(3, f"days_until({text!r}, today) failed with {type(err).__name__}: {err}.")
            if got != want:
                _fail(3, f"days_until({text!r}, today) gives {got!r}, and I expected {want}. Return (d - today).days, a whole number.")
        for text in ["02/12/2026", "24/11/2026"]:
            try:
                answer(text, _today)
            except ValueError:
                continue
            except Exception as err:
                _fail(3, f"For a past date I expected a ValueError, and I got {type(err).__name__}. Use raise ValueError(\"...\").")
            _fail(3, f"days_until({text!r}, today) should raise a ValueError, because that date has passed. Use: if d < today: raise ValueError(...).")
        try:
            answer("31/02/2027", _today)
        except ValueError:
            pass
        else:
            _fail(3, "31/02/2027 does not exist, and strptime should have stopped you with a ValueError.")
        print("Question 3: Correct.")
        return
    expected, hint = _EXPECT[number]
    if answer is None:
        _fail(number, f"No answer yet. {hint}")
    if isinstance(expected, float):
        ok = isinstance(answer, (int, float)) and abs(answer - expected) < 0.005
    else:
        ok = answer == expected
    if not ok:
        _fail(number, f"You have {answer!r}. {hint}")
    print(f"Question {number}: Correct.")
