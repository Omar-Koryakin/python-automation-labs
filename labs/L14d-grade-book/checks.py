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

_g = pd.read_csv("data/grades.csv")
_tests = ["test1", "test2", "test3"]
_g["student"] = _g["student"].str.strip()
_g["weighted"] = (_g[_tests].fillna(0) * [0.2, 0.3, 0.5]).sum(axis=1).round(1)


def _letter(a):
    return "A" if a >= 90 else "B" if a >= 80 else "C" if a >= 70 else "D" if a >= 60 else "F"


_g["grade"] = _g["weighted"].apply(_letter)
_report = _g.sort_values("weighted", ascending=False)[["student", "weighted", "grade"]]
_counts = _g["grade"].value_counts().to_dict()

_EXPECT = {
    1: (int(_g[_tests].isna().sum().sum()), "isna() marks the empty marks. Add them up per column with sum(), then add the columns with a second sum()."),
    2: (float(_g[_g["student"] == "Ben Ortiz"]["weighted"].iloc[0]),
        "Weighted = test1 * 0.2 + test2 * 0.3 + test3 * 0.5, with fillna(0) first so the empty mark counts as 0. Round to 1 decimal."),
    3: (_counts, "The letter function needs 90, 80, 70 and 60 as the borders. Apply it to the weighted column, not to the tests, then value_counts().to_dict()."),
    4: (_report["student"].iloc[0], "idxmax() on the weighted column gives the row. Then .loc[row, \"student\"] gives the name."),
    5: (_report.reset_index(drop=True), "Sort by weighted from the biggest down, keep student, weighted and grade, save with index=False and read the sheet Grades back."),
    6: (_counts, "Count the letters with value_counts, sort_index, reset_index, name the columns grade and students, and read the sheet Letters back."),
}


def _same(a, e):
    if hasattr(a, "tolist") and not isinstance(a, str):
        a = a.tolist()
    if isinstance(e, float):
        return isinstance(a, (int, float)) and abs(a - e) < 0.005
    if isinstance(e, dict):
        return isinstance(a, dict) and {str(k): int(v) for k, v in a.items()} == {str(k): int(v) for k, v in e.items()}
    return a == e or str(a) == str(e)


def check(number, answer):
    expected, hint = _EXPECT[number]
    if answer is None:
        raise NotYet(f"Question {number}: no answer yet. {hint}")
    if number == 5:
        if not isinstance(answer, pd.DataFrame) or list(answer.columns) != ["student", "weighted", "grade"]:
            raise NotYet(f"Question {number}: the sheet needs exactly the columns student, weighted, grade. {hint}")
        a = [(s, round(float(w), 1), g) for s, w, g in zip(answer["student"], answer["weighted"], answer["grade"])]
        e = [(s, round(float(w), 1), g) for s, w, g in zip(expected["student"], expected["weighted"], expected["grade"])]
        # students with the same average may come in either order, but the averages must go from big to small
        ok = (sorted(a) == sorted(e) and all(a[i][1] >= a[i + 1][1] for i in range(len(a) - 1)))
        if not ok:
            raise NotYet(f"Question {number}: the rows are not right yet (28 students, best first, names without spaces). {hint}")
    elif number == 6:
        if not isinstance(answer, pd.DataFrame) or list(answer.columns) != ["grade", "students"]:
            raise NotYet(f"Question {number}: the sheet needs exactly the columns grade and students. {hint}")
        if dict(zip(answer["grade"], answer["students"])) != expected or answer["grade"].tolist() != sorted(answer["grade"].tolist()):
            raise NotYet(f"Question {number}: the counts or the order are not right (A to F). {hint}")
    elif not _same(answer, expected):
        raise NotYet(f"Question {number}: not yet. {hint}")
    print(f"Question {number}: Correct.")
