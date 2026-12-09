"""The checks of this lab. Each one works out the right answer from the file itself, then compares it with yours."""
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

_FILE = "data/signup_cards.csv"
_COUNTRIES = {"United States": "USA", "US": "USA", "usa": "USA", "United Kingdom": "UK", "U.K.": "UK", "uk": "UK",
              "germany": "Germany"}


def _clean(path):
    c = pd.read_csv(path)
    c["city"] = c["city"].fillna("unknown")
    c["name"] = c["name"].str.strip()
    c["email"] = c["email"].str.lower()
    c = c.drop_duplicates(subset="email")
    c["spend"] = c["spend"].str.replace("$", "", regex=False).str.replace(",", "", regex=False).astype(float)
    c["country"] = c["country"].str.strip().replace(_COUNTRIES)
    text = c["signed_up"].str.strip()
    c["signed_up"] = pd.to_datetime(text, format="ISO8601", errors="coerce").fillna(
        pd.to_datetime(text, format="mixed", dayfirst=True))
    return c


_raw = pd.read_csv(_FILE)
_done = _clean(_FILE)
_lowered = _raw.assign(email=_raw["email"].str.lower())
_EXPECT = {
    1: (int(_raw["city"].isna().sum()), "Count the blanks of the city column: isna() gives True for a blank, and sum() adds them up."),
    2: (int((_raw["name"] != _raw["name"].str.strip()).sum()),
        "Compare the name column with the same column after .str.strip(), and add up the rows that differ."),
    4: (int(_lowered.duplicated(subset="email").sum()),
        "Make the emails lower case first (Maria@x and maria@x are the same person), then duplicated(subset=\"email\").sum()."),
    5: (len(_done), "drop_duplicates(subset=\"email\") returns a new table: store it back with cards = cards.drop_duplicates(...)."),
    6: (round(float(_done["spend"].sum()), 2),
        "Remove \"$\" and \",\" with two str.replace calls (regex=False), then astype(float), then sum and round to 2 decimals."),
    7: (_done["country"].value_counts().to_dict(),
        "Strip the spaces first, then replace each spelling with the one you keep. value_counts().to_dict() should hold only USA, UK, Canada and Germany."),
    8: ([_done["signed_up"].min().strftime("%Y-%m-%d"), _done["signed_up"].max().strftime("%Y-%m-%d")],
        "Read the year-first dates with format=\"ISO8601\" and errors=\"coerce\", the rest with format=\"mixed\" and dayfirst=True, join them with fillna, then min and max."),
}


def _same(answer, expected):
    if isinstance(expected, dict):
        return isinstance(answer, dict) and {str(k): int(v) for k, v in answer.items()} == expected
    if isinstance(expected, list):
        if hasattr(answer, "tolist") and not isinstance(answer, str):
            answer = answer.tolist()
        return isinstance(answer, (list, tuple)) and [str(a)[:10] for a in answer] == expected
    if isinstance(expected, float):
        return isinstance(answer, (int, float)) and abs(answer - expected) < 0.005
    return answer == expected


def check(number, answer):
    if number == 3:
        return _check_table(answer)
    if number == 9:
        return _check_function(answer)
    expected, hint = _EXPECT[number]
    if answer is None:
        raise NotYet(f"Question {number}: no answer yet. {hint}")
    if not _same(answer, expected):
        raise NotYet(f"Question {number}: not yet. {hint}")
    print(f"Question {number}: Correct.")


def _check_table(cards):
    if not isinstance(cards, pd.DataFrame):
        raise NotYet("Question 3: pass the table `cards` to the check.")
    if cards["city"].isna().any():
        raise NotYet("Question 3: some cities are still blank. Use fillna(\"unknown\") and keep the result in cards[\"city\"].")
    if (cards["name"] != cards["name"].str.strip()).any():
        raise NotYet("Question 3: some names still have a space at one end. cards[\"name\"] = cards[\"name\"].str.strip()")
    if (cards["email"] != cards["email"].str.lower()).any():
        raise NotYet("Question 3: some emails still have capital letters. cards[\"email\"] = cards[\"email\"].str.lower()")
    print("Question 3: Correct. Blanks, spaces and capitals are fixed.")


def _check_function(function):
    if not callable(function):
        raise NotYet("Question 9: define a function with def clean_cards(path): and pass its name to the check.")
    out = function(_FILE)
    if not isinstance(out, pd.DataFrame):
        raise NotYet("Question 9: the function must return the clean table (a return line at the end).")
    want = _done
    if len(out) != len(want):
        raise NotYet(f"Question 9: your table has {len(out)} rows and it should have {len(want)}. Did the function remove the repeated people (after lower-casing the emails)?")
    if out["city"].isna().any():
        raise NotYet("Question 9: the function leaves blank cities. Add the fillna step.")
    if (out["email"] != out["email"].str.lower()).any() or (out["name"] != out["name"].str.strip()).any():
        raise NotYet("Question 9: names must be stripped and emails lower case inside the function.")
    if not pd.api.types.is_numeric_dtype(out["spend"]) or abs(float(out["spend"].sum()) - float(want["spend"].sum())) > 0.005:
        raise NotYet("Question 9: spend must be numbers (remove $ and commas, astype(float)).")
    if set(out["country"]) != set(want["country"]):
        raise NotYet("Question 9: the countries still have several spellings. Strip them and replace each spelling with one name.")
    if not pd.api.types.is_datetime64_any_dtype(out["signed_up"]) or out["signed_up"].isna().any():
        raise NotYet("Question 9: signed_up must hold real dates. Use to_datetime with ISO8601 and with mixed + dayfirst=True.")
    if out["signed_up"].min() != want["signed_up"].min() or out["signed_up"].max() != want["signed_up"].max():
        raise NotYet("Question 9: the first or the last date is wrong. The year-first dates must not be read with dayfirst.")
    print("Question 9: Correct. One function cleans the whole file.")
