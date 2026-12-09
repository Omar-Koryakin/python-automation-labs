# Practice: the weekly price watch

Practice lab from the course **[Python for Data Analysis & Automation: Zero to Real Projects](https://www.udemy.com/course/python-for-data-analysis-automation-zero-to-real-projects/?referralCode=D6820F719D8C4D7B1A5C)** by Omar Koryakin.

- Time: about 25 to 40 minutes
- Open `lab.ipynb` in Jupyter (or VS Code), run the setup cell, then work through the tasks. Check cells tell you if your answer is right.
- Stuck? The worked answers are in `solution/`.

## Tasks

### 1. Two pages of JSON into one table

Open lab.ipynb and run the first cell to see the first page of the supplier's price list. Write a function that reads one page file into a table, stack the two pages, turn the prices from text into numbers, and count the beans that have no price this week.

### 2. When the answer is no, and other currencies

Write a safe function that asks for the stock of a coffee and returns None when the answer is a 404 or the server is too slow, then read the exchange rates from their JSON file and add the prices in pounds and euros to the weekly table.

### 3. Your turn: the weekly table

Your turn, with less help. Compare this week with last week's file: find the coffees that are new and the ones that are gone, build a table of the real price changes without the sold-out coffee, work out the change in percent, find the biggest rise, and save the three tables in one workbook.

---
Want the full video lessons behind this lab? See the course: [Python for Data Analysis & Automation: Zero to Real Projects](https://www.udemy.com/course/python-for-data-analysis-automation-zero-to-real-projects/?referralCode=D6820F719D8C4D7B1A5C)
