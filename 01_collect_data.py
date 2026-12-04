"""
Data Source: Inside Airbnb
Website: https://insideairbnb.com/get-the-data/
The listing CSV file is a publicly available dataset downloaded manually from the official website.
This script imports the downloaded CSV file into a local SQLite database airbnb.db,
and runs simple SQL queries to verify the database.
"""
# 01_collect_data.py
# Load Los Angeles Airbnb raw CSV data into SQLite database
import pandas as pd
import sqlite3

# 1. Connect to / create a new database airbnb.db
conn = sqlite3.connect("airbnb.db")
cursor = conn.cursor()

# 2. Create four tables
create_listings = '''
CREATE TABLE IF NOT EXISTS listings (
    id INTEGER PRIMARY KEY,
    host_id INTEGER,
    name TEXT,
    price TEXT,
    neighbourhood TEXT,
    latitude REAL,
    longitude REAL,
    room_type TEXT,
    accommodates INTEGER,
    review_scores_rating REAL,
    amenities TEXT,
    bedrooms INTEGER,
    neighbourhood_cleansed TEXT,
    neighbourhood_group_cleansed TEXT,
    scrape_id TEXT,
    last_scraped TEXT,
    FOREIGN KEY (host_id) REFERENCES hosts(host_id)
);
'''

create_hosts = '''
CREATE TABLE IF NOT EXISTS hosts (
    host_id INTEGER PRIMARY KEY,
    host_name TEXT,
    host_since TEXT,
    host_is_superhost TEXT
);
'''

create_reviews = '''
CREATE TABLE IF NOT EXISTS reviews (
    id INTEGER PRIMARY KEY,
    listing_id INTEGER,
    date TEXT,
    comments TEXT,
    FOREIGN KEY (listing_id) REFERENCES listings(id)
);
'''

create_neighbourhoods = '''
CREATE TABLE IF NOT EXISTS neighbourhoods (
    neighbourhood TEXT PRIMARY KEY,
    neighbourhood_group TEXT
);
'''

# Execute table creation SQL
cursor.execute(create_hosts)
cursor.execute(create_listings)
cursor.execute(create_reviews)
cursor.execute(create_neighbourhoods)
conn.commit()
print("✅ Tables created successfully")

# 3. Read CSV files inside data/raw
df_listings_all = pd.read_csv("data/raw/listings.csv", low_memory=False)
df_reviews = pd.read_csv("data/raw/reviews.csv", low_memory=False)
df_neighbourhoods = pd.read_csv("data/raw/neighbourhoods.csv", low_memory=False)

# Extract host information from listings (LA does not have separate host file)
df_hosts = df_listings_all[["host_id", "host_name", "host_since", "host_is_superhost"]].drop_duplicates()

# Select only needed columns for listings to reduce file size (added the 5 new columns)
df_listings = df_listings_all[[
    "id","host_id","name","price","neighbourhood","latitude","longitude",
    "room_type","accommodates","review_scores_rating","amenities",
    "bedrooms","neighbourhood_cleansed","neighbourhood_group_cleansed",
    "scrape_id","last_scraped"
]]

# 4. Write data into SQLite tables
df_listings.to_sql("listings", conn, if_exists="replace", index=False)
df_hosts.to_sql("hosts", conn, if_exists="replace", index=False)
df_reviews.to_sql("reviews", conn, if_exists="replace", index=False)
df_neighbourhoods.to_sql("neighbourhoods", conn, if_exists="replace", index=False)
print("✅ All data saved to airbnb.db")

# 5. Test SQL queries (show we can use SQL joins and aggregation)
test1 = pd.read_sql("SELECT room_type, COUNT(*) as count FROM listings GROUP BY room_type", conn)
print("\n=== Room type count ===")
print(test1)

test2 = pd.read_sql("""
SELECT l.id, l.price, l.room_type, l.bedrooms, l.neighbourhood_cleansed, h.host_name, h.host_is_superhost
FROM listings l
JOIN hosts h ON l.host_id = h.host_id
LIMIT 10;
""", conn)
print("\n=== Sample join result (listings + hosts) ===")
print(test2)

conn.close()
print("\n✅ Task finished. Database connection closed.")
