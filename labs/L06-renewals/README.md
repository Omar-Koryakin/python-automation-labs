# Practice: which of Nadia's subscriptions renew soon

Practice lab from the course **[Python for Data Analysis & Automation: Zero to Real Projects](https://www.udemy.com/course/python-for-data-analysis-automation-zero-to-real-projects/?referralCode=D6820F719D8C4D7B1A5C)** by Omar Koryakin.

- Time: about 25 to 40 minutes
- Open `lab.ipynb` in Jupyter (or VS Code), run the setup cell, then work through the tasks. Check cells tell you if your answer is right.
- Stuck? The worked answers are in `solution/`.

## Tasks

### 1. Renewals in the next 45 days

Open lab.ipynb and run the first cell. Read the subscriptions file, turn each renewal date from text into a date, and collect the services that renew in the next 45 days. One row has a date that does not exist, so catch the error with try and except and collect that service in a second list. Run the check cell under each answer.

### 2. A days-until function and the weekdays

Write a small function that gives the days until a renewal and uses raise to refuse a date that has already passed. The check cell tries it on good dates, past dates and an impossible date. Then use the weekday of each date to find the renewals that fall on a weekend.

### 3. Your turn: the nearest renewal and the credit card bill

From a blank cell, work out the yearly cost of the services paid with a credit card, and find how many days are left until the nearest renewal that has not passed yet, skipping the bad row with try and except. There is less help here, so test your lines as you go.

---
Want the full video lessons behind this lab? See the course: [Python for Data Analysis & Automation: Zero to Real Projects](https://www.udemy.com/course/python-for-data-analysis-automation-zero-to-real-projects/?referralCode=D6820F719D8C4D7B1A5C)
