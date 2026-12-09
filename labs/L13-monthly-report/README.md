# Step 5: the workbook

Practice lab from the course **[Python for Data Analysis & Automation: Zero to Real Projects](https://www.udemy.com/course/python-for-data-analysis-automation-zero-to-real-projects/?referralCode=D6820F719D8C4D7B1A5C)** by Omar Koryakin.

- Time: about 30 to 45 minutes
- Open `lab.ipynb` in Jupyter (or VS Code), run the setup cell, then work through the tasks. Check cells tell you if your answer is right.
- Stuck? The worked answers are in `solution/`.

## Tasks

### 1. The reorder list

Open lab.ipynb and run the first cell to see August's figures. Write the function reorder_list(path) that reads Marco's count of the end of August, cleans the kilos, keeps the beans below their reorder level and adds the kilos that are missing. Then use it to find the coffee that is furthest below its level.

### 2. Four tables, one workbook

Write the function save_sheets(month, sheets) that puts every table of a dictionary on its own sheet of one Excel file inside the month's folder. Then save August's four tables, Summary, Channels, Top products and Reorder, in that order, and run the check that opens the workbook.

### 3. Your turn: finish it and prove it

Your turn, with less help. Reopen the August workbook with openpyxl and make every header bold with a fill, set column A wide, and pin the daily revenue picture to the Summary sheet. Then compare your Channels table with Priya's hand-made report and find the channel where the numbers disagree.

---
Want the full video lessons behind this lab? See the course: [Python for Data Analysis & Automation: Zero to Real Projects](https://www.udemy.com/course/python-for-data-analysis-automation-zero-to-real-projects/?referralCode=D6820F719D8C4D7B1A5C)
