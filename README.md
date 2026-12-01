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

3. Where are Airbnb listings concentrated in California?
4. How do listing prices vary across major cities?

## Large Dataset Notice
airbnb.db, listings.csv and reviews.csv are too big for GitHub.
Download data here:
[PASTE YOUR GOOGLE DRIVE LINK HERE]

## Task Division
- Member 1: 01_collect_data.py — Import CSV to SQLite, create airbnb.db, basic SQL test
- Member 2: 02_clean_data.ipynb — Data cleaning, filter outliers, prepare data for ANOVA and regression
- Member 3: 03_analysis_visualization.ipynb — Visualization, ANOVA, linear regression & hypothesis testing
- Member 4: Final report & README polish — Write interpretation, discussion, conclusion, submit PDF
