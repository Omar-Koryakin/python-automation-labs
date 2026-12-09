"""The checks of this lab. Each one works out the right answer from the files itself, then compares it with yours."""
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

_first = pd.read_csv("data/roast_log.csv", parse_dates=["date"])
_july = pd.read_csv("data/roast_log_july.csv", parse_dates=["date"])
_prices = pd.read_csv("data/prices_this_week.csv")
_first["loss_pct"] = (_first["green_kg"] - _first["roasted_kg"]) / _first["green_kg"] * 100
_all = pd.concat([_first[_july.columns], _july], ignore_index=True)
_merged = _all.merge(_prices[["bean", "price_per_kg"]], on="bean", how="left", indicator=True)
_kilos = _all.groupby("bean")["roasted_kg"].sum().sort_values(ascending=False)
_running = (_kilos / _kilos.sum() * 100).cumsum()
_long = _all.melt(id_vars=["batch_id", "bean"], value_vars=["charge_temp_c", "drop_temp_c"], var_name="stage", value_name="temp")
_by_roaster = _first.groupby("roaster").agg(batches=("batch_id", "count"), green_total=("green_kg", "sum"),
                                            avg_minutes=("minutes", "mean")).round(2)

_EXPECT = {
    1: (_first.loc[_first["loss_pct"].idxmax(), "batch_id"],
        "loss_pct = (green_kg - roasted_kg) / green_kg * 100. Then roast.loc[roast[\"loss_pct\"].idxmax(), \"batch_id\"]."),
    3: (_first.groupby("bean")["minutes"].mean().idxmax(),
        "groupby(\"bean\")[\"minutes\"].mean() gives one number for each bean. idxmax() gives the name with the biggest one."),
    4: (len(_all), "pd.concat([roast, july], ignore_index=True) stacks the two tables, and you must store it back in roast."),
    5: (round(float(_all.pivot_table(index="bean", columns="roaster", values="minutes").loc["Kenya AA Nyeri", "Marco"]), 2),
        "pivot_table(index=\"bean\", columns=\"roaster\", values=\"minutes\") (the mean is the default), then .loc[bean, roaster]. Use the stacked table."),
    6: (int((_merged["_merge"] == "left_only").sum()),
        "A left merge keeps every batch. With indicator=True the rows without a price have \"left_only\" in the _merge column."),
    7: (round(float((_merged["green_kg"] * _merged["price_per_kg"]).sum()), 2),
        "green_kg * price_per_kg gives the cost of each batch, and sum skips the batches without a price."),
    8: (int((_running < 50).sum() + 1),
        "Sort the kilos of each bean from the biggest down, work out the share, take cumsum, and count the beans until the running total reaches 50."),
    9: (_long.groupby("stage")["temp"].mean().round(1).to_dict(),
        "melt with id_vars=[\"batch_id\", \"bean\"], value_vars the two temperature columns, var_name=\"stage\", value_name=\"temp\"; then groupby(\"stage\")."),
}


def _same(answer, expected):
    if isinstance(expected, dict):
        return isinstance(answer, dict) and set(answer) == set(expected) and all(abs(float(answer[k]) - v) < 0.06 for k, v in expected.items())
    if isinstance(expected, float):
        return isinstance(answer, (int, float)) and abs(float(answer) - expected) < 0.005
    return answer == expected or str(answer) == str(expected)


def check(number, answer):
    if number == 2:
        return _check_agg(answer)
    expected, hint = _EXPECT[number]
    if answer is None:
        raise NotYet(f"Question {number}: no answer yet. {hint}")
    if not _same(answer, expected):
        raise NotYet(f"Question {number}: not yet. {hint}")
    print(f"Question {number}: Correct.")


def _check_agg(table):
    if not isinstance(table, pd.DataFrame):
        raise NotYet("Question 2: no table yet. groupby(\"roaster\").agg(batches=(\"batch_id\", \"count\"), ...) gives one.")
    if "roaster" in table.columns:
        table = table.set_index("roaster")
    for column in ("batches", "green_total", "avg_minutes"):
        if column not in table.columns:
            raise NotYet(f"Question 2: the table needs a column called {column}. Name it inside agg, like batches=(\"batch_id\", \"count\").")
    if set(table.index) != set(_by_roaster.index):
        raise NotYet("Question 2: the table must have one row for each roaster. Group by the roaster column.")
    for column in ("batches", "green_total", "avg_minutes"):
        for who in _by_roaster.index:
            if abs(float(table.loc[who, column]) - float(_by_roaster.loc[who, column])) > 0.02:
                raise NotYet(f"Question 2: the {column} of {who} is not right. batches counts batch_id, green_total adds green_kg, avg_minutes is the mean of minutes.")
    print("Question 2: Correct.")
