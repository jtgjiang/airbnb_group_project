# STA141B Group Project: An Analysis of Airbnb Listing Prices in Los Angeles 
Group Members:Ziyan Su, Donglai Liu, Tianyang Jiang, Zhuyue Chen

## Research Questions & Hypothesis Tests
1. Is there a significant price difference between entire-home rentals and private-room rentals? (One-way ANOVA)
- Null hypothesis (H₀): The mean prices of entire-home rentals and private-room rentals are equal.
- Alternative hypothesis (H₁): The mean prices are not equal.

2. Does bedroom count predict listing price? (Simple linear regression / t-test for slope)
- Null hypothesis (H₀): The slope for bedroom count = 0; bedroom number has no linear relationship with price.
- Alternative hypothesis (H₁): The slope ≠ 0; bedroom number has a significant linear relationship with price.

3. How is listing price distributed for Los Angeles Airbnb properties with different bedroom counts? 
4. What areas of Los Angeles have the highest concentration of Airbnb rental listings? 


## Large Dataset Notice
airbnb.db and listings.csv are too big for GitHub.
Download data here:
https://drive.google.com/drive/folders/1fABwk1nxeikQXrmpfQ5j_3wV3pf6PDgn?usp=drive_link

## Task Division
1. Data Acquisition and Processing — Ziyan Su: Write the abstract, intro. Download the California Airbnb dataset, import the raw CSV files into an SQLite database (airbnb.db), and run validation SQL queries to confirm the database loads correctly. This database is the shared data source for all later cleaning, analysis, and visualization. 
2. Data Cleaning — Zhuyue Chen, Donglai Liu: Remove invalid price entries (price = 0 or negative), adjust data types, retain natural missing values in price and review scores. Export cleaned CSV files for Member 3 & 4. 
3. Statistical Analysis — Tianyang Jiang: Compute descriptive statistics, conduct one-way ANOVA to compare entire-home vs. private-room prices, run simple linear regression of price on bedroom count, and interpret p-values, test assumptions, and results.
4. Data Visualization and Report Writing —  Donglai Liu, Zhuyue Chen: Create the boxplot, scatter plot, and neighbourhood distribution map; write the hypotheses, summary, and references; integrate all sections, export the final PDF, and maintain the GitHub repository.
