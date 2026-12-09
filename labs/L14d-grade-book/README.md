# Project: the grade book with weighted tests

Practice lab from the course **[Python for Data Analysis & Automation: Zero to Real Projects](https://www.udemy.com/course/python-for-data-analysis-automation-zero-to-real-projects/?referralCode=D6820F719D8C4D7B1A5C)** by Omar Koryakin.

- Time: about 25 to 40 minutes
- Open `lab.ipynb` in Jupyter (or VS Code), run the setup cell, then work through the tasks. Check cells tell you if your answer is right.
- Stuck? The worked answers are in `solution/`.

## Tasks

### 1. Clean the names and weigh the tests

Open lab.ipynb and run the first cell to load the marks. Count the empty marks with isna, strip the spaces from the student names, and then work out a weighted average for every student, where test 1 counts 20 percent, test 2 counts 30 percent and test 3 counts 50 percent. An empty mark counts as 0.

### 2. Letters, counts and the top student

Write a function that turns a weighted average into a letter (A from 90, B from 80, C from 70, D from 60, F below), apply it to the whole column, and count how many students got each letter with value_counts. Then find the student with the highest weighted average.

### 3. Your turn: the Excel report

Write a workbook called grade-book.xlsx with two sheets: Grades (student, weighted and grade, the best student first) and Letters (each letter and how many students got it). Then read both sheets back with pd.read_excel to prove that the file holds what you meant.

---
Want the full video lessons behind this lab? See the course: [Python for Data Analysis & Automation: Zero to Real Projects](https://www.udemy.com/course/python-for-data-analysis-automation-zero-to-real-projects/?referralCode=D6820F719D8C4D7B1A5C)
