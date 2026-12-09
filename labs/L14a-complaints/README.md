# Project: more questions about the reviews

Practice lab from the course **[Python for Data Analysis & Automation: Zero to Real Projects](https://www.udemy.com/course/python-for-data-analysis-automation-zero-to-real-projects/?referralCode=D6820F719D8C4D7B1A5C)** by Omar Koryakin.

- Time: about 25 to 40 minutes
- Open `lab.ipynb` in Jupyter (or VS Code), run the setup cell, then work through the tasks. Check cells tell you if your answer is right.
- Stuck? The worked answers are in `solution/`.

## Tasks

### 1. The best coffee and the missing stars

Open lab.ipynb and run the first cell to load the reviews. Count the reviews that have no stars with isna, then use groupby with agg to get the mean and the count for every product, keep the products with at least five reviews, and name the one with the best mean. Run the check cell under each answer.

### 2. What do the happy customers say?

Take the reviews with five stars and count their words the clean way: lower the letters, remove the dots and commas, split, explode and use value_counts. Give the count of the word the, then apply the skip list that is already in the notebook and name the word that is left at the top.

### 3. Your turn: titles, countries and a workbook

Look at the reviews with three stars or fewer. Find the title that appears most often and the country that sends the most of them (the customer column holds a small dictionary). Then save the five most common praise words into a workbook and read it back to prove it worked.

---
Want the full video lessons behind this lab? See the course: [Python for Data Analysis & Automation: Zero to Real Projects](https://www.udemy.com/course/python-for-data-analysis-automation-zero-to-real-projects/?referralCode=D6820F719D8C4D7B1A5C)
