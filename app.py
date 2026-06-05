import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np

# ─── PAGE CONFIG ─────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="CineScope · Movie Intelligence",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── CUSTOM CSS ──────────────────────────────────────────────────────────────
st.markdown("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;700;900&family=DM+Sans:wght@300;400;500;600&display=swap');

  /* Root palette */
  :root {
    --bg:       #0d0d14;
    --surface:  #14141f;
    --card:     #1c1c2e;
    --border:   #2a2a40;
    --gold:     #f5c518;
    --gold2:    #e8a000;
    --teal:     #00c9b1;
    --red:      #e05252;
    --text:     #e8e8f0;
    --muted:    #7c7c99;
    --radius:   14px;
  }

  /* Global resets */
  html, body, [class*="css"] {
    background-color: var(--bg) !important;
    color: var(--text) !important;
    font-family: 'DM Sans', sans-serif;
  }

  /* Sidebar */
  [data-testid="stSidebar"] {
    background: var(--surface) !important;
    border-right: 1px solid var(--border);
  }
  [data-testid="stSidebar"] .stMarkdown h2 {
    color: var(--gold);
    font-family: 'Playfair Display', serif;
  }

  /* Hide default header */
  header[data-testid="stHeader"] { background: transparent !important; }
  #MainMenu, footer { visibility: hidden; }

  /* Metric cards */
  [data-testid="metric-container"] {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 1rem 1.2rem;
    transition: border-color 0.2s;
  }
  [data-testid="metric-container"]:hover { border-color: var(--gold); }
  [data-testid="stMetricLabel"]  { color: var(--muted) !important; font-size: 0.78rem; text-transform: uppercase; letter-spacing: 0.08em; }
  [data-testid="stMetricValue"]  { color: var(--text)  !important; font-size: 1.6rem; font-weight: 600; }
  [data-testid="stMetricDelta"]  { font-size: 0.82rem; }

  /* Dataframe */
  [data-testid="stDataFrame"] {
    background: var(--card) !important;
    border-radius: var(--radius);
    border: 1px solid var(--border);
  }

  /* Tabs */
  .stTabs [data-baseweb="tab-list"] {
    background: var(--surface);
    border-radius: 10px;
    padding: 4px;
    gap: 4px;
    border-bottom: none;
  }
  .stTabs [data-baseweb="tab"] {
    background: transparent;
    color: var(--muted);
    border-radius: 8px;
    font-weight: 500;
    font-size: 0.9rem;
    border: none;
    padding: 8px 20px;
  }
  .stTabs [aria-selected="true"] {
    background: var(--gold) !important;
    color: #0d0d14 !important;
    font-weight: 600;
  }

  /* Sliders & selects */
  .stSlider [data-baseweb="slider"] { color: var(--gold); }
  .stMultiSelect [data-baseweb="tag"] {
    background: var(--gold2) !important;
    color: #0d0d14 !important;
    border-radius: 6px;
  }

  /* Selectbox */
  .stSelectbox > div > div {
    background: var(--card) !important;
    border-color: var(--border) !important;
    color: var(--text) !important;
    border-radius: 8px;
  }

  /* Section headers */
  .section-title {
    font-family: 'Playfair Display', serif;
    font-size: 1.5rem;
    font-weight: 700;
    color: var(--text);
    border-left: 4px solid var(--gold);
    padding-left: 12px;
    margin-bottom: 16px;
    margin-top: 8px;
  }

  /* Movie card grid */
  .movie-card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 18px;
    margin-bottom: 12px;
    transition: all 0.2s;
  }
  .movie-card:hover {
    border-color: var(--gold);
    transform: translateY(-2px);
    box-shadow: 0 8px 32px rgba(245,197,24,0.08);
  }
  .movie-title {
    font-family: 'Playfair Display', serif;
    font-size: 1.1rem;
    font-weight: 700;
    color: var(--gold);
    margin-bottom: 4px;
  }
  .movie-meta { font-size: 0.82rem; color: var(--muted); margin-bottom: 8px; }
  .movie-info { font-size: 0.88rem; color: var(--text); }
  .star-badge {
    display: inline-block;
    background: var(--gold);
    color: #0d0d14;
    font-weight: 700;
    font-size: 0.85rem;
    border-radius: 6px;
    padding: 2px 8px;
    margin-right: 6px;
  }
  .genre-badge {
    display: inline-block;
    background: rgba(0,201,177,0.15);
    color: var(--teal);
    border: 1px solid var(--teal);
    font-size: 0.75rem;
    border-radius: 4px;
    padding: 2px 8px;
    margin-right: 4px;
  }
  .platform-badge {
    display: inline-block;
    background: rgba(245,197,24,0.1);
    color: var(--gold);
    border: 1px solid var(--gold2);
    font-size: 0.75rem;
    border-radius: 4px;
    padding: 2px 8px;
  }
  .award-badge {
    display: inline-block;
    background: rgba(224,82,82,0.12);
    color: var(--red);
    border: 1px solid var(--red);
    font-size: 0.72rem;
    border-radius: 4px;
    padding: 2px 8px;
    margin-left: 4px;
  }

  /* Hero banner */
  .hero-banner {
    background: linear-gradient(135deg, #1c1c2e 0%, #0d0d14 60%, #1a1208 100%);
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: 36px 40px;
    margin-bottom: 24px;
    position: relative;
    overflow: hidden;
  }
  .hero-banner::before {
    content: "🎬";
    position: absolute;
    right: 40px;
    top: 50%;
    transform: translateY(-50%);
    font-size: 6rem;
    opacity: 0.08;
  }
  .hero-title {
    font-family: 'Playfair Display', serif;
    font-size: 2.4rem;
    font-weight: 900;
    color: var(--gold);
    margin: 0;
    line-height: 1.1;
  }
  .hero-sub {
    color: var(--muted);
    font-size: 1rem;
    margin-top: 6px;
    font-weight: 300;
    letter-spacing: 0.03em;
  }

  /* Plot container */
  .plot-box {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 4px;
    margin-bottom: 16px;
  }

  /* Divider */
  hr { border-color: var(--border) !important; }

  /* Scrollbar */
  ::-webkit-scrollbar { width: 6px; height: 6px; }
  ::-webkit-scrollbar-track { background: var(--surface); }
  ::-webkit-scrollbar-thumb { background: var(--border); border-radius: 4px; }
  ::-webkit-scrollbar-thumb:hover { background: var(--gold2); }

  /* Expander */
  .streamlit-expanderHeader {
    background: var(--card) !important;
    border-radius: var(--radius) !important;
    color: var(--text) !important;
    font-weight: 500;
  }

  /* Input text */
  .stTextInput > div > input {
    background: var(--card) !important;
    border: 1px solid var(--border) !important;
    color: var(--text) !important;
    border-radius: 8px;
  }
  .stTextInput > div > input:focus {
    border-color: var(--gold) !important;
    box-shadow: 0 0 0 1px var(--gold);
  }
</style>
""", unsafe_allow_html=True)

# ─── LOAD DATA ────────────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv("bollywood_movies.csv")
    df["release_date"] = pd.to_datetime(df["release_date"], errors="coerce")
    df["decade"] = (df["year"] // 10 * 10).astype(str) + "s"
    df["profit_m"] = df["profit_usd"] / 1e6
    df["budget_m"] = df["budget_usd"] / 1e6
    df["revenue_m"] = df["revenue_usd"] / 1e6
    return df

df = load_data()

# ─── PLOTLY THEME ─────────────────────────────────────────────────────────────
PLOTLY_TEMPLATE = dict(
    layout=dict(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="DM Sans", color="#e8e8f0", size=12),
        colorway=["#f5c518", "#00c9b1", "#e05252", "#7b68ee", "#52c0e0", "#e08052", "#52e099"],
        xaxis=dict(gridcolor="#2a2a40", linecolor="#2a2a40", zerolinecolor="#2a2a40"),
        yaxis=dict(gridcolor="#2a2a40", linecolor="#2a2a40", zerolinecolor="#2a2a40"),
        legend=dict(bgcolor="rgba(0,0,0,0)", bordercolor="#2a2a40"),
        hoverlabel=dict(bgcolor="#1c1c2e", bordercolor="#2a2a40", font_color="#e8e8f0"),
        margin=dict(l=16, r=16, t=32, b=16),
    )
)

def apply_theme(fig):
    fig.update_layout(**PLOTLY_TEMPLATE["layout"])
    return fig

# ─── SIDEBAR ─────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🎬 CineScope")
    st.markdown("<p style='color:#7c7c99;font-size:0.82rem;margin-top:-10px;'>Movie Intelligence Dashboard</p>", unsafe_allow_html=True)
    st.markdown("---")

    st.markdown("### 🔍 Filters")

    year_range = st.slider("Release Year", int(df.year.min()), int(df.year.max()), (2000, 2024))

    rating_range = st.slider("IMDb Rating", float(df.rating.min()), float(df.rating.max()), (6.0, 10.0), step=0.1)

    genres_all = sorted(df["genre"].unique())
    selected_genres = st.multiselect("Genres", genres_all, default=[])

    platforms_all = sorted(df["streaming_platform"].unique())
    selected_platforms = st.multiselect("Streaming Platform", platforms_all, default=[])

    directors_all = sorted(df["director"].unique())
    selected_director = st.selectbox("Director", ["All"] + directors_all)

    languages_all = sorted(df["language"].unique())
    selected_language = st.selectbox("Language", ["All"] + languages_all)

    age_ratings = sorted(df["age_rating"].unique())
    selected_age = st.multiselect("Age Rating", age_ratings, default=[])

    award_filter = st.selectbox("Awards", ["All", "Award Winners Only", "Oscar Winners", "No Awards"])

    runtime_range = st.slider("Runtime (min)", int(df.runtime_min.min()), int(df.runtime_min.max()), (60, 210))

    st.markdown("---")
    st.markdown("### 🎯 Sort & Limit")
    sort_by = st.selectbox("Sort By", ["rating", "votes", "revenue_usd", "budget_usd", "year", "popularity_score", "metascore"])
    sort_order = st.radio("Order", ["Descending ↓", "Ascending ↑"], horizontal=True)
    top_n = st.slider("Results Shown", 10, 100, 20)


# ─── FILTER LOGIC ─────────────────────────────────────────────────────────────
fdf = df.copy()
fdf = fdf[(fdf.year >= year_range[0]) & (fdf.year <= year_range[1])]
fdf = fdf[(fdf.rating >= rating_range[0]) & (fdf.rating <= rating_range[1])]
fdf = fdf[(fdf.runtime_min >= runtime_range[0]) & (fdf.runtime_min <= runtime_range[1])]
if selected_genres:
    fdf = fdf[fdf.genre.isin(selected_genres)]
if selected_platforms:
    fdf = fdf[fdf.streaming_platform.isin(selected_platforms)]
if selected_director != "All":
    fdf = fdf[fdf.director == selected_director]
if selected_language != "All":
    fdf = fdf[fdf.language == selected_language]
if selected_age:
    fdf = fdf[fdf.age_rating.isin(selected_age)]
if award_filter == "Award Winners Only":
    fdf = fdf[fdf.awards != "None"]
elif award_filter == "Oscar Winners":
    fdf = fdf[fdf.awards == "Oscar Winner"]
elif award_filter == "No Awards":
    fdf = fdf[fdf.awards == "None"]

ascending = sort_order == "Ascending ↑"
fdf = fdf.sort_values(sort_by, ascending=ascending)

# ─── MAIN CONTENT ─────────────────────────────────────────────────────────────

# Hero Banner
st.markdown("""
<div class="hero-banner">
  <div class="hero-title">CineScope</div>
  <div class="hero-sub">Explore · Analyse · Discover — Your Complete Movie Intelligence Platform</div>
</div>
""", unsafe_allow_html=True)

# KPI Metrics
st.markdown('<div class="section-title">📊 Overview</div>', unsafe_allow_html=True)
k1, k2, k3, k4, k5, k6 = st.columns(6)
k1.metric("🎬 Total Movies", f"{len(fdf):,}")
k2.metric("⭐ Avg Rating", f"{fdf.rating.mean():.2f}" if len(fdf) else "—")
k3.metric("💰 Avg Budget", f"${fdf.budget_m.mean():.1f}M" if len(fdf) else "—")
k4.metric("🎟 Avg Revenue", f"${fdf.revenue_m.mean():.1f}M" if len(fdf) else "—")
k5.metric("⏱ Avg Runtime", f"{fdf.runtime_min.mean():.0f} min" if len(fdf) else "—")
k6.metric("🏆 Award Winners", f"{(fdf.awards != 'None').sum():,}")

st.markdown("<br>", unsafe_allow_html=True)

# ─── TABS ─────────────────────────────────────────────────────────────────────
tabs = st.tabs(["🎬 Browse", "📈 Analytics", "💰 Financials", "🗺️ Explore", "🤖 Recommend"])

# ── TAB 1: BROWSE ─────────────────────────────────────────────────────────────
with tabs[0]:
    col_search, col_info = st.columns([3, 1])
    with col_search:
        search_query = st.text_input("🔍 Search by title, director, or cast...", "")
    with col_info:
        st.markdown(f"<p style='color:#7c7c99;margin-top:32px;font-size:0.85rem;'>Showing {min(top_n, len(fdf))} of {len(fdf)} results</p>", unsafe_allow_html=True)

    display_df = fdf.copy()
    if search_query:
        q = search_query.lower()
        display_df = display_df[
            display_df.title.str.lower().str.contains(q) |
            display_df.director.str.lower().str.contains(q) |
            display_df.cast.str.lower().str.contains(q)
        ]

    display_df = display_df.head(top_n)

    if display_df.empty:
        st.warning("No movies match your filters. Try adjusting the sidebar settings.")
    else:
        cols_per_row = 2
        rows = [display_df.iloc[i:i+cols_per_row] for i in range(0, len(display_df), cols_per_row)]
        for row in rows:
            cols = st.columns(cols_per_row)
            for col, (_, m) in zip(cols, row.iterrows()):
                award_html = f'<span class="award-badge">🏆 {m.awards}</span>' if m.awards != "None" else ""
                sequel_html = '<span class="award-badge" style="background:rgba(123,104,238,0.15);color:#7b68ee;border-color:#7b68ee;">Sequel</span>' if m.sequel else ""
                with col:
                    st.markdown(f"""
                    <div class="movie-card">
                      <div class="movie-title">{m.title}</div>
                      <div class="movie-meta">{m.year} &nbsp;·&nbsp; {m.country} &nbsp;·&nbsp; {m.language} &nbsp;·&nbsp; {m.runtime_min} min &nbsp;·&nbsp; {m.age_rating}</div>
                      <div style="margin-bottom:8px;">
                        <span class="star-badge">★ {m.rating}</span>
                        <span class="genre-badge">{m.genre}</span>
                        <span class="genre-badge">{m.sub_genre}</span>
                        <span class="platform-badge">📺 {m.streaming_platform}</span>
                        {award_html}{sequel_html}
                      </div>
                      <div class="movie-info">🎬 <b>Dir:</b> {m.director}</div>
                      <div class="movie-info">🎭 {m.cast}</div>
                      <div class="movie-info" style="color:#7c7c99;font-style:italic;margin-top:4px;">"{m.tagline}"</div>
                      <div style="margin-top:10px;display:flex;gap:16px;">
                        <span style="font-size:0.8rem;color:#7c7c99;">Budget <b style="color:#e8e8f0;">${m.budget_m:.1f}M</b></span>
                        <span style="font-size:0.8rem;color:#7c7c99;">Revenue <b style="color:#00c9b1;">${m.revenue_m:.1f}M</b></span>
                        <span style="font-size:0.8rem;color:#7c7c99;">ROI <b style="color:{'#00c9b1' if m.roi_percent > 0 else '#e05252'};">{m.roi_percent:+.0f}%</b></span>
                      </div>
                    </div>
                    """, unsafe_allow_html=True)

# ── TAB 2: ANALYTICS ──────────────────────────────────────────────────────────
with tabs[1]:
    st.markdown('<div class="section-title">📈 Data Analytics</div>', unsafe_allow_html=True)

    row1c1, row1c2 = st.columns(2)

    with row1c1:
        st.markdown('<div class="plot-box">', unsafe_allow_html=True)
        genre_counts = fdf.genre.value_counts().reset_index()
        genre_counts.columns = ["genre", "count"]
        fig = px.bar(genre_counts, x="count", y="genre", orientation="h",
                     title="Movies by Genre", color="count",
                     color_continuous_scale=[[0,"#2a2a40"],[1,"#f5c518"]])
        fig.update_traces(marker_line_width=0)
        fig.update_coloraxes(showscale=False)
        apply_theme(fig)
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with row1c2:
        st.markdown('<div class="plot-box">', unsafe_allow_html=True)
        platform_counts = fdf.streaming_platform.value_counts().reset_index()
        platform_counts.columns = ["platform", "count"]
        fig2 = px.pie(platform_counts, names="platform", values="count",
                      title="Distribution by Platform",
                      hole=0.5,
                      color_discrete_sequence=["#f5c518","#00c9b1","#e05252","#7b68ee","#52c0e0","#e08052","#52e099","#f5a623","#c0e052","#e052c0","#52e0d0"])
        fig2.update_traces(textposition="outside", textinfo="percent+label")
        apply_theme(fig2)
        st.plotly_chart(fig2, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    row2c1, row2c2 = st.columns(2)

    with row2c1:
        st.markdown('<div class="plot-box">', unsafe_allow_html=True)
        yearly = fdf.groupby("year").agg(avg_rating=("rating","mean"), count=("movie_id","count")).reset_index()
        fig3 = go.Figure()
        fig3.add_trace(go.Scatter(x=yearly.year, y=yearly.avg_rating, mode="lines+markers",
                                   name="Avg Rating", line=dict(color="#f5c518", width=2.5),
                                   marker=dict(size=5), fill="tozeroy",
                                   fillcolor="rgba(245,197,24,0.08)"))
        fig3.update_layout(title="Average Rating Over Years", xaxis_title="Year", yaxis_title="Avg Rating")
        apply_theme(fig3)
        st.plotly_chart(fig3, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with row2c2:
        st.markdown('<div class="plot-box">', unsafe_allow_html=True)
        fig4 = px.histogram(fdf, x="rating", nbins=30, title="Rating Distribution",
                             color_discrete_sequence=["#00c9b1"])
        fig4.update_traces(marker_line_width=0.5, marker_line_color="#0d0d14")
        apply_theme(fig4)
        st.plotly_chart(fig4, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    row3c1, row3c2 = st.columns(2)

    with row3c1:
        st.markdown('<div class="plot-box">', unsafe_allow_html=True)
        genre_rating = fdf.groupby("genre")["rating"].mean().sort_values(ascending=False).reset_index()
        fig5 = px.bar(genre_rating, x="genre", y="rating", title="Avg Rating by Genre",
                      color="rating", color_continuous_scale=[[0,"#2a2a40"],[1,"#f5c518"]])
        fig5.update_traces(marker_line_width=0)
        fig5.update_coloraxes(showscale=False)
        apply_theme(fig5)
        st.plotly_chart(fig5, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with row3c2:
        st.markdown('<div class="plot-box">', unsafe_allow_html=True)
        decade_count = fdf.groupby("decade").size().reset_index(name="count")
        fig6 = px.bar(decade_count, x="decade", y="count", title="Movies per Decade",
                      color="count", color_continuous_scale=[[0,"#1c1c2e"],[1,"#e05252"]])
        fig6.update_traces(marker_line_width=0)
        fig6.update_coloraxes(showscale=False)
        apply_theme(fig6)
        st.plotly_chart(fig6, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="plot-box">', unsafe_allow_html=True)
    runtime_genre = fdf.groupby("genre")["runtime_min"].mean().sort_values(ascending=False).reset_index()
    fig7 = px.bar(runtime_genre, x="genre", y="runtime_min", title="Average Runtime by Genre (minutes)",
                  color="runtime_min", color_continuous_scale=[[0,"#1c1c2e"],[1,"#7b68ee"]])
    fig7.update_traces(marker_line_width=0)
    fig7.update_coloraxes(showscale=False)
    apply_theme(fig7)
    st.plotly_chart(fig7, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ── TAB 3: FINANCIALS ─────────────────────────────────────────────────────────
with tabs[2]:
    st.markdown('<div class="section-title">💰 Box Office & Financials</div>', unsafe_allow_html=True)

    fc1, fc2, fc3 = st.columns(3)
    fc1.metric("💵 Total Revenue", f"${fdf.revenue_m.sum()/1000:.1f}B")
    fc2.metric("🏗 Total Budget", f"${fdf.budget_m.sum()/1000:.1f}B")
    fc3.metric("📈 Total Profit", f"${fdf.profit_m.sum()/1000:.1f}B")

    st.markdown("<br>", unsafe_allow_html=True)

    r1c1, r1c2 = st.columns(2)
    with r1c1:
        st.markdown('<div class="plot-box">', unsafe_allow_html=True)
        fig_bubble = px.scatter(fdf.sample(min(300, len(fdf)), random_state=42),
                                x="budget_m", y="revenue_m",
                                size="votes", color="rating",
                                hover_data=["title","director","genre"],
                                color_continuous_scale=[[0,"#e05252"],[0.5,"#f5c518"],[1,"#00c9b1"]],
                                title="Budget vs Revenue (bubble = votes)",
                                labels={"budget_m":"Budget ($M)", "revenue_m":"Revenue ($M)"})
        fig_bubble.update_traces(marker=dict(line=dict(width=0.5, color="#0d0d14")))
        apply_theme(fig_bubble)
        st.plotly_chart(fig_bubble, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with r1c2:
        st.markdown('<div class="plot-box">', unsafe_allow_html=True)
        genre_rev = fdf.groupby("genre")["revenue_m"].mean().sort_values(ascending=False).reset_index()
        fig_grev = px.bar(genre_rev, x="genre", y="revenue_m", title="Avg Revenue by Genre ($M)",
                          color="revenue_m", color_continuous_scale=[[0,"#1c1c2e"],[1,"#00c9b1"]])
        fig_grev.update_traces(marker_line_width=0)
        fig_grev.update_coloraxes(showscale=False)
        apply_theme(fig_grev)
        st.plotly_chart(fig_grev, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="plot-box">', unsafe_allow_html=True)
    top_revenue = fdf.nlargest(20, "revenue_m")[["title","genre","director","year","budget_m","revenue_m","profit_m","roi_percent","rating"]]
    top_revenue.columns = ["Title","Genre","Director","Year","Budget($M)","Revenue($M)","Profit($M)","ROI%","Rating"]
    st.markdown("#### 🏆 Top 20 Movies by Revenue")
    st.dataframe(top_revenue.style.background_gradient(subset=["Revenue($M)","ROI%","Rating"],
                                                        cmap="YlOrBr"),
                 use_container_width=True, height=420)
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="plot-box">', unsafe_allow_html=True)
    fig_roi = px.box(fdf, x="genre", y="roi_percent", title="ROI Distribution by Genre (%)",
                     color="genre", color_discrete_sequence=["#f5c518","#00c9b1","#e05252","#7b68ee","#52c0e0","#e08052","#52e099","#f5a623","#c0e052","#e052c0","#52e0d0","#a023e0","#23e0a0","#e0a023","#23a0e0"])
    fig_roi.update_traces(marker_line_width=0.5)
    apply_theme(fig_roi)
    st.plotly_chart(fig_roi, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ── TAB 4: EXPLORE ────────────────────────────────────────────────────────────
with tabs[3]:
    st.markdown('<div class="section-title">🗺️ Deep Exploration</div>', unsafe_allow_html=True)

    ec1, ec2 = st.columns(2)
    with ec1:
        st.markdown('<div class="plot-box">', unsafe_allow_html=True)
        top_dirs = fdf.groupby("director").agg(count=("movie_id","count"), avg_rating=("rating","mean")).reset_index()
        top_dirs = top_dirs[top_dirs["count"] >= 3].sort_values("avg_rating", ascending=False).head(15)
        fig_d = px.scatter(top_dirs, x="count", y="avg_rating", size="count",
                           text="director", title="Top Directors (≥3 films)",
                           labels={"count":"# Films","avg_rating":"Avg Rating"},
                           color="avg_rating", color_continuous_scale=[[0,"#e05252"],[1,"#f5c518"]])
        fig_d.update_traces(textposition="top center", marker=dict(line=dict(width=0)))
        fig_d.update_coloraxes(showscale=False)
        apply_theme(fig_d)
        st.plotly_chart(fig_d, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with ec2:
        st.markdown('<div class="plot-box">', unsafe_allow_html=True)
        lang_counts = fdf.groupby("language").agg(count=("movie_id","count"), avg_rating=("rating","mean")).reset_index()
        fig_l = px.bar(lang_counts.sort_values("count",ascending=False), x="language", y="count",
                       title="Movies by Language", color="avg_rating",
                       color_continuous_scale=[[0,"#2a2a40"],[1,"#f5c518"]],
                       labels={"count":"# Movies","avg_rating":"Avg Rating"})
        fig_l.update_traces(marker_line_width=0)
        apply_theme(fig_l)
        st.plotly_chart(fig_l, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="plot-box">', unsafe_allow_html=True)
    award_data = fdf.awards.value_counts().reset_index()
    award_data.columns = ["award","count"]
    fig_aw = px.treemap(award_data, path=["award"], values="count",
                        title="Award Distribution",
                        color="count", color_continuous_scale=[[0,"#1c1c2e"],[1,"#f5c518"]])
    apply_theme(fig_aw)
    st.plotly_chart(fig_aw, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

    ec3, ec4 = st.columns(2)
    with ec3:
        st.markdown('<div class="plot-box">', unsafe_allow_html=True)
        age_data = fdf.groupby("age_rating").agg(count=("movie_id","count"), avg_rating=("rating","mean")).reset_index()
        fig_age = px.bar(age_data.sort_values("count",ascending=False), x="age_rating", y="count",
                         title="Movies by Age Rating", color="avg_rating",
                         color_continuous_scale=[[0,"#e05252"],[1,"#00c9b1"]],
                         labels={"count":"# Movies"})
        fig_age.update_traces(marker_line_width=0)
        apply_theme(fig_age)
        st.plotly_chart(fig_age, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with ec4:
        st.markdown('<div class="plot-box">', unsafe_allow_html=True)
        fig_hm = px.density_heatmap(fdf, x="year", y="genre",
                                     title="Movie Density: Year × Genre",
                                     color_continuous_scale=[[0,"#0d0d14"],[1,"#f5c518"]])
        apply_theme(fig_hm)
        st.plotly_chart(fig_hm, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="plot-box">', unsafe_allow_html=True)
    fig_3d = px.scatter_3d(fdf.sample(min(400, len(fdf)), random_state=42),
                            x="budget_m", y="rating", z="revenue_m",
                            color="genre", size="popularity_score",
                            hover_data=["title","director"],
                            title="3D: Budget · Rating · Revenue",
                            labels={"budget_m":"Budget($M)","revenue_m":"Revenue($M)"})
    fig_3d.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                          font=dict(color="#e8e8f0"), margin=dict(l=0,r=0,t=40,b=0))
    st.plotly_chart(fig_3d, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ── TAB 5: RECOMMEND ──────────────────────────────────────────────────────────
with tabs[4]:
    st.markdown('<div class="section-title">🤖 Smart Recommendations</div>', unsafe_allow_html=True)

    st.markdown("<p style='color:#7c7c99;'>Fill in your preferences and get personalised movie picks from the dataset.</p>", unsafe_allow_html=True)

    rc1, rc2, rc3 = st.columns(3)
    with rc1:
        pref_genre = st.multiselect("Favourite Genres", genres_all, default=["Drama","Thriller"])
        pref_min_rating = st.slider("Minimum Rating", 5.0, 9.5, 7.0, 0.1)
    with rc2:
        pref_platform = st.multiselect("Preferred Platform", platforms_all, default=[])
        pref_year_min = st.slider("Released After", 1980, 2024, 2000)
    with rc3:
        pref_max_runtime = st.slider("Max Runtime (min)", 60, 210, 150)
        pref_award = st.checkbox("Award-winning films only", False)

    if st.button("🎬 Generate Recommendations", type="primary"):
        rec_df = df.copy()
        if pref_genre:
            rec_df = rec_df[rec_df.genre.isin(pref_genre)]
        if pref_platform:
            rec_df = rec_df[rec_df.streaming_platform.isin(pref_platform)]
        if pref_award:
            rec_df = rec_df[rec_df.awards != "None"]
        rec_df = rec_df[rec_df.rating >= pref_min_rating]
        rec_df = rec_df[rec_df.year >= pref_year_min]
        rec_df = rec_df[rec_df.runtime_min <= pref_max_runtime]

        # Scoring
        rec_df = rec_df.copy()
        rec_df["score"] = (
            (rec_df["rating"] / 10) * 0.5 +
            (rec_df["metascore"] / 100) * 0.25 +
            np.log1p(rec_df["votes"]) / np.log1p(rec_df["votes"].max()) * 0.15 +
            (rec_df["popularity_score"] / rec_df["popularity_score"].max()) * 0.1
        )
        rec_df = rec_df.sort_values("score", ascending=False).head(12)

        if rec_df.empty:
            st.warning("No movies match your preferences. Try relaxing some filters.")
        else:
            st.success(f"✨ Found {len(rec_df)} great picks for you!")
            st.markdown("<br>", unsafe_allow_html=True)
            cols = st.columns(2)
            for idx, (_, m) in enumerate(rec_df.iterrows()):
                award_html = f'<span class="award-badge">🏆 {m.awards}</span>' if m.awards != "None" else ""
                with cols[idx % 2]:
                    st.markdown(f"""
                    <div class="movie-card" style="border-color:#2a2a60;">
                      <div style="display:flex;justify-content:space-between;align-items:flex-start;">
                        <div class="movie-title">{m.title}</div>
                        <div style="background:rgba(245,197,24,0.12);border:1px solid #f5c518;border-radius:8px;padding:4px 10px;font-size:0.85rem;font-weight:700;color:#f5c518;white-space:nowrap;">Score {m.score:.2f}</div>
                      </div>
                      <div class="movie-meta">{m.year} &nbsp;·&nbsp; {m.country} &nbsp;·&nbsp; {m.runtime_min} min &nbsp;·&nbsp; {m.age_rating}</div>
                      <div style="margin-bottom:8px;">
                        <span class="star-badge">★ {m.rating}</span>
                        <span class="genre-badge">{m.genre}</span>
                        <span class="platform-badge">📺 {m.streaming_platform}</span>
                        {award_html}
                      </div>
                      <div class="movie-info">🎬 <b>Dir:</b> {m.director}</div>
                      <div class="movie-info">🎭 {m.cast}</div>
                      <div class="movie-info" style="color:#7c7c99;font-style:italic;margin-top:4px;">"{m.tagline}"</div>
                    </div>
                    """, unsafe_allow_html=True)
