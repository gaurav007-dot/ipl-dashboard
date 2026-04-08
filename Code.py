
# ================================================
#  🏏 IPL DATA ANALYSIS — PREMIUM STREAMLIT APP
#  Built for First-Year College Students
#  Dataset: IPL Matches 2008-2019
# ================================================

import pandas as pd
import numpy as np
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# ─────────────────────────────────────────────────
#  PAGE CONFIG
# ─────────────────────────────────────────────────
st.set_page_config(
    page_title="IPL Analysis Dashboard",
    page_icon="🏏",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────────
#  CUSTOM CSS — PREMIUM DARK THEME
# ─────────────────────────────────────────────────
st.markdown("""
<style>
/* ── Google Font ── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* ── Dark background ── */
.stApp {
    background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
    color: #e0e0e0;
}

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
    background: rgba(255,255,255,0.04);
    border-right: 1px solid rgba(255,255,255,0.08);
    backdrop-filter: blur(12px);
}
section[data-testid="stSidebar"] * { color: #e0e0e0 !important; }
section[data-testid="stSidebar"] .stRadio label { font-size: 15px; }

/* ── KPI Card ── */
.kpi-card {
    background: rgba(255,255,255,0.07);
    border: 1px solid rgba(255,255,255,0.12);
    border-radius: 16px;
    padding: 22px 20px;
    text-align: center;
    backdrop-filter: blur(10px);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}
.kpi-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 12px 30px rgba(0,0,0,0.4);
}
.kpi-value {
    font-size: 2.2rem;
    font-weight: 800;
    background: linear-gradient(90deg, #f7971e, #ffd200);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.kpi-label {
    font-size: 0.85rem;
    color: #aaa;
    margin-top: 6px;
    text-transform: uppercase;
    letter-spacing: 0.08em;
}

/* ── Section header ── */
.section-header {
    font-size: 1.6rem;
    font-weight: 700;
    color: #fff;
    border-left: 4px solid #ffd200;
    padding-left: 14px;
    margin: 30px 0 20px;
}

/* ── Insight box ── */
.insight-box {
    background: linear-gradient(135deg, rgba(247,151,30,0.15), rgba(255,210,0,0.08));
    border: 1px solid rgba(255,210,0,0.3);
    border-radius: 12px;
    padding: 16px 20px;
    margin: 8px 0;
    font-size: 0.97rem;
    color: #f0f0f0;
}

/* ── Divider ── */
hr { border-color: rgba(255,255,255,0.08) !important; }

/* ── Plotly chart backgrounds ── */
.js-plotly-plot { border-radius: 12px; overflow: hidden; }

/* ── Streamlit widgets ── */
.stSelectbox > div, .stMultiSelect > div, .stSlider { 
    background: rgba(255,255,255,0.06) !important;
    border-radius: 8px !important;
}
label { color: #ccc !important; }

/* ── DataFrames ── */
.stDataFrame { border-radius: 10px; overflow: hidden; }

/* ── Success/Info boxes ── */
.stSuccess { background: rgba(0,200,100,0.1) !important; border-radius: 10px !important; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────
#  LOAD DATA
# ─────────────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv("data.csv")
    df["date"] = pd.to_datetime(df["date"])
    df["year"] = df["date"].dt.year
    return df

df = load_data()

# Plotly consistent dark template
TEMPLATE = "plotly_dark"
GOLD     = "#ffd200"
ORANGE   = "#f7971e"
PALETTE  = px.colors.qualitative.Bold

# ─────────────────────────────────────────────────
#  SIDEBAR
# ─────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🏏 IPL Dashboard")
    st.markdown("---")
    page = st.radio(
        "📂 Navigate",
        [
            "🏠 Home & Overview",
            "📊 Dataset Explorer",
            "🏆 Team Performance",
            "🪙 Toss Analysis",
            "📅 Season Trends",
            "⭐ Players & Venues",
            "⚔️ Head-to-Head",
            "🔍 Custom Filter",

        ],
    )
    st.markdown("---")
    st.markdown("**Dataset Info**")
    st.caption(f"📋 {df.shape[0]} matches · {df.shape[1]} columns")
    seasons = sorted(df["season"].unique())
    st.caption(f"📅 Seasons: {seasons[0]} – {seasons[-1]}")
    st.markdown("---")

# ─────────────────────────────────────────────────
#  HELPER FUNCTIONS
# ─────────────────────────────────────────────────
def kpi(label, value, col):
    col.markdown(
        f"""<div class="kpi-card">
              <div class="kpi-value">{value}</div>
              <div class="kpi-label">{label}</div>
            </div>""",
        unsafe_allow_html=True,
    )

def section(title):
    st.markdown(f'<div class="section-header">{title}</div>', unsafe_allow_html=True)

def insight(text):
    st.markdown(f'<div class="insight-box">💡 {text}</div>', unsafe_allow_html=True)

# ─────────────────────────────────────────────────
#  PAGE 1 — HOME & OVERVIEW
# ─────────────────────────────────────────────────
if page == "🏠 Home & Overview":
    st.markdown(
        """
        <h1 style='text-align:center; font-size:3rem; font-weight:800;
                   background:linear-gradient(90deg,#f7971e,#ffd200);
                   -webkit-background-clip:text; -webkit-text-fill-color:transparent;
                   margin-bottom:4px;'>
            🏏 IPL Data Analysis
        </h1>
        <p style='text-align:center; color:#aaa; font-size:1.1rem; margin-bottom:32px;'>
            A comprehensive statistical dashboard
        </p>
        """,
        unsafe_allow_html=True,
    )

    # ── KPI Row ──
    total_matches   = len(df)
    total_teams     = len(pd.concat([df["team1"], df["team2"]]).unique())
    total_seasons   = df["season"].nunique()
    top_winner      = df["winner"].value_counts().idxmax()
    top_pom         = df["player_of_match"].value_counts().idxmax()
    top_venue       = df["venue"].value_counts().idxmax()

    c1, c2, c3, c4 = st.columns(4)
    kpi("Total Matches",   total_matches,   c1)
    kpi("Teams",           total_teams,     c2)
    kpi("Seasons",         total_seasons,   c3)
    kpi("Most Titles",     top_winner.split()[-1], c4)

    st.markdown("<br>", unsafe_allow_html=True)
    c5, c6, c7, c8 = st.columns(4)
    kpi("Top Player of Match", top_pom,                                c5)
    kpi("Busiest Venue",       top_venue.split(",")[0],                c6)
    kpi("Total Cities",        df["city"].nunique(),                   c7)
    kpi("Avg Win Margin (runs)", int(df[df["win_by_runs"]>0]["win_by_runs"].mean()), c8)

    st.markdown("---")

    # ── Matches per Season bar ──
    section("📅 Total Matches per Season")
    season_counts = df.groupby("season").size().reset_index(name="matches")
    fig = px.bar(
        season_counts, x="season", y="matches",
        color="matches", color_continuous_scale=["#302b63", GOLD],
        template=TEMPLATE, labels={"season": "Season", "matches": "Matches Played"},
    )
    fig.update_layout(showlegend=False, coloraxis_showscale=False,
                      plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig, use_container_width=True)

    # ── Winner pie ──
    section("🏆 Overall Win Distribution (Top 8 Teams)")
    top8 = df["winner"].value_counts().head(8).reset_index()
    top8.columns = ["team", "wins"]
    fig2 = px.pie(
        top8, names="team", values="wins",
        color_discrete_sequence=PALETTE,
        hole=0.45, template=TEMPLATE,
    )
    fig2.update_traces(textposition="inside", textinfo="percent+label")
    fig2.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig2, use_container_width=True)

    st.markdown("---")
    insight(f"**{top_winner}** is the most successful team in IPL history (by match wins).")
    insight(f"**{top_pom}** has won the most Player of the Match awards.")
    insight(f"IPL has been played across **{df['city'].nunique()}** cities over **{total_seasons}** seasons.")


# ─────────────────────────────────────────────────
#  PAGE 2 — DATASET EXPLORER
# ─────────────────────────────────────────────────
elif page == "📊 Dataset Explorer":
    st.markdown('<h2 style="color:#ffd200;">📊 Dataset Explorer</h2>', unsafe_allow_html=True)

    section("🔎 Raw Data Preview")
    n_rows = st.slider("Rows to display", 5, 50, 10)
    st.dataframe(df.head(n_rows), use_container_width=True)

    section("📐 Shape & Columns")
    c1, c2 = st.columns(2)
    with c1:
        st.metric("Rows", df.shape[0])
        st.metric("Columns", df.shape[1])
    with c2:
        st.write("**Column Names**")
        st.write(df.columns.tolist())

    section("📈 Descriptive Statistics")
    st.dataframe(df.describe(include="all"), use_container_width=True)

    section("❗ Missing Values Analysis")
    missing = df.isnull().sum().reset_index()
    missing.columns = ["Column", "Missing Count"]
    missing["Missing %"] = (missing["Missing Count"] / len(df) * 100).round(2)
    missing = missing[missing["Missing Count"] > 0].sort_values("Missing Count", ascending=False)

    if missing.empty:
        st.success("✅ No missing values found!")
    else:
        st.dataframe(missing, use_container_width=True)
        fig = px.bar(
            missing, x="Column", y="Missing %",
            color="Missing %", color_continuous_scale=["#302b63", "#e74c3c"],
            template=TEMPLATE, title="Missing Value Percentage per Column",
        )
        fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                          coloraxis_showscale=False)
        st.plotly_chart(fig, use_container_width=True)

    section("📊 Data Type Distribution")
    dtype_df = df.dtypes.reset_index()
    dtype_df.columns = ["Column", "Data Type"]
    dtype_df["Data Type"] = dtype_df["Data Type"].astype(str)
    fig3 = px.pie(
        dtype_df["Data Type"].value_counts().reset_index(),
        names="Data Type", values="count",
        color_discrete_sequence=PALETTE, hole=0.4,
        template=TEMPLATE, title="Data Types Breakdown",
    )
    fig3.update_layout(paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig3, use_container_width=True)


# ─────────────────────────────────────────────────
#  PAGE 3 — TEAM PERFORMANCE
# ─────────────────────────────────────────────────
elif page == "🏆 Team Performance":
    st.markdown('<h2 style="color:#ffd200;">🏆 Team Performance Analysis</h2>', unsafe_allow_html=True)

    # Compute team stats
    all_teams = sorted(pd.concat([df["team1"], df["team2"]]).unique())
    stats = []
    for t in all_teams:
        played = len(df[(df["team1"] == t) | (df["team2"] == t)])
        won    = len(df[df["winner"] == t])
        lost   = played - won
        win_pct = round(won / played * 100, 1) if played > 0 else 0
        stats.append({"Team": t, "Played": played, "Won": won, "Lost": lost, "Win %": win_pct})

    stats_df = pd.DataFrame(stats).sort_values("Win %", ascending=False).reset_index(drop=True)

    section("📊 Win Percentage by Team")
    fig = px.bar(
        stats_df, x="Team", y="Win %",
        color="Win %", color_continuous_scale=["#302b63", GOLD],
        template=TEMPLATE, text="Win %",
    )
    fig.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
    fig.update_layout(xaxis_tickangle=-35, paper_bgcolor="rgba(0,0,0,0)",
                      plot_bgcolor="rgba(0,0,0,0)", coloraxis_showscale=False)
    st.plotly_chart(fig, use_container_width=True)

    section("📋 Full Team Stats Table")
    st.dataframe(stats_df, use_container_width=True)

    section("⚖️ Wins vs Losses (Top 8 Teams)")
    top8 = stats_df.head(8)
    fig2 = go.Figure()
    fig2.add_trace(go.Bar(name="Won", x=top8["Team"], y=top8["Won"],
                          marker_color=GOLD))
    fig2.add_trace(go.Bar(name="Lost", x=top8["Team"], y=top8["Lost"],
                          marker_color="#e74c3c"))
    fig2.update_layout(barmode="group", template=TEMPLATE,
                       paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig2, use_container_width=True)

    section("📦 Matches Played Distribution")
    fig3 = px.bar(
        stats_df.sort_values("Played", ascending=False),
        x="Team", y="Played", color="Played",
        color_continuous_scale=["#302b63", "#f7971e"],
        template=TEMPLATE,
    )
    fig3.update_layout(xaxis_tickangle=-35, paper_bgcolor="rgba(0,0,0,0)",
                       plot_bgcolor="rgba(0,0,0,0)", coloraxis_showscale=False)
    st.plotly_chart(fig3, use_container_width=True)

    st.markdown("---")
    best = stats_df.iloc[0]
    insight(f"**{best['Team']}** has the highest win rate of **{best['Win %']}%** across {best['Played']} matches.")
    insight(f"The team with the most matches played is **{stats_df.sort_values('Played',ascending=False).iloc[0]['Team']}**.")


# ─────────────────────────────────────────────────
#  PAGE 4 — TOSS ANALYSIS
# ─────────────────────────────────────────────────
elif page == "🪙 Toss Analysis":
    st.markdown('<h2 style="color:#ffd200;">🪙 Toss Analysis</h2>', unsafe_allow_html=True)

    section("🎯 Toss Decision Distribution")
    toss_dec = df["toss_decision"].value_counts().reset_index()
    toss_dec.columns = ["Decision", "Count"]
    fig = px.pie(toss_dec, names="Decision", values="Count",
                 color_discrete_sequence=[GOLD, "#e74c3c"],
                 hole=0.45, template=TEMPLATE)
    fig.update_layout(paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig, use_container_width=True)

    section("🤝 Toss Win → Match Win Analysis")
    df["toss_match_win"] = df["toss_winner"] == df["winner"]
    toss_win_rate = df["toss_match_win"].mean() * 100

    c1, c2 = st.columns(2)
    c1.metric("Toss Winner also Won Match", f"{toss_win_rate:.1f}%")
    c2.metric("Toss Winner Lost Match", f"{100 - toss_win_rate:.1f}%")

    toss_effect = df["toss_match_win"].value_counts().reset_index()
    toss_effect.columns = ["Toss=Match Win?", "Count"]
    toss_effect["Toss=Match Win?"] = toss_effect["Toss=Match Win?"].map({True: "Yes", False: "No"})
    fig2 = px.bar(toss_effect, x="Toss=Match Win?", y="Count",
                  color="Toss=Match Win?",
                  color_discrete_map={"Yes": GOLD, "No": "#e74c3c"},
                  template=TEMPLATE, text="Count")
    fig2.update_traces(textposition="outside")
    fig2.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                       showlegend=False)
    st.plotly_chart(fig2, use_container_width=True)

    section("📊 Toss Decision vs Match Result")
    cross = df.groupby(["toss_decision", "toss_match_win"]).size().reset_index(name="count")
    cross["toss_match_win"] = cross["toss_match_win"].map({True: "Won", False: "Lost"})
    fig3 = px.bar(cross, x="toss_decision", y="count", color="toss_match_win",
                  color_discrete_map={"Won": GOLD, "Lost": "#e74c3c"},
                  barmode="group", template=TEMPLATE,
                  labels={"toss_decision": "Toss Decision", "count": "Matches"})
    fig3.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig3, use_container_width=True)

    section("🏅 Most Toss Wins by Team")
    toss_wins = df["toss_winner"].value_counts().reset_index()
    toss_wins.columns = ["Team", "Toss Wins"]
    fig4 = px.bar(toss_wins, x="Team", y="Toss Wins",
                  color="Toss Wins", color_continuous_scale=["#302b63", GOLD],
                  template=TEMPLATE)
    fig4.update_layout(xaxis_tickangle=-35, paper_bgcolor="rgba(0,0,0,0)",
                       plot_bgcolor="rgba(0,0,0,0)", coloraxis_showscale=False)
    st.plotly_chart(fig4, use_container_width=True)

    st.markdown("---")
    insight(f"Winning the toss translates to winning the match **{toss_win_rate:.1f}%** of the time — barely an advantage!")
    insight("Teams that opt to **field first** after winning the toss seem more common in modern IPL.")


# ─────────────────────────────────────────────────
#  PAGE 5 — SEASON TRENDS
# ─────────────────────────────────────────────────
elif page == "📅 Season Trends":
    st.markdown('<h2 style="color:#ffd200;">📅 Season-Wise Trends</h2>', unsafe_allow_html=True)

    section("📆 Matches per Season")
    season_matches = df.groupby("season").size().reset_index(name="Matches")
    fig = px.line(season_matches, x="season", y="Matches",
                  markers=True, template=TEMPLATE,
                  color_discrete_sequence=[GOLD])
    fig.update_traces(line_width=3, marker_size=8)
    fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig, use_container_width=True)

    section("🏆 Season Champions")
    # Last match of each season = final
    finals = df.sort_values("date").groupby("season").last().reset_index()[["season", "winner"]]
    finals.columns = ["Season", "Champion"]
    st.dataframe(finals, use_container_width=True)

    # Champion bar
    champ_count = finals["Champion"].value_counts().reset_index()
    champ_count.columns = ["Team", "Titles"]
    fig2 = px.bar(champ_count, x="Team", y="Titles",
                  color="Titles", color_continuous_scale=["#302b63", GOLD],
                  template=TEMPLATE, text="Titles")
    fig2.update_traces(textposition="outside")
    fig2.update_layout(xaxis_tickangle=-25, paper_bgcolor="rgba(0,0,0,0)",
                       plot_bgcolor="rgba(0,0,0,0)", coloraxis_showscale=False,
                       title="IPL Title Count per Team")
    st.plotly_chart(fig2, use_container_width=True)

    section("📊 Win Margin Trends Over Seasons")
    run_wins = df[df["win_by_runs"] > 0].groupby("season")["win_by_runs"].mean().reset_index()
    wkt_wins = df[df["win_by_wickets"] > 0].groupby("season")["win_by_wickets"].mean().reset_index()

    fig3 = make_subplots(rows=1, cols=2,
                         subplot_titles=["Avg Win by Runs", "Avg Win by Wickets"])
    fig3.add_trace(
        go.Scatter(x=run_wins["season"], y=run_wins["win_by_runs"],
                   mode="lines+markers", line=dict(color=GOLD, width=3),
                   name="Runs"), row=1, col=1)
    fig3.add_trace(
        go.Scatter(x=wkt_wins["season"], y=wkt_wins["win_by_wickets"],
                   mode="lines+markers", line=dict(color=ORANGE, width=3),
                   name="Wickets"), row=1, col=2)
    fig3.update_layout(template=TEMPLATE, showlegend=False,
                       paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig3, use_container_width=True)

    section("🌆 Cities Hosting Matches per Season")
    cities_per_season = df.groupby("season")["city"].nunique().reset_index()
    cities_per_season.columns = ["Season", "Cities"]
    fig4 = px.area(cities_per_season, x="Season", y="Cities",
                   template=TEMPLATE, color_discrete_sequence=[GOLD])
    fig4.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig4, use_container_width=True)

    top_champ = champ_count.iloc[0]
    insight(f"**{top_champ['Team']}** has won the most IPL titles — **{top_champ['Titles']}** championships.")
    insight("Season 2011 & 2013 had different champions, showing high competition across eras.")


# ─────────────────────────────────────────────────
#  PAGE 6 — PLAYERS & VENUES
# ─────────────────────────────────────────────────
elif page == "⭐ Players & Venues":
    st.markdown('<h2 style="color:#ffd200;">⭐ Players & Venues</h2>', unsafe_allow_html=True)

    section("🏅 Top 15 Player of the Match Winners")
    top_pom = df["player_of_match"].value_counts().head(15).reset_index()
    top_pom.columns = ["Player", "Awards"]
    fig = px.bar(
        top_pom, x="Awards", y="Player", orientation="h",
        color="Awards", color_continuous_scale=["#302b63", GOLD],
        template=TEMPLATE, text="Awards",
    )
    fig.update_traces(textposition="outside")
    fig.update_layout(yaxis=dict(autorange="reversed"),
                      paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                      coloraxis_showscale=False)
    st.plotly_chart(fig, use_container_width=True)

    section("🏟️ Top 10 Busiest Venues")
    top_venues = df["venue"].value_counts().head(10).reset_index()
    top_venues.columns = ["Venue", "Matches"]
    top_venues["Short"] = top_venues["Venue"].str.split(",").str[0]
    fig2 = px.bar(
        top_venues, x="Matches", y="Short", orientation="h",
        color="Matches", color_continuous_scale=["#302b63", ORANGE],
        template=TEMPLATE, text="Matches",
    )
    fig2.update_traces(textposition="outside")
    fig2.update_layout(yaxis=dict(autorange="reversed"),
                       paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                       coloraxis_showscale=False)
    st.plotly_chart(fig2, use_container_width=True)

    section("🌆 Top 10 Cities by Matches Hosted")
    top_cities = df["city"].value_counts().head(10).reset_index()
    top_cities.columns = ["City", "Matches"]
    fig3 = px.pie(
        top_cities, names="City", values="Matches",
        color_discrete_sequence=PALETTE,
        hole=0.4, template=TEMPLATE,
    )
    fig3.update_layout(paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig3, use_container_width=True)

    section("👨‍⚖️ Top Umpires")
    umpires = pd.concat([df["umpire1"], df["umpire2"]]).value_counts().head(10).reset_index()
    umpires.columns = ["Umpire", "Matches"]
    fig4 = px.bar(umpires, x="Umpire", y="Matches",
                  color="Matches", color_continuous_scale=["#302b63", GOLD],
                  template=TEMPLATE, text="Matches")
    fig4.update_traces(textposition="outside")
    fig4.update_layout(xaxis_tickangle=-30, paper_bgcolor="rgba(0,0,0,0)",
                       plot_bgcolor="rgba(0,0,0,0)", coloraxis_showscale=False)
    st.plotly_chart(fig4, use_container_width=True)

    insight(f"**{top_pom.iloc[0]['Player']}** leads with {top_pom.iloc[0]['Awards']} Player of the Match awards.")
    insight(f"**{top_venues.iloc[0]['Short']}** is the most-used venue with {top_venues.iloc[0]['Matches']} matches.")


# ─────────────────────────────────────────────────
#  PAGE 7 — HEAD TO HEAD
# ─────────────────────────────────────────────────
elif page == "⚔️ Head-to-Head":
    st.markdown('<h2 style="color:#ffd200;">⚔️ Head-to-Head Comparison</h2>', unsafe_allow_html=True)

    all_teams = sorted(pd.concat([df["team1"], df["team2"]]).unique())

    c1, c2 = st.columns(2)
    with c1:
        team_a = st.selectbox("🔵 Select Team A", all_teams, index=0)
    with c2:
        default_b = 1 if len(all_teams) > 1 else 0
        team_b = st.selectbox("🔴 Select Team B", all_teams, index=default_b)

    if team_a == team_b:
        st.warning("Please select two different teams.")
    else:
        h2h = df[
            ((df["team1"] == team_a) & (df["team2"] == team_b)) |
            ((df["team1"] == team_b) & (df["team2"] == team_a))
        ].copy()

        if h2h.empty:
            st.info("These two teams haven't played against each other in this dataset.")
        else:
            wins_a = len(h2h[h2h["winner"] == team_a])
            wins_b = len(h2h[h2h["winner"] == team_b])
            no_result = len(h2h) - wins_a - wins_b

            st.markdown("---")
            c1, c2, c3, c4 = st.columns(4)
            kpi("Total Matches",  len(h2h),   c1)
            kpi(f"{team_a.split()[-1]} Wins", wins_a, c2)
            kpi(f"{team_b.split()[-1]} Wins", wins_b, c3)
            kpi("No Result / Tie", no_result, c4)

            section("🥊 Win Share")
            h2h_pie = pd.DataFrame({
                "Team":  [team_a, team_b, "No Result"],
                "Wins": [wins_a, wins_b, no_result],
            })
            fig = px.pie(h2h_pie[h2h_pie["Wins"] > 0],
                         names="Team", values="Wins",
                         color_discrete_sequence=[GOLD, "#e74c3c", "#888"],
                         hole=0.45, template=TEMPLATE)
            fig.update_layout(paper_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig, use_container_width=True)

            section("📅 Match Results Over Time")
            h2h["Result Label"] = h2h["winner"].apply(
                lambda w: team_a if w == team_a else (team_b if w == team_b else "No Result")
            )
            fig2 = px.scatter(
                h2h, x="date", y="Result Label",
                color="Result Label",
                color_discrete_map={team_a: GOLD, team_b: "#e74c3c", "No Result": "#888"},
                template=TEMPLATE, size_max=14,
                hover_data=["season", "venue", "win_by_runs", "win_by_wickets"],
            )
            fig2.update_traces(marker_size=12)
            fig2.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig2, use_container_width=True)

            section("📋 Match Records")
            st.dataframe(
                h2h[["date", "season", "venue", "toss_winner",
                      "toss_decision", "winner", "win_by_runs", "win_by_wickets",
                      "player_of_match"]].sort_values("date", ascending=False),
                use_container_width=True,
            )


# ─────────────────────────────────────────────────
#  PAGE 8 — CUSTOM FILTER
# ─────────────────────────────────────────────────
elif page == "🔍 Custom Filter":
    st.markdown('<h2 style="color:#ffd200;">🔍 Custom Data Filter & Explore</h2>', unsafe_allow_html=True)

    st.markdown("Use the filters below to slice and explore the dataset interactively.")

    all_teams   = sorted(pd.concat([df["team1"], df["team2"]]).unique())
    all_seasons = sorted(df["season"].unique())
    all_cities  = sorted(df["city"].dropna().unique())

    c1, c2, c3 = st.columns(3)
    with c1:
        sel_teams = st.multiselect("🏏 Team(s)", all_teams, placeholder="All teams")
    with c2:
        sel_seasons = st.multiselect("📅 Season(s)", all_seasons, placeholder="All seasons")
    with c3:
        sel_cities = st.multiselect("🌆 City(ies)", all_cities, placeholder="All cities")

    filtered = df.copy()
    if sel_teams:
        filtered = filtered[(filtered["team1"].isin(sel_teams)) | (filtered["team2"].isin(sel_teams))]
    if sel_seasons:
        filtered = filtered[filtered["season"].isin(sel_seasons)]
    if sel_cities:
        filtered = filtered[filtered["city"].isin(sel_cities)]

    st.markdown(f"**{len(filtered)} matches** match your filters.")
    st.markdown("---")

    if filtered.empty:
        st.warning("No matches found for the selected filters.")
    else:
        section("📋 Filtered Results")
        st.dataframe(filtered.reset_index(drop=True), use_container_width=True)

        section("🏆 Winners in Filtered Data")
        win_filt = filtered["winner"].value_counts().reset_index()
        win_filt.columns = ["Team", "Wins"]
        fig = px.bar(win_filt, x="Team", y="Wins",
                     color="Wins", color_continuous_scale=["#302b63", GOLD],
                     template=TEMPLATE, text="Wins")
        fig.update_traces(textposition="outside")
        fig.update_layout(xaxis_tickangle=-30, paper_bgcolor="rgba(0,0,0,0)",
                          plot_bgcolor="rgba(0,0,0,0)", coloraxis_showscale=False)
        st.plotly_chart(fig, use_container_width=True)

        section("📅 Match Timeline")
        timeline = filtered.groupby(filtered["date"].dt.to_period("M")).size().reset_index(name="count")
        timeline["date"] = timeline["date"].astype(str)
        fig2 = px.area(timeline, x="date", y="count", template=TEMPLATE,
                       color_discrete_sequence=[GOLD])
        fig2.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig2, use_container_width=True)

        section("⬇️ Download Filtered Data")
        csv = filtered.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="📥 Download as CSV",
            data=csv,
            file_name="ipl_filtered.csv",
            mime="text/csv",
            use_container_width=True,
        )

# ─────────────────────────────────────────────────
#  FOOTER
# ─────────────────────────────────────────────────
st.markdown("---")
st.markdown(
    """
    <p style='text-align:center; color:#666; font-size:0.82rem;'>
        🏏 IPL Data Analysis Dashboard &nbsp;|&nbsp;
        Dataset: IPL 2008–2019
    </p>
    """,
    unsafe_allow_html=True,
)
