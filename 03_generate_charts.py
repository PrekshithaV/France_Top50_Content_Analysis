"""
STEP: Generate all charts for the research paper
"""
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick

plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['axes.edgecolor'] = '#444444'
plt.rcParams['axes.labelcolor'] = '#222222'
plt.rcParams['text.color'] = '#222222'
plt.rcParams['xtick.color'] = '#222222'
plt.rcParams['ytick.color'] = '#222222'

ATLANTIC_BLUE = '#0B3D91'
ACCENT_GOLD = '#D4AF37'
ACCENT_RED = '#C8102E'
GREY = '#8C8C8C'
LIGHT = '#E8ECF3'

df = pd.read_csv('data/cleaned_data.csv', parse_dates=['date'])

# ---- 1. Explicit vs Clean share (donut) ----
fig, ax = plt.subplots(figsize=(6, 6))
counts = df['is_explicit'].value_counts()
labels = ['Explicit', 'Clean']
vals = [counts.get(True, 0), counts.get(False, 0)]
colors = [ACCENT_RED, ATLANTIC_BLUE]
wedges, texts, autotexts = ax.pie(vals, labels=labels, autopct='%1.1f%%',
                                    colors=colors, startangle=90,
                                    wedgeprops=dict(width=0.45, edgecolor='white', linewidth=2),
                                    textprops={'fontsize': 13, 'fontweight': 'bold'})
ax.set_title('Explicit vs Clean Content Share\nFrance Top 50', fontsize=14, fontweight='bold', pad=15)
plt.tight_layout()
plt.savefig('charts/01_explicit_share.png', dpi=150, facecolor='white')
plt.close()

# ---- 2. Explicit % by rank tier (bar) ----
fig, ax = plt.subplots(figsize=(7, 5))
tier_order = ['Top 10', 'Top 25', 'Top 50']
explicit_by_tier = df.groupby('rank_tier')['is_explicit'].mean().reindex(tier_order) * 100
bars = ax.bar(tier_order, explicit_by_tier.values, color=ACCENT_RED, width=0.55)
for b, v in zip(bars, explicit_by_tier.values):
    ax.text(b.get_x() + b.get_width()/2, v + 1, f'{v:.1f}%', ha='center', fontweight='bold', fontsize=11)
ax.set_ylabel('Explicit Content Share (%)')
ax.set_title('Explicit Content Concentration by Rank Tier', fontsize=14, fontweight='bold')
ax.set_ylim(0, max(explicit_by_tier.values) + 10)
ax.spines[['top', 'right']].set_visible(False)
plt.tight_layout()
plt.savefig('charts/02_explicit_by_tier.png', dpi=150, facecolor='white')
plt.close()

# ---- 3. Popularity: Explicit vs Clean (box) ----
fig, ax = plt.subplots(figsize=(7, 5))
data_to_plot = [df[df['is_explicit'] == False]['popularity'], df[df['is_explicit'] == True]['popularity']]
bp = ax.boxplot(data_to_plot, labels=['Clean', 'Explicit'], patch_artist=True, widths=0.5)
for patch, color in zip(bp['boxes'], [ATLANTIC_BLUE, ACCENT_RED]):
    patch.set_facecolor(color)
    patch.set_alpha(0.75)
ax.set_ylabel('Popularity Score')
ax.set_title('Popularity Distribution: Clean vs Explicit Tracks', fontsize=14, fontweight='bold')
ax.spines[['top', 'right']].set_visible(False)
plt.tight_layout()
plt.savefig('charts/03_popularity_explicit_vs_clean.png', dpi=150, facecolor='white')
plt.close()

# ---- 4. Single vs Album share (donut) ----
fig, ax = plt.subplots(figsize=(6, 6))
fmt_counts = df['album_type'].value_counts()
wedges, texts, autotexts = ax.pie(fmt_counts.values, labels=[l.capitalize() for l in fmt_counts.index],
                                    autopct='%1.1f%%', colors=[ATLANTIC_BLUE, ACCENT_GOLD], startangle=90,
                                    wedgeprops=dict(width=0.45, edgecolor='white', linewidth=2),
                                    textprops={'fontsize': 13, 'fontweight': 'bold'})
ax.set_title('Single vs Album Track Representation', fontsize=14, fontweight='bold', pad=15)
plt.tight_layout()
plt.savefig('charts/04_format_share.png', dpi=150, facecolor='white')
plt.close()

# ---- 5. Format share by rank tier (stacked bar) ----
fig, ax = plt.subplots(figsize=(7, 5))
ft = df.groupby(['rank_tier', 'album_type']).size().unstack(fill_value=0).reindex(tier_order)
ft_pct = ft.div(ft.sum(axis=1), axis=0) * 100
ax.bar(tier_order, ft_pct['single'], label='Single', color=ACCENT_GOLD, width=0.5)
ax.bar(tier_order, ft_pct['album'], bottom=ft_pct['single'], label='Album', color=ATLANTIC_BLUE, width=0.5)
ax.set_ylabel('Share (%)')
ax.set_title('Format Mix by Rank Tier', fontsize=14, fontweight='bold')
ax.legend(frameon=False)
ax.spines[['top', 'right']].set_visible(False)
plt.tight_layout()
plt.savefig('charts/05_format_by_tier.png', dpi=150, facecolor='white')
plt.close()

