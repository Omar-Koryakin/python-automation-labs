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

_r = pd.read_json("data/reviews.json")
_stats = _r.groupby("sku")["rating"].agg(["mean", "count"])
_stats = _stats[_stats["count"] >= 5].sort_values("mean", ascending=False)
_high = _r[_r["rating"] == 5]
_words = _high["text"].str.lower().str.replace("[.,]", "", regex=True).str.split().explode().value_counts()
_skip = ["the", "comes", "through", "and", "fast", "delivery", "fresh", "beans", "absolutely", "lovely",
         "i", "keep", "ordering", "this", "one", "my", "new", "favourite"]
_kept = _words[~_words.index.isin(_skip)]
_low = _r[_r["rating"] <= 3]

_EXPECT = {
    1: (int(_r["rating"].isna().sum()), "isna() marks the empty ratings. Add them up with sum()."),
    2: (_stats.index[0], "Group by sku, agg mean and count, keep count >= 5, sort by mean from the biggest down, take the first name."),
    3: (int(_words["the"]), "Filter rating == 5, then lower the letters first, remove dots and commas, split, explode and value_counts."),
    4: (_kept.index[0], "Keep the words that are not in skip: words[~words.index.isin(skip)], then take the first name."),
    5: (_low["title"].value_counts().index[0], "Use value_counts on the title column of low and take the first name."),
    6: (_low["customer"].str["country"].value_counts().index[0], "low[\"customer\"].str[\"country\"] gives the countries. Count them with value_counts."),
    7: (list(zip(_kept.head(5).index.tolist(), [int(x) for x in _kept.head(5).tolist()])),
        "Take words.head(5).reset_index(), name the columns word and count, save the sheet Praise with index=False and read it back."),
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
    if isinstance(answer, pd.DataFrame):
        if answer.shape[1] < 2:
            raise NotYet(f"Question {number}: the sheet needs the columns word and count. {hint}")
        answer = list(zip(answer.iloc[:, 0].tolist(), [int(x) for x in answer.iloc[:, 1].tolist()]))
    if not _same(answer, expected):
        raise NotYet(f"Question {number}: not yet. {hint}")
    print(f"Question {number}: Correct.")
