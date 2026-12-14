# Netflix Content Analysis Dashboard

An exploratory data analysis of 8,790 Netflix Movies and TV Shows using Python (pandas and matplotlib), shown as an HTML dashboard.

## Live Dashboard
[Click here to view the dashboard](https://yasminsanjida2006-cmd.github.io/netflix-content-analysis/dashboard.html)

## Dataset
Netflix Movies and TV Shows dataset from Kaggle (8,807 rows, 12 columns).

## Data Cleaning
- Filled missing director, cast and country values with "Unknown"
- Removed 17 rows with missing date_added, rating or duration
- Converted date_added to a date and created a year_added column
- Checked for duplicates (none found)

## Key Insights
- 70% of the content is Movies (6,126) and 30% is TV Shows (2,664)
- Netflix added the most titles in 2019 (2,016)
- The United States has the most titles (3,680), and India is second (1,046)
- TV-MA is the most common rating
- International Movies and Dramas are the top genres

## Tools Used
Python, pandas, matplotlib, HTML and CSS, VS Code, GitHub Pages
