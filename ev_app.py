import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# ============================================================
# PAGE CONFIG
# ============================================================
st.set_page_config(
    page_title="VOLTBOARD | EV Intelligence",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ============================================================
# THEME / STYLE  — dark "EV engine bay" aesthetic
# ============================================================
NEON = "#39FF88"
CYAN = "#22D3EE"
BG = "#05070c"
CARD = "rgba(255,255,255,0.035)"

st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@500;700;900&family=Rajdhani:wght@400;500;600;700&display=swap');

html, body, [class*="css"] {{
    font-family: 'Rajdhani', sans-serif;
}}

/* ---- Engine-bay wallpaper: layered circuit + coil glow, self-contained (no external image) ---- */
.stApp {{
    background-color: {BG};
    background-image:
        radial-gradient(circle at 12% 8%, rgba(57,255,136,0.16) 0%, transparent 38%),
        radial-gradient(circle at 88% 15%, rgba(34,211,238,0.14) 0%, transparent 40%),
        radial-gradient(circle at 50% 100%, rgba(57,255,136,0.08) 0%, transparent 55%),
        repeating-linear-gradient(0deg, rgba(57,255,136,0.05) 0px, rgba(57,255,136,0.05) 1px, transparent 1px, transparent 42px),
        repeating-linear-gradient(90deg, rgba(34,211,238,0.05) 0px, rgba(34,211,238,0.05) 1px, transparent 1px, transparent 42px),
        url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><circle cx='150' cy='150' r='90' fill='none' stroke='%2339FF88' stroke-opacity='0.05' stroke-width='2'/><circle cx='150' cy='150' r='55' fill='none' stroke='%2322D3EE' stroke-opacity='0.06' stroke-width='2'/><circle cx='150' cy='150' r='4' fill='%2339FF88' fill-opacity='0.15'/></svg>"),
        linear-gradient(180deg, #05070c 0%, #070b12 60%, #04060a 100%);
    background-attachment: fixed;
    background-size: cover, cover, cover, 42px 42px, 42px 42px, 300px 300px, cover;
}}

/* Hero banner: "engine wallpaper" — coil / motor glow rendered in pure CSS */
.hero {{
    position: relative;
    border-radius: 22px;
    padding: 38px 40px 32px 40px;
    margin-bottom: 22px;
    overflow: hidden;
    border: 1px solid rgba(57,255,136,0.25);
    background:
        radial-gradient(circle at 15% 30%, rgba(57,255,136,0.35) 0%, transparent 45%),
        radial-gradient(circle at 85% 70%, rgba(34,211,238,0.30) 0%, transparent 45%),
        repeating-radial-gradient(circle at 50% 50%, rgba(255,255,255,0.02) 0px, rgba(255,255,255,0.02) 2px, transparent 2px, transparent 14px),
        linear-gradient(120deg, #0a0f16 0%, #060a10 100%);
    box-shadow: 0 0 60px rgba(57,255,136,0.08) inset, 0 8px 40px rgba(0,0,0,0.5);
}}
.hero::before {{
    content:"";
    position:absolute; inset:0;
    background-image: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='400' height='260'><g fill='none' stroke='%2339FF88' stroke-opacity='0.16' stroke-width='2'><circle cx='330' cy='60' r='34'/><circle cx='330' cy='60' r='34' stroke-dasharray='4 8'/><path d='M330 26 v-14 M330 94 v14 M296 60 h-14 M364 60 h14'/><circle cx='60' cy='210' r='26'/><path d='M20 40 h60 v20 h40 v-20 h50 M20 40 v140' stroke-opacity='0.10'/><path d='M150 10 v240' stroke-opacity='0.06'/></g></svg>");
    background-repeat: no-repeat;
    background-position: right -20px top -10px, left bottom;
    opacity: 0.9;
    animation: pulseGlow 5s ease-in-out infinite;
}}
@keyframes pulseGlow {{
    0%, 100% {{ opacity: 0.55; }}
    50% {{ opacity: 1; }}
}}
.hero-title {{
    font-family: 'Orbitron', sans-serif;
    font-weight: 900;
    font-size: 2.5rem;
    letter-spacing: 2px;
    background: linear-gradient(90deg, {NEON}, {CYAN});
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 2px;
    position: relative; z-index: 2;
}}
.hero-sub {{
    color: #9db3ac;
    font-size: 1.02rem;
    letter-spacing: 0.5px;
    position: relative; z-index: 2;
}}

/* Section headers */
.section-title {{
    font-family: 'Orbitron', sans-serif;
    font-size: 1.15rem;
    color: {NEON};
    letter-spacing: 1.5px;
    text-transform: uppercase;
    margin: 6px 0 14px 0;
    padding-left: 10px;
    border-left: 3px solid {NEON};
}}

/* Metric / KPI cards */
.kpi-card {{
    background: {CARD};
    border: 1px solid rgba(57,255,136,0.18);
    border-radius: 16px;
    padding: 16px 14px;
    text-align: center;
    height: 128px;
    display:flex; flex-direction:column; justify-content:center;
    transition: 0.25s;
    backdrop-filter: blur(6px);
}}
.kpi-card:hover {{
    border-color: {NEON};
    box-shadow: 0 0 22px rgba(57,255,136,0.25);
    transform: translateY(-3px);
}}
.kpi-label {{
    color: #8fa39c; font-size: 0.72rem; letter-spacing: 1.5px;
    text-transform: uppercase; margin-bottom: 6px; font-weight:600;
}}
.kpi-value {{
    color: #eafff2; font-family:'Orbitron',sans-serif; font-size: 1.02rem; font-weight:700;
    line-height:1.25;
}}
.kpi-sub {{
    color: {CYAN}; font-size: 0.82rem; margin-top: 4px; font-weight:600;
}}

/* Search result card */
.spec-card {{
    background: {CARD};
    border: 1px solid rgba(34,211,238,0.30);
    border-radius: 18px;
    padding: 22px 26px;
    margin-bottom: 16px;
    backdrop-filter: blur(6px);
}}
.spec-name {{
    font-family:'Orbitron',sans-serif; color:{NEON}; font-size:1.3rem; margin-bottom: 2px;
}}
.spec-tag {{
    display:inline-block; background: rgba(34,211,238,0.12); color:{CYAN};
    border:1px solid rgba(34,211,238,0.35); border-radius:20px; padding: 2px 12px;
    font-size: 0.75rem; margin-right:6px; margin-top:6px; letter-spacing:0.5px;
}}
.spec-grid {{
    display:grid; grid-template-columns: repeat(auto-fit, minmax(140px,1fr));
    gap: 10px 18px; margin-top: 14px;
}}
.spec-item-label {{ color:#8fa39c; font-size:0.72rem; text-transform:uppercase; letter-spacing:1px;}}
.spec-item-value {{ color:#eafff2; font-size:1.05rem; font-weight:700; }}

/* Sidebar */
section[data-testid="stSidebar"] {{
    background: linear-gradient(180deg, #060a10 0%, #04060a 100%);
    border-right: 1px solid rgba(57,255,136,0.12);
}}

/* Inputs */
.stTextInput input {{
    background: rgba(255,255,255,0.04) !important;
    border: 1px solid rgba(57,255,136,0.35) !important;
    color: #eafff2 !important;
    border-radius: 12px !important;
}}
.stTextInput input:focus {{
    border-color: {NEON} !important;
    box-shadow: 0 0 12px rgba(57,255,136,0.35) !important;
}}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {{ gap: 6px; }}
.stTabs [data-baseweb="tab"] {{
    background: rgba(255,255,255,0.03);
    border-radius: 10px 10px 0 0;
    color: #9db3ac;
    font-weight: 600;
    letter-spacing: 0.5px;
}}
.stTabs [aria-selected="true"] {{
    background: rgba(57,255,136,0.10) !important;
    color: {NEON} !important;
    border-bottom: 2px solid {NEON} !important;
}}

hr {{ border-color: rgba(57,255,136,0.15) !important; }}

#MainMenu {{visibility:hidden;}}
footer {{visibility:hidden;}}
</style>
""", unsafe_allow_html=True)

PLOTLY_TEMPLATE = "plotly_dark"
COLOR_SEQ = [NEON, CYAN, "#A78BFA", "#FBBF24", "#F472B6", "#60A5FA", "#34D399", "#F87171"]


def add_trendline(fig, x, y, color=CYAN):
    """Manual OLS trendline via numpy — avoids a hard statsmodels dependency."""
    mask = pd.notna(x) & pd.notna(y)
    x, y = np.asarray(x[mask], dtype=float), np.asarray(y[mask], dtype=float)
    if len(x) < 2:
        return fig
    slope, intercept = np.polyfit(x, y, 1)
    x_line = np.linspace(x.min(), x.max(), 50)
    y_line = slope * x_line + intercept
    fig.add_trace(go.Scatter(
        x=x_line, y=y_line, mode="lines", name="Trend",
        line=dict(color=color, width=3, dash="dash"),
        hoverinfo="skip",
    ))
    return fig


def style_fig(fig, height=430):
    fig.update_layout(
        template=PLOTLY_TEMPLATE,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Rajdhani, sans-serif", color="#d7e6e0", size=13),
        title_font=dict(family="Orbitron, sans-serif", size=15, color="#eafff2"),
        margin=dict(l=10, r=10, t=55, b=10),
        height=height,
        legend=dict(bgcolor="rgba(0,0,0,0)"),
    )
    fig.update_xaxes(gridcolor="rgba(255,255,255,0.06)", zerolinecolor="rgba(255,255,255,0.08)")
    fig.update_yaxes(gridcolor="rgba(255,255,255,0.06)", zerolinecolor="rgba(255,255,255,0.08)")
    return fig


# ============================================================
# DATA LOADING & CLEANING  (mirrors the notebook EDA pipeline)
# ============================================================
@st.cache_data
def load_data(path="ev.csv"):
    df = pd.read_csv(path)
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
    df = df.drop(columns=["url_source"], errors="ignore")

    df = df.dropna(subset=["model"]).copy()

    if "torque_nm" in df:
        df["torque_nm"] = df["torque_nm"].fillna(df["torque_nm"].median())
    if "fast_charging_power_kw_dc" in df:
        df["fast_charging_power_kw_dc"] = df["fast_charging_power_kw_dc"].fillna(
            df["fast_charging_power_kw_dc"].median()
        )
    if "fast_charge_port" in df:
        df["fast_charge_port"] = df["fast_charge_port"].fillna(df["fast_charge_port"].mode()[0])

    # cargo_volume_l has a stray non-numeric entry in the raw source data ("10 Banana Boxes") — coerce
    if "cargo_volume_l" in df:
        df["cargo_volume_l"] = pd.to_numeric(df["cargo_volume_l"], errors="coerce")

    df["display_name"] = df["brand"].astype(str) + " " + df["model"].astype(str)
    return df


df = load_data()

# ============================================================
# HERO + SEARCH BAR
# ============================================================
st.markdown(f"""
<div class="hero">
    <div class="hero-title">⚡ VOLTBOARD</div>
    <div class="hero-sub">Electric Vehicle Intelligence Dashboard &nbsp;•&nbsp; {len(df)} models tracked across {df['brand'].nunique()} brands</div>
</div>
""", unsafe_allow_html=True)

search_col, btn_col = st.columns([6, 1])
with search_col:
    search_query = st.text_input(
        "search",
        placeholder="🔍  Search a model — e.g. Model 3, ID.4, e-tron GT, EX30 ...",
        label_visibility="collapsed",
    )
with btn_col:
    st.markdown("<div style='height:2px'></div>", unsafe_allow_html=True)

if search_query.strip():
    matches = df[
        df["display_name"].str.contains(search_query, case=False, na=False)
        | df["model"].str.contains(search_query, case=False, na=False)
        | df["brand"].str.contains(search_query, case=False, na=False)
    ]
    st.markdown(f"<div class='section-title'>🔎 Search Results ({len(matches)})</div>", unsafe_allow_html=True)
    if matches.empty:
        st.warning("No EV found matching that name. Try a brand or a shorter keyword.")
    else:
        for _, car in matches.head(12).iterrows():
            st.markdown(f"""
            <div class="spec-card">
                <div class="spec-name">{car['brand']} {car['model']}</div>
                <span class="spec-tag">{car.get('car_body_type','—')}</span>
                <span class="spec-tag">{car.get('drivetrain','—')}</span>
                <span class="spec-tag">{car.get('segment','—')}</span>
                <div class="spec-grid">
                    <div><div class="spec-item-label">Range</div><div class="spec-item-value">{car.get('range_km','—')} km</div></div>
                    <div><div class="spec-item-label">Battery</div><div class="spec-item-value">{car.get('battery_capacity_kwh','—')} kWh</div></div>
                    <div><div class="spec-item-label">Top Speed</div><div class="spec-item-value">{car.get('top_speed_kmh','—')} km/h</div></div>
                    <div><div class="spec-item-label">0–100 km/h</div><div class="spec-item-value">{car.get('acceleration_0_100_s','—')} s</div></div>
                    <div><div class="spec-item-label">Torque</div><div class="spec-item-value">{car.get('torque_nm','—')} Nm</div></div>
                    <div><div class="spec-item-label">Efficiency</div><div class="spec-item-value">{car.get('efficiency_wh_per_km','—')} Wh/km</div></div>
                    <div><div class="spec-item-label">Fast Charge</div><div class="spec-item-value">{car.get('fast_charging_power_kw_dc','—')} kW</div></div>
                    <div><div class="spec-item-label">Seats</div><div class="spec-item-value">{car.get('seats','—')}</div></div>
                </div>
            </div>
            """, unsafe_allow_html=True)
    st.markdown("---")

# ============================================================
# SIDEBAR FILTERS  (apply to the analytics tabs below)
# ============================================================
st.sidebar.markdown("### ⚙️ Filters")
brands = st.sidebar.multiselect("Brand", sorted(df["brand"].dropna().unique()))
bodies = st.sidebar.multiselect("Body Type", sorted(df["car_body_type"].dropna().unique()))
drives = st.sidebar.multiselect("Drivetrain", sorted(df["drivetrain"].dropna().unique()))
rng_min, rng_max = int(df["range_km"].min()), int(df["range_km"].max())
rng_sel = st.sidebar.slider("Range (km)", rng_min, rng_max, (rng_min, rng_max))
st.sidebar.markdown("---")
st.sidebar.caption("Filters apply to every chart below. Search results above are always unfiltered.")

fdf = df.copy()
if brands:
    fdf = fdf[fdf["brand"].isin(brands)]
if bodies:
    fdf = fdf[fdf["car_body_type"].isin(bodies)]
if drives:
    fdf = fdf[fdf["drivetrain"].isin(drives)]
fdf = fdf[(fdf["range_km"] >= rng_sel[0]) & (fdf["range_km"] <= rng_sel[1])]

if fdf.empty:
    st.error("No EVs match the current filters. Adjust the sidebar filters.")
    st.stop()

# ============================================================
# KPI ROW
# ============================================================
fastest = fdf.loc[fdf["top_speed_kmh"].idxmax()]
longest_range = fdf.loc[fdf["range_km"].idxmax()]
biggest_battery = fdf.loc[fdf["battery_capacity_kwh"].idxmax()]
highest_torque = fdf.loc[fdf["torque_nm"].idxmax()]
fastest_accel = fdf.loc[fdf["acceleration_0_100_s"].idxmin()]
best_eff = fdf.loc[fdf["efficiency_wh_per_km"].idxmin()]

kpis = [
    ("🏎️ FASTEST", f"{fastest['brand']} {fastest['model']}", f"{fastest['top_speed_kmh']} km/h"),
    ("🔋 LONGEST RANGE", f"{longest_range['brand']} {longest_range['model']}", f"{longest_range['range_km']} km"),
    ("⚡ BIGGEST BATTERY", f"{biggest_battery['brand']} {biggest_battery['model']}", f"{biggest_battery['battery_capacity_kwh']} kWh"),
    ("💪 HIGHEST TORQUE", f"{highest_torque['brand']} {highest_torque['model']}", f"{highest_torque['torque_nm']} Nm"),
    ("🚀 QUICKEST 0–100", f"{fastest_accel['brand']} {fastest_accel['model']}", f"{fastest_accel['acceleration_0_100_s']} s"),
    ("🌱 MOST EFFICIENT", f"{best_eff['brand']} {best_eff['model']}", f"{best_eff['efficiency_wh_per_km']} Wh/km"),
]

st.markdown("<div class='section-title'>Dashboard Highlights</div>", unsafe_allow_html=True)
cols = st.columns(6)
for c, (label, name, val) in zip(cols, kpis):
    c.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">{label}</div>
        <div class="kpi-value">{name}</div>
        <div class="kpi-sub">{val}</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ============================================================
# TABS — mirrors the notebook's analysis sections
# ============================================================
tab_overview, tab_range, tab_perf, tab_brand, tab_eff = st.tabs(
    ["📊 Overview", "🔋 Battery & Range", "🏎️ Performance", "🚗 Brand & Body", "🌱 Efficiency"]
)

# ---------------- OVERVIEW ----------------
with tab_overview:
    st.markdown("<div class='section-title'>Dataset Snapshot</div>", unsafe_allow_html=True)
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Models (filtered)", len(fdf))
    c2.metric("Brands", fdf["brand"].nunique())
    c3.metric("Avg Range", f"{fdf['range_km'].mean():.0f} km")
    c4.metric("Avg Efficiency", f"{fdf['efficiency_wh_per_km'].mean():.0f} Wh/km")

    c1, c2 = st.columns(2)
    with c1:
        fig = px.histogram(fdf, x="range_km", nbins=30, color_discrete_sequence=[NEON],
                            title="Distribution of EV Driving Range")
        fig.update_layout(bargap=0.05)
        st.plotly_chart(style_fig(fig), use_container_width=True)
    with c2:
        fig = px.histogram(fdf, x="torque_nm", nbins=30, color_discrete_sequence=[CYAN],
                            title="Distribution of EV Torque")
        fig.update_layout(bargap=0.05)
        st.plotly_chart(style_fig(fig), use_container_width=True)

    fig = px.scatter(
        fdf, x="battery_capacity_kwh", y="range_km", color="car_body_type",
        hover_data=["brand", "model"],
        color_discrete_sequence=COLOR_SEQ,
        title="Battery Capacity vs Driving Range (with trend)"
    )
    add_trendline(fig, fdf["battery_capacity_kwh"], fdf["range_km"])
    corr = fdf["battery_capacity_kwh"].corr(fdf["range_km"])
    st.plotly_chart(style_fig(fig, height=480), use_container_width=True)
    st.caption(f"Correlation between battery capacity and range: **{corr:.2f}** — bigger batteries generally mean more range, but efficiency and vehicle design matter too.")

# ---------------- BATTERY & RANGE ----------------
with tab_range:
    st.markdown("<div class='section-title'>Top 10 EVs by Driving Range</div>", unsafe_allow_html=True)
    top10 = fdf.nlargest(10, "range_km").sort_values("range_km")
    fig = px.bar(top10, x="range_km", y="display_name", orientation="h",
                 color="range_km", color_continuous_scale=[CYAN, NEON],
                 labels={"range_km": "Range (km)", "display_name": ""})
    st.plotly_chart(style_fig(fig), use_container_width=True)

    st.markdown("<div class='section-title'>Range Distribution</div>", unsafe_allow_html=True)
    fig = px.histogram(fdf, x="range_km", nbins=30, color_discrete_sequence=[NEON])
    fig.update_layout(bargap=0.05)
    st.plotly_chart(style_fig(fig), use_container_width=True)

    st.markdown("<div class='section-title'>Battery Capacity vs Range</div>", unsafe_allow_html=True)
    fig = px.scatter(fdf, x="battery_capacity_kwh", y="range_km", color="segment",
                      hover_data=["brand", "model"], color_discrete_sequence=COLOR_SEQ)
    add_trendline(fig, fdf["battery_capacity_kwh"], fdf["range_km"])
    st.plotly_chart(style_fig(fig, height=480), use_container_width=True)
    corr = fdf["battery_capacity_kwh"].corr(fdf["range_km"])
    st.caption(f"Correlation coefficient: **{corr:.2f}**")

# ---------------- PERFORMANCE ----------------
with tab_perf:
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("<div class='section-title'>Top 10 EVs by Top Speed</div>", unsafe_allow_html=True)
        t10 = fdf.nlargest(10, "top_speed_kmh").sort_values("top_speed_kmh")
        fig = px.bar(t10, x="top_speed_kmh", y="display_name", orientation="h",
                     color="top_speed_kmh", color_continuous_scale=[CYAN, NEON],
                     labels={"top_speed_kmh": "Top Speed (km/h)", "display_name": ""})
        st.plotly_chart(style_fig(fig), use_container_width=True)
    with c2:
        st.markdown("<div class='section-title'>Top Brands by Avg Top Speed</div>", unsafe_allow_html=True)
        bs = fdf.groupby("brand")["top_speed_kmh"].mean().sort_values(ascending=False).head(10)
        fig = px.bar(bs, x=bs.index, y=bs.values, color=bs.values, color_continuous_scale=[CYAN, NEON],
                     labels={"x": "Brand", "y": "Avg Top Speed (km/h)"})
        st.plotly_chart(style_fig(fig), use_container_width=True)

    st.markdown("<div class='section-title'>Top 15 EVs by Torque</div>", unsafe_allow_html=True)
    t15 = fdf.nlargest(15, "torque_nm").sort_values("torque_nm")
    fig = px.bar(t15, x="torque_nm", y="display_name", orientation="h",
                 color="torque_nm", color_continuous_scale=[CYAN, NEON],
                 labels={"torque_nm": "Torque (Nm)", "display_name": ""})
    st.plotly_chart(style_fig(fig, height=520), use_container_width=True)

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("<div class='section-title'>Torque Distribution</div>", unsafe_allow_html=True)
        fig = px.histogram(fdf, x="torque_nm", nbins=30, color_discrete_sequence=[NEON])
        fig.update_layout(bargap=0.05)
        st.plotly_chart(style_fig(fig), use_container_width=True)
    with c2:
        st.markdown("<div class='section-title'>Acceleration (0–100 km/h)</div>", unsafe_allow_html=True)
        fast_acc = fdf.nsmallest(10, "acceleration_0_100_s").sort_values("acceleration_0_100_s", ascending=False)
        fig = px.bar(fast_acc, x="acceleration_0_100_s", y="display_name", orientation="h",
                     color="acceleration_0_100_s", color_continuous_scale=[NEON, CYAN],
                     labels={"acceleration_0_100_s": "0-100 km/h (s)", "display_name": ""})
        st.plotly_chart(style_fig(fig), use_container_width=True)

# ---------------- BRAND & BODY ----------------
with tab_brand:
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("<div class='section-title'>Top 10 Brands by Number of Models</div>", unsafe_allow_html=True)
        bc = fdf["brand"].value_counts().head(10)
        fig = px.bar(bc, x=bc.index, y=bc.values, color=bc.values, color_continuous_scale=[CYAN, NEON],
                     labels={"x": "Brand", "y": "Number of Models"})
        st.plotly_chart(style_fig(fig), use_container_width=True)
    with c2:
        st.markdown("<div class='section-title'>EVs by Body Type</div>", unsafe_allow_html=True)
        body_counts = fdf["car_body_type"].value_counts()
        fig = px.pie(body_counts, values=body_counts.values, names=body_counts.index,
                     color_discrete_sequence=COLOR_SEQ, hole=0.45)
        st.plotly_chart(style_fig(fig), use_container_width=True)

    st.markdown("<div class='section-title'>Average Range by Body Type</div>", unsafe_allow_html=True)
    br = fdf.groupby("car_body_type")["range_km"].mean().sort_values(ascending=False)
    fig = px.bar(br, x=br.index, y=br.values, color=br.values, color_continuous_scale=[CYAN, NEON],
                 labels={"x": "Body Type", "y": "Average Range (km)"})
    st.plotly_chart(style_fig(fig), use_container_width=True)

# ---------------- EFFICIENCY ----------------
with tab_eff:
    st.markdown("<div class='section-title'>Top 10 Most Efficient EVs</div>", unsafe_allow_html=True)
    eff10 = fdf.nsmallest(10, "efficiency_wh_per_km").sort_values("efficiency_wh_per_km", ascending=False)
    fig = px.bar(eff10, x="efficiency_wh_per_km", y="display_name", orientation="h",
                 color="efficiency_wh_per_km", color_continuous_scale=[NEON, CYAN],
                 labels={"efficiency_wh_per_km": "Wh/km", "display_name": ""})
    st.plotly_chart(style_fig(fig), use_container_width=True)

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("<div class='section-title'>Efficiency vs Range</div>", unsafe_allow_html=True)
        fig = px.scatter(fdf, x="efficiency_wh_per_km", y="range_km", color="car_body_type",
                          hover_data=["brand", "model"], color_discrete_sequence=COLOR_SEQ)
        st.plotly_chart(style_fig(fig), use_container_width=True)
    with c2:
        st.markdown("<div class='section-title'>15 Most Efficient Brands</div>", unsafe_allow_html=True)
        be = fdf.groupby("brand")["efficiency_wh_per_km"].mean().sort_values().head(15)
        fig = px.bar(be, x=be.index, y=be.values, color=be.values, color_continuous_scale=[NEON, CYAN],
                     labels={"x": "Brand", "y": "Avg Efficiency (Wh/km)"})
        st.plotly_chart(style_fig(fig), use_container_width=True)

# ============================================================
# FOOTER
# ============================================================
st.markdown("---")
st.markdown(f"""
<div style="text-align:center; color:#5c6f68; font-size:0.85rem; padding: 10px 0 24px 0;">
⚡ VOLTBOARD — Electric Vehicle Intelligence · Data cleaned & explored from ev-database.org listings
</div>
""", unsafe_allow_html=True)
