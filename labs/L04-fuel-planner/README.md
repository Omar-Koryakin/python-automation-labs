# Practice: a fuel planner for Nadia's delivery van

Practice lab from the course **[Python for Data Analysis & Automation: Zero to Real Projects](https://www.udemy.com/course/python-for-data-analysis-automation-zero-to-real-projects/?referralCode=D6820F719D8C4D7B1A5C)** by Omar Koryakin.

- Time: about 25 to 40 minutes
- Open `lab.ipynb` in Jupyter (or VS Code), run the setup cell, then work through the tasks. Check cells tell you if your answer is right.
- Stuck? The worked answers are in `solution/`.

## Tasks

### 1. A fuel cost function with defaults

Open lab.ipynb and run the first cell. Write the function fuel_cost with two defaults for the van's use and the price of diesel, and return the rounded cost. Then loop through the legs of the delivery round and collect the cost of each one in a list. Run the check cell under each answer to see whether it is right.

### 2. Small functions working together

Write two more small functions. The first counts how many van trips are needed for a number of boxes, rounding up with math.ceil. The second uses your fuel_cost to give the fuel cost of one box. Check each function: the check cell tries it on several values, not only one.

### 3. Your turn: the electric van

Nadia is thinking about an electric van. Call your fuel_cost with two new values and find the cost of the whole round, then write a function that decides the delivery fee from the distance with if, elif and else. There is less help here, and the check tries the edges of each price band.

---
Want the full video lessons behind this lab? See the course: [Python for Data Analysis & Automation: Zero to Real Projects](https://www.udemy.com/course/python-for-data-analysis-automation-zero-to-real-projects/?referralCode=D6820F719D8C4D7B1A5C)
