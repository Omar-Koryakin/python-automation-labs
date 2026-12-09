# Project: an invoice with a different rate for each project

Practice lab from the course **[Python for Data Analysis & Automation: Zero to Real Projects](https://www.udemy.com/course/python-for-data-analysis-automation-zero-to-real-projects/?referralCode=D6820F719D8C4D7B1A5C)** by Omar Koryakin.

- Time: about 30 to 45 minutes
- Open `lab.ipynb` in Jupyter (or VS Code), run the setup cell, then work through the tasks. Check cells tell you if your answer is right.
- Stuck? The worked answers are in `solution/`.

## Tasks

### 1. From start and end times to hours

Open lab.ipynb and run the first cell to load the timesheet. Turn the start and end times into an hours column with to_datetime, count the shifts that come out negative (the one that goes past midnight), fix them by adding 24, and then give the total hours of the Gym app project.

### 2. A rate for each project

Each project has its own hourly rate, written in a small dictionary in the notebook. Total the hours of every project into an invoice table, use map to add the rate of each project, multiply to get the pay, and find the grand total and the project that earns the most.

### 3. Your turn: fill the invoice template

Open the invoice template with openpyxl, write a title, a client, an invoice number and a date, change the column headings to Hours and Rate per hour, put one project on each row starting at row 10 with a formula for the line total, and save it as invoice-freelance.xlsx.

---
Want the full video lessons behind this lab? See the course: [Python for Data Analysis & Automation: Zero to Real Projects](https://www.udemy.com/course/python-for-data-analysis-automation-zero-to-real-projects/?referralCode=D6820F719D8C4D7B1A5C)
