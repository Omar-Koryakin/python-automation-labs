"""The checks of this lab. Each one works out the right answer itself, then compares it with yours."""


class NotYet(AssertionError):
    """A check that is not passed yet: shown as one friendly line, without the long error printout."""


def _show_short(shell, etype, value, tb, tb_offset=None):
    print(str(value))
    return []


try:   # inside Jupyter: show a failed check as one line
    get_ipython().set_custom_exc((NotYet,), _show_short)  # noqa: F821
except Exception:
    pass

_train, _hotel, _food = 52.40, 118, 31
_total2 = _train * 2 + _hotel * 2 + _food * 2 * 3
_total3 = _train * 3 + _hotel * 2 + _food * 3 * 3

_EXPECT = {
    1: (_total2, "Train total + hotel total + food total. Train is 52.40 x people, hotel is 118 x nights, food is 31 x people x days."),
    2: (_total2 / 2, "Divide the total by people."),
    3: (round(_total2 * 1.10 / 2, 2), "Multiply the total by 1.10, divide by people, and round to 2 decimals: round(..., 2)."),
    4: (47 // 6, "Full crates: the whole-number sign //, bags // crate."),
    5: (47 % 6, "Bags left over: the remainder sign %, bags % crate."),
    6: (round(_total3 / 3, 2), "Set people = 3 and run the three parts again, then total / people, rounded to 2 decimals. Nights and days stay 2 and 3."),
    7: (round(200 * 1.03 ** 4, 2), "fund * (1 + rate) ** years, with fund 200, rate 0.03 and years 4, rounded to 2 decimals."),
}


def check(number, answer):
    expected, hint = _EXPECT[number]
    if answer is None:
        raise NotYet(f"Question {number}: no answer yet. {hint}")
    if isinstance(expected, float):
        ok = isinstance(answer, (int, float)) and not isinstance(answer, bool) and abs(answer - expected) < 0.005
    else:
        ok = answer == expected
    if not ok:
        raise NotYet(f"Question {number}: not yet (you have {answer!r}). {hint}")
    print(f"Question {number}: Correct.")
