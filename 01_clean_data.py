"""
STEP 1: Data Validation & Preparation
Atlantic France Top 50 Playlist Analysis
"""
import pandas as pd
import numpy as np

# ---- Load ----
df = pd.read_csv('data/raw_data.csv')
print(f"Raw rows: {len(df)}")

# ---- Drop the 1 row with missing song name ----
df = df.dropna(subset=['song'])

# ---- Fix date type ----
df['date'] = pd.to_datetime(df['date'], format='%d-%m-%Y')

# ---- Duration: ms -> minutes ----
df['duration_min'] = (df['duration_ms'] / 60000).round(2)

# ---- Standardize album_type labels ----
# 'compilation' is rare (9 rows) -> fold into 'album' since compilations are
# multi-track releases just like albums, keeping the format analysis binary & clean
df['album_type'] = df['album_type'].str.lower().str.strip()
df['album_type'] = df['album_type'].replace({'compilation': 'album'})

# ---- Explicit flag: make sure it's boolean ----
df['is_explicit'] = df['is_explicit'].astype(bool)

# ---- Keep only valid playlist positions 1-50 (some days had >50 due to ties) ----
df = df[df['position'] <= 50]

# ---- Duration buckets ----
def duration_bucket(m):
    if m < 2.5:
        return 'Short (<2.5 min)'
    elif m <= 3.5:
        return 'Medium (2.5-3.5 min)'
    else:
        return 'Long (>3.5 min)'
df['duration_bucket'] = df['duration_min'].apply(duration_bucket)

# ---- Rank tiers ----
def rank_tier(p):
    if p <= 10:
        return 'Top 10'
    elif p <= 25:
        return 'Top 25'
    else:
        return 'Top 50'
df['rank_tier'] = df['position'].apply(rank_tier)

# ---- Album size buckets (for Album Structure Impact Analysis) ----
def album_size_bucket(t):
    if t == 1:
        return 'Single Track'
    elif t <= 10:
        return 'Small Album (2-10)'
    elif t <= 20:
        return 'Medium Album (11-20)'
    else:
        return 'Large Album (20+)'
df['album_size_bucket'] = df['total_tracks'].apply(album_size_bucket)

print(f"Cleaned rows: {len(df)}")
print(f"Date range: {df['date'].min().date()} to {df['date'].max().date()}")
print(f"Unique days: {df['date'].nunique()}")
print(f"Unique songs: {df['song'].nunique()}")
print(f"Unique artists: {df['artist'].nunique()}")

df.to_csv('data/cleaned_data.csv', index=False)
print("\nSaved -> data/cleaned_data.csv")
print(df.dtypes)