# ---- 6. Album size distribution ----
fig, ax = plt.subplots(figsize=(7.5, 5))
order = ['Single Track', 'Small Album (2-10)', 'Medium Album (11-20)', 'Large Album (20+)']
size_dist = df['album_size_bucket'].value_counts(normalize=True).reindex(order) * 100
bars = ax.barh(order, size_dist.values, color=ATLANTIC_BLUE)
for b, v in zip(bars, size_dist.values):
    ax.text(v + 0.5, b.get_y() + b.get_height()/2, f'{v:.1f}%', va='center', fontweight='bold')
ax.set_xlabel('Share of Playlist Entries (%)')
ax.set_title('Album Size Distribution', fontsize=14, fontweight='bold')
ax.spines[['top', 'right']].set_visible(False)
plt.tight_layout()
plt.savefig('charts/06_album_size_distribution.png', dpi=150, facecolor='white')
plt.close()

# ---- 7. Popularity vs album size bucket ----
fig, ax = plt.subplots(figsize=(7.5, 5))
pop_by_size = df.groupby('album_size_bucket')['popularity'].mean().reindex(order)
bars = ax.bar(order, pop_by_size.values, color=[ACCENT_GOLD, ATLANTIC_BLUE, ATLANTIC_BLUE, ACCENT_RED])
for b, v in zip(bars, pop_by_size.values):
    ax.text(b.get_x() + b.get_width()/2, v + 0.5, f'{v:.1f}', ha='center', fontweight='bold')
ax.set_ylabel('Avg. Popularity Score')
ax.set_title('Album Dilution Effect: Popularity vs Album Size', fontsize=14, fontweight='bold')
ax.set_xticklabels(order, rotation=15, ha='right')
ax.spines[['top', 'right']].set_visible(False)
plt.tight_layout()
plt.savefig('charts/07_popularity_by_album_size.png', dpi=150, facecolor='white')
plt.close()

# ---- 8. Duration distribution (histogram) ----
fig, ax = plt.subplots(figsize=(7.5, 5))
ax.hist(df['duration_min'], bins=30, color=ATLANTIC_BLUE, edgecolor='white')
ax.axvline(df['duration_min'].mean(), color=ACCENT_RED, linestyle='--', linewidth=2,
           label=f"Mean = {df['duration_min'].mean():.2f} min")
ax.set_xlabel('Duration (minutes)')
ax.set_ylabel('Number of Playlist Entries')
ax.set_title('Song Duration Distribution', fontsize=14, fontweight='bold')
ax.legend(frameon=False)
ax.spines[['top', 'right']].set_visible(False)
plt.tight_layout()
plt.savefig('charts/08_duration_histogram.png', dpi=150, facecolor='white')
plt.close()

# ---- 9. Duration bucket vs popularity ----
fig, ax = plt.subplots(figsize=(7, 5))
d_order = ['Short (<2.5 min)', 'Medium (2.5-3.5 min)', 'Long (>3.5 min)']
pop_by_dur = df.groupby('duration_bucket')['popularity'].mean().reindex(d_order)
bars = ax.bar(d_order, pop_by_dur.values, color=[ACCENT_GOLD, ATLANTIC_BLUE, ACCENT_RED])
for b, v in zip(bars, pop_by_dur.values):
    ax.text(b.get_x() + b.get_width()/2, v + 0.3, f'{v:.1f}', ha='center', fontweight='bold')
ax.set_ylabel('Avg. Popularity Score')
ax.set_title('Popularity by Duration Bucket', fontsize=14, fontweight='bold')
ax.spines[['top', 'right']].set_visible(False)
plt.tight_layout()
plt.savefig('charts/09_popularity_by_duration.png', dpi=150, facecolor='white')
plt.close()

# ---- 10. Content profile radar-style comparison (grouped bar across tiers) ----
fig, ax = plt.subplots(figsize=(8, 5.5))
tiers = ['Top 10', 'Top 25', 'Top 50']
explicit_vals = [df[df['rank_tier'] == t]['is_explicit'].mean() * 100 if t != 'Top 50' else df['is_explicit'].mean()*100 for t in tiers]
single_vals = [(df[df['rank_tier'] == t]['album_type'] == 'single').mean() * 100 if t != 'Top 50' else (df['album_type']=='single').mean()*100 for t in tiers]
x = range(len(tiers))
width = 0.35
ax.bar([i - width/2 for i in x], explicit_vals, width, label='Explicit %', color=ACCENT_RED)
ax.bar([i + width/2 for i in x], single_vals, width, label='Single %', color=ACCENT_GOLD)
ax.set_xticks(list(x))
ax.set_xticklabels(tiers)
ax.set_ylabel('Share (%)')
ax.set_title('Content Attribute Concentration Across Rank Tiers', fontsize=14, fontweight='bold')
ax.legend(frameon=False)
ax.spines[['top', 'right']].set_visible(False)
plt.tight_layout()
plt.savefig('charts/10_content_concentration.png', dpi=150, facecolor='white')
plt.close()

print("All 10 charts saved to charts/")
import os
print(os.listdir('charts'))
