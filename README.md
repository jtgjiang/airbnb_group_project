# STA141B Group Project: An Analysis of Airbnb Listing Prices in Los Angeles 
Group Members:
ZiyanSu, 

## Research Questions & Hypothesis Tests
1. Is there a significant price difference between entire-home rentals and private-room rentals? (One-way ANOVA)
- Null hypothesis (H₀): The mean prices of entire-home rentals and private-room rentals are equal.
- Alternative hypothesis (H₁): The mean prices are not equal.

2. Does bedroom count predict listing price? (Simple linear regression / t-test for slope)
- Null hypothesis (H₀): The slope for bedroom count = 0; bedroom number has no linear relationship with price.
- Alternative hypothesis (H₁): The slope ≠ 0; bedroom number has a significant linear relationship with price.

3. Where are airbnb listings concentrated in LA?
4. How do listing prices vary across different neighborhoods in LA?


## Large Dataset Notice
airbnb.db and listings.csv are too big for GitHub.
Download data here:
https://drive.google.com/drive/folders/1fABwk1nxeikQXrmpfQ5j_3wV3pf6PDgn?usp=drive_link

## Task Division
- Member 1: 01_collect_data.py – Download California Airbnb dataset, import CSV into SQLite (airbnb.db), run SQL validation queries. This database serves as the shared source for cleaning, analysis and visualization.
- Member 2: 02_clean_data.ipynb – Remove invalid price entries (price = 0 or negative), adjust data types, retain natural missing values in price and review scores. Export cleaned CSV files for Member 3 & 4.
- Member 3: 03_statistics.ipynb – Calculate descriptive statistics, perform one-way ANOVA and simple linear regression, interpret p-values, assumptions and findings.
- Member 4: 04_visualization.ipynb & Final Report – Create boxplot, scatter plot and neighbourhood map; write abstract, intro, hypotheses, summary and references; compile report, export PDF and manage GitHub repo.
