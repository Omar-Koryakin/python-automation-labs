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


def _price(age, day):
    if age < 5:
        return 0.0
    if age < 12:
        return 4.00
    if age >= 65:
        return 6.00
    if day == "Wednesday":
        return 7.00
    return 9.00


def _card(stamps):
    if stamps < 0 or stamps > 12:
        return "Not a valid card"
    if stamps >= 10:
        return "Free coffee"
    return f"{10 - stamps} more stamps for a free coffee"


_EXPECT = {
    1: (6.0, "Age 70 is 65 or more, so the senior price 6.00. Check that age is a number made with int(...), and that the senior rule is asked before the adult else."),
    2: (f"Kofi Mensah: 6.00", "Clean the name with name.strip().title(), then f\"{name}: {price:.2f}\". Two decimals need :.2f."),
    3: (_price(4, "Friday"), "A child under 5 is free. Ask age < 5 first, before age < 12, otherwise the child price wins."),
    4: (_price(70, "Wednesday"), "A 70-year-old on Wednesday is a senior, not an adult. Put the senior question before the Wednesday question."),
    5: (_price(34, "Wednesday"), "An adult on Wednesday pays 7.00. The Wednesday rule belongs after the age rules and before the final else."),
    6: (_card(7), "Seven stamps: ten minus seven is three missing. Use f\"{10 - stamps} more stamps for a free coffee\"."),
    7: (_card(15), "A card with 15 stamps cannot be right. Ask stamps < 0 or stamps > 12 first, and give the message Not a valid card."),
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
