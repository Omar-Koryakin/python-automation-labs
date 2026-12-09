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

_votes = ["Kenya", "Ethiopia", "Brazil", "Kenya", "Colombia", "Kenya", "Ethiopia", "Brazil", "Kenya", "Ethiopia",
          "Colombia", "Kenya", "Brazil", "Ethiopia", "Kenya", "Colombia", "Ethiopia", "Kenya"]
_tasters = [
    {"name": "Ana", "bean": "Kenya", "score": 9}, {"name": "Ben", "bean": "Ethiopia", "score": 7},
    {"name": "Chloe", "bean": "Kenya", "score": 8}, {"name": "Dan", "bean": "Brazil", "score": 6},
    {"name": "Eva", "bean": "Ethiopia", "score": 9}, {"name": "Finn", "bean": "Colombia", "score": 8},
    {"name": "Gus", "bean": "Kenya", "score": 10}, {"name": "Hana", "bean": "Brazil", "score": 7},
]
_sizes = ["250", "1000", "250", "250", "500", "250", "1000", "250", "500", "250", "250", "1000"]


def _count(items):
    out = {}
    for item in items:
        out[item] = out.get(item, 0) + 1
    return out


_counts = _count(_votes)
_per_bean = {}
for _t in _tasters:
    _per_bean[_t["bean"]] = _per_bean.get(_t["bean"], 0) + _t["score"]
_size_counts = _count(_sizes)

_EXPECT = {
    1: (len(_votes), "Use len(votes): it counts the items in a list."),
    2: (_counts, "Start with counts = {}, loop over votes and use counts[vote] = counts.get(vote, 0) + 1. The answer is the dictionary."),
    3: (max(_counts, key=_counts.get), "max(counts, key=counts.get) gives the name with the biggest count. Give the name as text."),
    4: ([t["name"] for t in _tasters if t["score"] >= 8],
        "Loop over the tasters, and when taster[\"score\"] >= 8 append taster[\"name\"] to a list. Keep the order of the list."),
    5: (_per_bean, "Same pattern as the votes, but add the score and not 1: totals[bean] = totals.get(bean, 0) + taster[\"score\"]."),
    6: (_size_counts, "Same pattern as the votes: loop over sizes, count in a dictionary with get. The sizes are text, like \"250\"."),
    7: (round(_size_counts["250"] / len(_sizes) * 100, 1),
        "The count of \"250\" divided by the number of customers, times 100, rounded to 1 decimal."),
}


def check(number, answer):
    expected, hint = _EXPECT[number]
    if answer is None:
        raise NotYet(f"Question {number}: no answer yet. {hint}")
    if isinstance(expected, float):
        ok = isinstance(answer, (int, float)) and not isinstance(answer, bool) and abs(answer - expected) < 0.05
    else:
        ok = answer == expected
    if not ok:
        raise NotYet(f"Question {number}: not yet (you have {answer!r}). {hint}")
    print(f"Question {number}: Correct.")
