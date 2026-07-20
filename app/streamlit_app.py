"""
Atlantic Recording Corporation
France Top 50 — Content Compliance & Format Preference Dashboard
Run with: streamlit run streamlit_app.py
"""
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# ---------------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------------
st.set_page_config(
    page_title="Atlantic | France Top 50 Content Analysis",
    page_icon="🎧",
    layout="wide",
)

NAVY = "#0B3D91"
GOLD = "#D4AF37"
RED = "#C8102E"
GREY = "#8C8C8C"

# ---------------------------------------------------------
# STYLE
# ---------------------------------------------------------
st.markdown("""
<style>
.big-title {font-size: 2.1rem; font-weight: 800; color: #0B3D91; margin-bottom:0;}
.subtitle {color: #666; font-size: 1rem; margin-top:0;}
div[data-testid="stMetric"] {
    background-color: #F7F9FC;
    border: 1px solid #E4E9F2;
    border-radius: 10px;
    padding: 12px 10px 6px 10px;
}
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# DATA LOADING
# ---------------------------------------------------------
@st.cache_data
def load_data():
    # Resolve the data file relative to THIS script's location, not the
    # current working directory -- this makes it work whether Streamlit
    # is launched from the app/ folder, the repo root, or Streamlit Cloud
    # (which can run the script from either location depending on how the
    # "main file path" was set during deployment).
    here = Path(__file__).resolve().parent
    candidates = [
        here / "../data/cleaned_data.csv",       # app/ -> ../data (normal layout)
        here / "data/cleaned_data.csv",           # script sits at repo root
        here / "../../data/cleaned_data.csv",     # extra nesting, just in case
    ]
    for path in candidates:
        if path.exists():
            return pd.read_csv(path, parse_dates=["date"])

    # Last resort: search up to 3 levels up from this script for any file
    # named cleaned_data.csv, in case the repo layout differs from expected
    for base in [here, here.parent, here.parent.parent]:
        if base.exists():
            found = list(base.rglob("cleaned_data.csv"))
            if found:
                return pd.read_csv(found[0], parse_dates=["date"])

    # Nothing found anywhere -- show exactly what IS in the repo so the
    # problem is diagnosable straight from the Streamlit Cloud error page
    def list_dir(p, depth=2, prefix=""):
        lines = []
        if depth < 0 or not p.exists():
            return lines
        try:
            for item in sorted(p.iterdir()):
                lines.append(f"{prefix}{item.name}{'/' if item.is_dir() else ''}")
                if item.is_dir() and depth > 0:
                    lines.extend(list_dir(item, depth - 1, prefix + "  "))
        except PermissionError:
            pass
        return lines

    repo_root = here.parent  # assume app/ is one level under repo root
    tree = list_dir(repo_root, depth=2)

    st.error(
        "Could not find `cleaned_data.csv` anywhere near the app.\n\n"
        "**Paths checked:**\n"
        + "\n".join(f"- `{p}`" for p in candidates)
        + "\n\n**What's actually in the repo (from "
        f"`{repo_root}`):**\n```\n" + "\n".join(tree[:60]) + "\n```\n\n"
        "Most likely cause: `data/cleaned_data.csv` was never pushed to "
        "GitHub. Run `git status` locally to check for untracked files, "
        "then `git add data/ && git commit -m \"add data\" && git push`."
    )
    st.stop()

df = load_data()

# ---------------------------------------------------------
# HEADER
# ---------------------------------------------------------
st.markdown('<p class="big-title">🎧 Atlantic Recording Corporation</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Audience Sensitivity, Content Compliance & Format Preference — France Top 50 Playlist</p>', unsafe_allow_html=True)
st.markdown("---")

# ---------------------------------------------------------
# SIDEBAR FILTERS
# ---------------------------------------------------------
st.sidebar.header("🔎 Filters")

min_date, max_date = df["date"].min(), df["date"].max()
date_range = st.sidebar.date_input(
    "Date range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date,
)

rank_tier_choice = st.sidebar.radio(
    "Rank tier",
    options=["Top 10", "Top 25", "Top 50"],
    index=2,
)

explicit_choice = st.sidebar.selectbox(
    "Explicit content",
    options=["All", "Explicit only", "Clean only"],
)

album_type_choice = st.sidebar.selectbox(
    "Album type",
    options=["All", "single", "album"],
)

# ---------------------------------------------------------
# APPLY FILTERS
# ---------------------------------------------------------
if len(date_range) == 2:
    start, end = pd.to_datetime(date_range[0]), pd.to_datetime(date_range[1])
    fdf = df[(df["date"] >= start) & (df["date"] <= end)]
else:
    fdf = df.copy()

tier_max = {"Top 10": 10, "Top 25": 25, "Top 50": 50}[rank_tier_choice]
fdf = fdf[fdf["position"] <= tier_max]

if explicit_choice == "Explicit only":
    fdf = fdf[fdf["is_explicit"] == True]
elif explicit_choice == "Clean only":
    fdf = fdf[fdf["is_explicit"] == False]

if album_type_choice != "All":
    fdf = fdf[fdf["album_type"] == album_type_choice]

if fdf.empty:
    st.warning("No data matches the selected filters. Please widen your selection.")
    st.stop()

# ---------------------------------------------------------
# KPI ROW
# ---------------------------------------------------------
explicit_pct = fdf["is_explicit"].mean() * 100
single_pct = (fdf["album_type"] == "single").mean() * 100
avg_duration = fdf["duration_min"].mean() if "duration_min" in fdf else (fdf["duration_ms"]/60000).mean()
avg_pop = fdf["popularity"].mean()
avg_tracks = fdf["total_tracks"].mean()

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Explicit Share", f"{explicit_pct:.1f}%")
c2.metric("Single Track Share", f"{single_pct:.1f}%")
c3.metric("Avg. Duration", f"{avg_duration:.2f} min")
c4.metric("Avg. Popularity", f"{avg_pop:.1f}")
c5.metric("Avg. Album Size", f"{avg_tracks:.1f} tracks")

st.markdown("###")

# ---------------------------------------------------------
# TABS
# ---------------------------------------------------------
tab1, tab2, tab3, tab4 = st.tabs([
    "🔞 Explicit vs Clean", "💿 Format Analysis", "⏱️ Duration Analysis", "📋 Compliance Summary"
])

# ===================== TAB 1: EXPLICIT ======================
with tab1:
    col1, col2 = st.columns(2)
    with col1:
        counts = fdf["is_explicit"].value_counts().rename({True: "Explicit", False: "Clean"})
        fig = px.pie(values=counts.values, names=counts.index, hole=0.45,
                     color=counts.index, color_discrete_map={"Explicit": RED, "Clean": NAVY},
                     title="Explicit vs Clean Content Share")
        st.plotly_chart(fig, use_container_width=True)
    with col2:
        pop_comp = fdf.groupby("is_explicit")["popularity"].mean().rename({True: "Explicit", False: "Clean"})
        fig2 = px.bar(x=pop_comp.index, y=pop_comp.values, color=pop_comp.index,
                      color_discrete_map={"Explicit": RED, "Clean": NAVY},
                      labels={"x": "", "y": "Avg. Popularity"}, title="Average Popularity: Explicit vs Clean")
        fig2.update_layout(showlegend=False)
        st.plotly_chart(fig2, use_container_width=True)

    st.markdown("**Explicit content share by rank position (rolling by day)**")
    daily_explicit = fdf.groupby("date")["is_explicit"].mean().mul(100).reset_index()
    fig3 = px.line(daily_explicit, x="date", y="is_explicit",
                    labels={"is_explicit": "Explicit Share (%)", "date": "Date"},
                    color_discrete_sequence=[RED])
    st.plotly_chart(fig3, use_container_width=True)

# ===================== TAB 2: FORMAT ======================
with tab2:
    col1, col2 = st.columns(2)
    with col1:
        fmt_counts = fdf["album_type"].value_counts()
        fig = px.pie(values=fmt_counts.values, names=[n.capitalize() for n in fmt_counts.index], hole=0.45,
                     color_discrete_sequence=[NAVY, GOLD], title="Single vs Album Representation")
        st.plotly_chart(fig, use_container_width=True)
    with col2:
        pop_fmt = fdf.groupby("album_type")["popularity"].mean()
        fig2 = px.bar(x=[i.capitalize() for i in pop_fmt.index], y=pop_fmt.values,
                      labels={"x": "", "y": "Avg. Popularity"}, title="Average Popularity by Format",
                      color=pop_fmt.index, color_discrete_sequence=[GOLD, NAVY])
        fig2.update_layout(showlegend=False)
        st.plotly_chart(fig2, use_container_width=True)

    st.markdown("**Album size vs. popularity (dilution effect)**")
    size_order = ["Single Track", "Small Album (2-10)", "Medium Album (11-20)", "Large Album (20+)"]
    pop_by_size = fdf.groupby("album_size_bucket")["popularity"].mean().reindex(size_order).dropna()
    fig3 = px.bar(x=pop_by_size.index, y=pop_by_size.values,
                  labels={"x": "Album Size", "y": "Avg. Popularity"},
                  color=pop_by_size.values, color_continuous_scale=["#C8102E", "#0B3D91"])
    fig3.update_layout(coloraxis_showscale=False)
    st.plotly_chart(fig3, use_container_width=True)

# ===================== TAB 3: DURATION ======================
with tab3:
    fdf["duration_min_calc"] = fdf["duration_ms"] / 60000
    col1, col2 = st.columns([2, 1])
    with col1:
        fig = px.histogram(fdf, x="duration_min_calc", nbins=30, color_discrete_sequence=[NAVY],
                            labels={"duration_min_calc": "Duration (minutes)"}, title="Song Duration Distribution")
        fig.add_vline(x=fdf["duration_min_calc"].mean(), line_dash="dash", line_color=RED,
                      annotation_text=f"Mean {fdf['duration_min_calc'].mean():.2f} min")
        st.plotly_chart(fig, use_container_width=True)
    with col2:
        bucket_dist = fdf["duration_bucket"].value_counts(normalize=True).mul(100)
        fig2 = px.pie(values=bucket_dist.values, names=bucket_dist.index, hole=0.45,
                      color_discrete_sequence=[GOLD, NAVY, RED], title="Duration Buckets")
        st.plotly_chart(fig2, use_container_width=True)

    st.markdown("**Popularity by duration bucket**")
    d_order = ["Short (<2.5 min)", "Medium (2.5-3.5 min)", "Long (>3.5 min)"]
    pop_dur = fdf.groupby("duration_bucket")["popularity"].mean().reindex(d_order).dropna()
    fig3 = px.bar(x=pop_dur.index, y=pop_dur.values, color=pop_dur.index,
                  color_discrete_sequence=[GOLD, NAVY, RED],
                  labels={"x": "", "y": "Avg. Popularity"})
    fig3.update_layout(showlegend=False)
    st.plotly_chart(fig3, use_container_width=True)

# ===================== TAB 4: COMPLIANCE SUMMARY ======================
with tab4:
    st.subheader("Content Compliance Summary Panel")

    tiers = ["Top 10", "Top 25", "Top 50"]
    profile_rows = []
    for t in tiers:
        tmax = {"Top 10": 10, "Top 25": 25, "Top 50": 50}[t]
        sub = fdf[fdf["position"] <= tmax]
        if sub.empty:
            continue
        profile_rows.append({
            "Rank Tier": t,
            "Explicit %": round(sub["is_explicit"].mean() * 100, 1),
            "Single %": round((sub["album_type"] == "single").mean() * 100, 1),
            "Avg Duration (min)": round((sub["duration_ms"] / 60000).mean(), 2),
            "Avg Popularity": round(sub["popularity"].mean(), 1),
            "Avg Album Size": round(sub["total_tracks"].mean(), 1),
        })
    profile_df = pd.DataFrame(profile_rows)
    st.dataframe(profile_df, use_container_width=True, hide_index=True)

    st.markdown("**Content Acceptance Score** — rank-aligned preference (higher = better average rank)")
    fdf_score = fdf.copy()
    fdf_score["score"] = 51 - fdf_score["position"]
    score_by_explicit = fdf_score.groupby("is_explicit")["score"].mean().rename({True: "Explicit", False: "Clean"})
    fig = px.bar(x=score_by_explicit.index, y=score_by_explicit.values, color=score_by_explicit.index,
                 color_discrete_map={"Explicit": RED, "Clean": NAVY},
                 labels={"x": "", "y": "Content Acceptance Score"})
    fig.update_layout(showlegend=False)
    st.plotly_chart(fig, use_container_width=True)

    st.info(
        "💡 **Reading the data:** A higher Content Acceptance Score means that content type "
        "tends to occupy better (lower-numbered) chart positions on average."
    )

    with st.expander("📄 View filtered raw data"):
        st.dataframe(
            fdf[["date", "position", "song", "artist", "popularity", "album_type",
                 "total_tracks", "is_explicit"]].sort_values(["date", "position"]),
            use_container_width=True, hide_index=True,
        )

st.markdown("---")
st.caption("Atlantic Recording Corporation × Unified Mentor · France Top 50 Content Analysis · Data: May 2024 – Nov 2025")
