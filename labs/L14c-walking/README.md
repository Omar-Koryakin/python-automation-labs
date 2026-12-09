# Project: a new goal for the walking challenge

Practice lab from the course **[Python for Data Analysis & Automation: Zero to Real Projects](https://www.udemy.com/course/python-for-data-analysis-automation-zero-to-real-projects/?referralCode=D6820F719D8C4D7B1A5C)** by Omar Koryakin.

- Time: about 25 to 40 minutes
- Open `lab.ipynb` in Jupyter (or VS Code), run the setup cell, then work through the tasks. Check cells tell you if your answer is right.
- Stuck? The worked answers are in `solution/`.

## Tasks

### 1. Daily totals and a lower goal

Open lab.ipynb and run the first cell to load the walks. Add up the minutes of every date with groupby, count the days that had at least one walk, and then count the days that reached 60 minutes. Write each answer in its cell and run the check cell under it.

### 2. The missing days and the real streak

The walker's new goal is 30 minutes a day. Add the days without a walk with date_range and reindex, count them, then write a function with shift and cumsum that finds the longest streak of days at the goal. Run it on the full calendar, not on the days that only have walks.

### 3. Your turn: weeks, a chart and the best client

Resample the daily minutes into weeks and count the weeks with at least 300 minutes. Draw the weekly totals as bars with a goal line, save the picture as walking-weeks.png, and find the client who walked the most minutes in total over the three months.

---
Want the full video lessons behind this lab? See the course: [Python for Data Analysis & Automation: Zero to Real Projects](https://www.udemy.com/course/python-for-data-analysis-automation-zero-to-real-projects/?referralCode=D6820F719D8C4D7B1A5C)
