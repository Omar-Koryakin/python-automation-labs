# Project: a second look at the subscription audit

Practice lab from the course **[Python for Data Analysis & Automation: Zero to Real Projects](https://www.udemy.com/course/python-for-data-analysis-automation-zero-to-real-projects/?referralCode=D6820F719D8C4D7B1A5C)** by Omar Koryakin.

- Time: about 25 to 40 minutes
- Open `lab.ipynb` in Jupyter (or VS Code), run the setup cell, then work through the tasks. Check cells tell you if your answer is right.
- Stuck? The worked answers are in `solution/`.

## Tasks

### 1. What every service costs in a year

Open lab.ipynb and run the first cell to load the subscriptions. Add a per_year column (price per month times 12, rounded to 2 decimals), then add up the yearly cost of the services paid with a credit card with a filter, and count the services that cost more than 100 dollars a year.

### 2. Real dates and the next 60 days

The renewal dates are text in the form day/month/year. Turn them into real dates with to_datetime, a format and errors set to coerce, count the dates that could not be read, and then count the services that renew in the next 60 days counted from the fixed today in the notebook.

### 3. Your turn: what to cancel

Decide to cancel every service that costs more than 8 dollars a month and renews within the next 60 days. List their names in alphabetical order and work out how much money you save in one year. Choose the filters yourself, and think about the rows with no usable date.

---
Want the full video lessons behind this lab? See the course: [Python for Data Analysis & Automation: Zero to Real Projects](https://www.udemy.com/course/python-for-data-analysis-automation-zero-to-real-projects/?referralCode=D6820F719D8C4D7B1A5C)
