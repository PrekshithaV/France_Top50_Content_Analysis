"""
STEP 2-6: Full EDA + KPI computation
Atlantic France Top 50 Playlist Analysis
"""
import pandas as pd
import numpy as np
import json

pd.set_option('display.width', 120)
df = pd.read_csv('data/cleaned_data.csv', parse_dates=['date'])

results = {}

# =====================================================
# 2. EXPLICIT CONTENT SENSITIVITY ANALYSIS
# =====================================================
explicit_share = df['is_explicit'].mean() * 100
results['explicit_share_pct'] = round(explicit_share, 1)
results['clean_share_pct'] = round(100 - explicit_share, 1)
results['clean_dominance_ratio'] = round((100 - explicit_share) / explicit_share, 2)

pop_explicit = df.groupby('is_explicit')['popularity'].mean()
results['avg_popularity_explicit'] = round(pop_explicit[True], 1)
results['avg_popularity_clean'] = round(pop_explicit[False], 1)

explicit_by_tier = df.groupby('rank_tier')['is_explicit'].mean() * 100
results['explicit_pct_by_tier'] = explicit_by_tier.round(1).to_dict()

# =====================================================
# 3. RELEASE FORMAT PREFERENCE ANALYSIS
# =====================================================
format_share = df['album_type'].value_counts(normalize=True) * 100
results['single_share_pct'] = round(format_share.get('single', 0), 1)
results['album_share_pct'] = round(format_share.get('album', 0), 1)
results['single_album_ratio'] = round(format_share.get('single', 0) / format_share.get('album', 0), 2)

pop_format = df.groupby('album_type')['popularity'].mean()
results['avg_popularity_single'] = round(pop_format.get('single', 0), 1)
results['avg_popularity_album'] = round(pop_format.get('album', 0), 1)

format_by_tier = df.groupby(['rank_tier', 'album_type']).size().unstack(fill_value=0)
format_by_tier_pct = format_by_tier.div(format_by_tier.sum(axis=1), axis=0) * 100
results['format_pct_by_tier'] = format_by_tier_pct.round(1).to_dict()

# =====================================================
# 4. ALBUM STRUCTURE IMPACT ANALYSIS
# =====================================================
album_size_dist = df['album_size_bucket'].value_counts(normalize=True) * 100
results['album_size_distribution_pct'] = album_size_dist.round(1).to_dict()

pop_by_album_size = df.groupby('album_size_bucket')['popularity'].mean()
results['avg_popularity_by_album_size'] = pop_by_album_size.round(1).to_dict()

corr_tracks_pop = df['total_tracks'].corr(df['popularity'])
results['correlation_total_tracks_popularity'] = round(corr_tracks_pop, 3)

# Album Size Impact Index: normalized avg popularity of large albums vs single tracks
single_pop = df[df['total_tracks'] == 1]['popularity'].mean()
large_album_pop = df[df['total_tracks'] > 20]['popularity'].mean()
results['album_size_impact_index'] = round(large_album_pop / single_pop, 2)

# =====================================================
# 5. SONG DURATION PREFERENCE ANALYSIS
# =====================================================
results['avg_duration_min'] = round(df['duration_min'].mean(), 2)
results['median_duration_min'] = round(df['duration_min'].median(), 2)

duration_dist = df['duration_bucket'].value_counts(normalize=True) * 100
results['duration_bucket_distribution_pct'] = duration_dist.round(1).to_dict()

pop_by_duration = df.groupby('duration_bucket')['popularity'].mean()
results['avg_popularity_by_duration_bucket'] = pop_by_duration.round(1).to_dict()

avg_duration_by_tier = df.groupby('rank_tier')['duration_min'].mean()
results['avg_duration_by_tier'] = avg_duration_by_tier.round(2).to_dict()

# =====================================================
# 6. CONTENT ATTRIBUTE CONCENTRATION ANALYSIS (Top10/25/50)
# =====================================================
tier_profile = {}
for tier in ['Top 10', 'Top 25', 'Top 50']:
    sub = df[df['rank_tier'] == tier] if tier != 'Top 50' else df
    tier_profile[tier] = {
        'explicit_pct': round(sub['is_explicit'].mean() * 100, 1),
        'single_pct': round((sub['album_type'] == 'single').mean() * 100, 1),
        'avg_duration_min': round(sub['duration_min'].mean(), 2),
        'avg_total_tracks': round(sub['total_tracks'].mean(), 1),
        'avg_popularity': round(sub['popularity'].mean(), 1),
    }
results['content_profile_by_tier'] = tier_profile

# =====================================================
# CONTENT ACCEPTANCE SCORE (composite KPI)
# Rank-aligned preference: how well each attribute combo aligns with top ranks
# Score = avg (51 - position) normalized 0-100 for songs matching France's preferred profile
# (clean + single/album mix + medium duration)
# =====================================================
df['inverted_rank_score'] = 51 - df['position']  # higher = better rank
overall_avg_score = df['inverted_rank_score'].mean()

clean_score = df[~df['is_explicit']]['inverted_rank_score'].mean()
explicit_score = df[df['is_explicit']]['inverted_rank_score'].mean()
results['content_acceptance_score_clean'] = round(clean_score, 2)
results['content_acceptance_score_explicit'] = round(explicit_score, 2)
results['content_acceptance_score_overall'] = round(overall_avg_score, 2)

# =====================================================
# Save everything
# =====================================================
with open('data/kpi_results.json', 'w') as f:
    json.dump(results, f, indent=2, default=str)

print(json.dumps(results, indent=2, default=str))
print("\nSaved -> data/kpi_results.json")
