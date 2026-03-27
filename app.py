import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import warnings
warnings.filterwarnings("ignore")

# ─────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Lulu UAE Retail Analytics",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─────────────────────────────────────────────
# THEME & CUSTOM CSS  (Professional Green & Teal)
# ─────────────────────────────────────────────
st.markdown("""
<style>
  /* ── Global ── */
  html, body, [class*="css"] { font-family: 'Segoe UI', sans-serif; }
  .main { background-color: #f0f7f4; }

  /* ── Sidebar ── */
  [data-theme="dark"] section[data-testid="stSidebar"] {
      background: linear-gradient(180deg, #004d40 0%, #00796b 60%, #009688 100%);
      color: white;
  }
  [data-theme="dark"] section[data-testid="stSidebar"] * { color: white !important; }
  [data-theme="dark"] section[data-testid="stSidebar"] .stSelectbox label,
  [data-theme="dark"] section[data-testid="stSidebar"] .stMultiselect label { color: #b2dfdb !important; font-weight:600; }

  [data-theme="light"] section[data-testid="stSidebar"] {
      background: linear-gradient(180deg, #004d40 0%, #00796b 60%, #009688 100%);
      color: #004d40;
  }
  [data-theme="light"] section[data-testid="stSidebar"] * { color: #004d40 !important; }
  [data-theme="light"] section[data-testid="stSidebar"] .stSelectbox label,
  [data-theme="light"] section[data-testid="stSidebar"] .stMultiselect label { color: #00796b !important; font-weight:600; }

  /* ── KPI Cards ── */
  .kpi-card {
      background: white;
      border-left: 5px solid #00796b;
      border-radius: 12px;
      padding: 18px 22px;
      box-shadow: 0 4px 15px rgba(0,121,107,0.12);
      transition: transform 0.2s;
  }
  .kpi-card:hover { transform: translateY(-3px); }
  .kpi-title { font-size: 13px; color: #607d8b; font-weight: 600; text-transform: uppercase; letter-spacing: 0.5px; }
  .kpi-value { font-size: 28px; font-weight: 700; color: #004d40; margin: 4px 0; }
  .kpi-delta { font-size: 13px; color: #00897b; font-weight: 500; }

  /* ── Section Headers ── */
  .section-header {
      background: linear-gradient(90deg, #00796b, #26a69a);
      color: white;
      padding: 10px 20px;
      border-radius: 8px;
      font-size: 16px;
      font-weight: 700;
      margin: 18px 0 12px 0;
      letter-spacing: 0.3px;
  }

  /* ── Tab Styling ── */
  button[data-baseweb="tab"] {
      font-size: 14px !important;
      font-weight: 600 !important;
      color: #007004 !important;
  }
  button[data-baseweb="tab"][aria-selected="true"] {
      color: #007004 !important;
      border-bottom: 3px solid #00796b !important;
  }

  /* ── GitHub Fork Banner ── */
  .fork-banner {
      background: linear-gradient(135deg, #004d40, #00796b);
      color: white;
      padding: 14px 22px;
      border-radius: 12px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 8px;
      box-shadow: 0 4px 14px rgba(0,77,64,0.25);
  }
  .fork-btn {
      background: white;
      color: #004d40;
      padding: 8px 18px;
      border-radius: 8px;
      font-weight: 700;
      text-decoration: none;
      font-size: 14px;
      border: none;
  }

  /* ── Dataframe ── */
  .stDataFrame { border-radius: 10px; overflow: hidden; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# PLOTLY THEME
# ─────────────────────────────────────────────
TEAL_PALETTE = [
    "#004d40","#00695c","#00796b","#00897b",
    "#009688","#26a69a","#4db6ac","#80cbc4",
    "#b2dfdb","#e0f2e1"
]

def get_theme_colors():
    """Detect Streamlit theme and return appropriate colors"""
    try:
        # Try to detect dark mode from config or session state
        if hasattr(st, 'config') and st.config.theme.base == "dark":
            return {
                'text': '#e0e0e0',
                'title': '#80cbc4',
                'bg': 'rgba(20,20,20,0)',
                'plot_bg': 'rgba(40,40,40,0.3)',
                'grid': 'rgba(100,100,100,0.2)',
                'line': 'rgba(100,100,100,0.3)',
                'legend_bg': 'rgba(30,30,30,0.9)',
                'legend_border': '#00796b',
            }
    except:
        pass
    
    # Default light mode
    return {
        'text': '#37474f',
        'title': '#004d40',
        'bg': 'white',
        'plot_bg': '#f0f7f4',
        'grid': '#e0f2f1',
        'line': '#b2dfdb',
        'legend_bg': 'white',
        'legend_border': '#b2dfdb',
    }

def teal_fig(fig):
    """
    Apply theme-aware teal styling to Plotly figures with optimal text colors.
    
    Handles:
    - Dark mode detection
    - All text elements (titles, axes, legends, labels, annotations)
    - Data label visibility
    - Hover text contrast
    """
    colors = get_theme_colors()
    
    fig.update_layout(
        paper_bgcolor=colors['bg'],
        plot_bgcolor=colors['plot_bg'],
        
        font=dict(
            family="Segoe UI",
            color=colors['text'],
            size=12
        ),
        
        title_font=dict(
            size=15,
            color=colors['title'],
            family="Segoe UI"
        ),
        
        legend=dict(
            bgcolor=colors['legend_bg'],
            bordercolor=colors['legend_border'],
            borderwidth=1,
            font=dict(color=colors['text'], size=11)
        ),
        
        margin=dict(t=50, l=10, r=10, b=10),
        hovermode='closest',
    )
    
    fig.update_xaxes(
        gridcolor=colors['grid'],
        linecolor=colors['line'],
        tickfont=dict(color=colors['text'], size=11),
        title_font=dict(color=colors['text'], size=12)
    )
    
    fig.update_yaxes(
        gridcolor=colors['grid'],
        linecolor=colors['line'],
        tickfont=dict(color=colors['text'], size=11),
        title_font=dict(color=colors['text'], size=12)
    )
    
    # Update all text labels and annotations for visibility
    if fig.data:
        fig.update_traces(
            textfont=dict(color=colors['text'], size=11),
            selector=dict(type=['bar', 'scatter', 'scatter3d', 'scattergl'])
        )
        
        # For pie/donut charts - ensure label text is visible
        fig.update_traces(
            textfont=dict(color=colors['text'], size=11),
            selector=dict(type=['pie', 'sunburst', 'treemap'])
        )
    
    return fig

# ─────────────────────────────────────────────
# GITHUB REPO CONFIG
# ─────────────────────────────────────────────
GITHUB_REPO_URL   = "https://github.com/Guru811/Lulu_Streamlit_Dashboard"
GITHUB_FORK_URL   = f"{GITHUB_REPO_URL}/fork"
GITHUB_PROFILE_URL = "https://github.com/Guru811"

# ─────────────────────────────────────────────
# DATA LOADER
# ─────────────────────────────────────────────
@st.cache_data
def load_data(path):
    df = pd.read_csv(path)
    df["order_datetime"] = pd.to_datetime(df["order_datetime"], dayfirst=False, errors="coerce")
    df["order_month"] = df["order_month"].astype(str)
    df["discount_pct"] = (df["discount_aed"] / df["base_unit_price_aed"].replace(0, np.nan) * 100).round(2)
    df["net_revenue"] = df["line_value_aed"] - df["return_value_aed"]
    return df

df_raw = load_data("lulu_uae_master_2000.csv")

# ─────────────────────────────────────────────
# DATA LOADER
# ─────────────────────────────────────────────
@st.cache_data
def load_data(path):
    df = pd.read_csv(path)
    df["order_datetime"] = pd.to_datetime(df["order_datetime"], dayfirst=False, errors="coerce")
    df["order_month"]    = df["order_month"].astype(str)
    df["order_date"]     = df["order_datetime"].dt.date
    df["discount_pct"]   = (df["discount_aed"] / df["base_unit_price_aed"].replace(0, np.nan) * 100).round(2)
    df["net_revenue"]    = df["line_value_aed"] - df["return_value_aed"]
    return df

df_raw = load_data("lulu_uae_master_2000.csv")


# ─────────────────────────────────────────────
# SIDEBAR — FILTERS ONLY (no GitHub links)
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="font-family:'Syne',sans-serif;font-size:16px;font-weight:700;
      color:#f0faf7;padding-bottom:14px;border-bottom:1px solid rgba(255,255,255,0.06);
      margin-bottom:16px;">
      🎛️ &nbsp;Filters
    </div>
    """, unsafe_allow_html=True)

    # DATE RANGE
    st.markdown("**📅 Date Range**")
    min_date = df_raw["order_datetime"].min().date()
    max_date = df_raw["order_datetime"].max().date()
    date_from = st.date_input("From", value=min_date, min_value=min_date, max_value=max_date)
    date_to   = st.date_input("To",   value=max_date, min_value=min_date, max_value=max_date)

    months = st.multiselect(
        "📆 Month",
        sorted(df_raw["order_month"].dropna().unique().tolist()),
        default=[]
    )

    st.markdown("---")

    channels = st.multiselect("📡 Channel", df_raw["channel"].unique().tolist(), default=[])
    cities   = st.multiselect("🏙️ City",    df_raw["city"].dropna().unique().tolist(), default=[])

    st.markdown("---")

    departments = st.multiselect("🏬 Department", df_raw["department"].dropna().unique().tolist(), default=[])
    if "category" in df_raw.columns:
        all_cats   = df_raw["category"].dropna().unique().tolist()
        categories = st.multiselect("📂 Category", all_cats, default=[])
    else:
        categories = []

    st.markdown("---")

    # PRICE SLIDER
    st.markdown("**💰 Unit Price (AED)**")
    p_min = float(df_raw["base_unit_price_aed"].min())
    p_max = float(df_raw["base_unit_price_aed"].max())
    price_range = st.slider("Price range", p_min, p_max, (p_min, p_max), step=1.0)

    st.markdown("**🧾 Order Value (AED)**")
    ov_min = float(df_raw["line_value_aed"].min())
    ov_max = float(df_raw["line_value_aed"].max())
    ov_range = st.slider("Order value", ov_min, ov_max, (ov_min, ov_max), step=1.0)
    a_min    = int(df_raw["age"].min()); a_max = int(df_raw["age"].max())
    age_range = st.slider("🎂 Age Range", a_min, a_max, (a_min, a_max))

    st.markdown("---")

    genders  = st.multiselect("👤 Gender", df_raw["gender"].dropna().unique().tolist(), default=[])
    
    st.markdown("---")

    if "store_format" in df_raw.columns:
        store_formats = st.multiselect("🏪 Store Format", df_raw["store_format"].dropna().unique().tolist(), default=[])
    else:
        store_formats = []
    if "payment_method" in df_raw.columns:
        payments = st.multiselect("💳 Payment", df_raw["payment_method"].dropna().unique().tolist(), default=[])
    else:
        payments = []
    loyalty_filter = st.selectbox("💎 Loyalty Member", ["All", "Yes", "No"])

    st.markdown("---")
    st.markdown(f"""<div style="text-align:center;font-size:10px;color:#2d4a3e;padding:4px 0;">
      Lulu UAE Retail Analytics · 2025
    </div>""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# APPLY FILTERS
# ─────────────────────────────────────────────
df = df_raw.copy()
df = df[(df["order_datetime"].dt.date >= date_from) & (df["order_datetime"].dt.date <= date_to)]
if months:       df = df[df["order_month"].isin(months)]
if channels:     df = df[df["channel"].isin(channels)]
if cities:       df = df[df["city"].isin(cities)]
if departments:  df = df[df["department"].isin(departments)]
if categories and "category" in df.columns:
    df = df[df["category"].isin(categories)]
if store_formats and "store_format" in df.columns:
    df = df[df["store_format"].isin(store_formats)]
if payments and "payment_method" in df.columns:
    df = df[df["payment_method"].isin(payments)]
if genders:      df = df[df["gender"].isin(genders)]
df = df[(df["base_unit_price_aed"] >= price_range[0]) & (df["base_unit_price_aed"] <= price_range[1])]
df = df[(df["line_value_aed"] >= ov_range[0]) & (df["line_value_aed"] <= ov_range[1])]
df = df[(df["age"] >= age_range[0]) & (df["age"] <= age_range[1])]
if loyalty_filter == "Yes":  df = df[df["loyalty_member"] == 1]
elif loyalty_filter == "No": df = df[df["loyalty_member"] == 0]


# ─────────────────────────────────────────────
# HEADER
# ─────────────────────────────────────────────
col_title, col_fork = st.columns([3, 1])
with col_title:
    st.markdown("# 🛒 Lulu UAE Retail — Analytics Dashboard")
    st.caption(f"Showing **{len(df):,}** of {len(df_raw):,} records after filters")

# ─────────────────────────────────────────────
# TABS
# ─────────────────────────────────────────────
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "📊 KPIs & Overview",
    "💰 Revenue & Sales",
    "👥 Customer Insights",
    "📦 Products & Categories",
    "🔁 Returns & Promos",
    "🔥 Correlations & Heatmaps"
])

# ══════════════════════════════════════════════
# TAB 1 — KPIs & OVERVIEW
# ══════════════════════════════════════════════
with tab1:
    st.markdown('<div class="section-header">📌 Key Performance Indicators</div>', unsafe_allow_html=True)

    total_revenue    = df["line_value_aed"].sum()
    net_rev          = df["net_revenue"].sum()
    total_orders     = df["order_id"].nunique()
    avg_order_value  = df.groupby("order_id")["line_value_aed"].sum().mean()
    total_returns    = df["returned"].sum()
    return_rate      = total_returns / len(df) * 100
    loyalty_rate     = df["loyalty_member"].mean() * 100
    avg_discount     = df["discount_pct"].mean()
    total_customers  = df["user_id"].nunique()
    avg_basket       = df["basket_size_items"].mean()
    total_qty        = df["quantity"].sum()
    promo_rate       = df["promo_used"].mean() * 100

    def kpi(title, value, delta=""):
        return f"""<div class="kpi-card">
          <div class="kpi-title">{title}</div>
          <div class="kpi-value">{value}</div>
          <div class="kpi-delta">{delta}</div>
        </div>"""

    c1,c2,c3,c4 = st.columns(4)
    c1.markdown(kpi("💵 Total Revenue", f"AED {total_revenue:,.0f}", "Gross line value"), unsafe_allow_html=True)
    c2.markdown(kpi("📦 Total Orders", f"{total_orders:,}", "Unique order IDs"), unsafe_allow_html=True)
    c3.markdown(kpi("🧾 Avg Order Value", f"AED {avg_order_value:,.1f}", "Per order"), unsafe_allow_html=True)
    c4.markdown(kpi("👥 Unique Customers", f"{total_customers:,}", "Distinct user IDs"), unsafe_allow_html=True)

    st.markdown("")
    c5,c6,c7,c8 = st.columns(4)
    c5.markdown(kpi("🔁 Return Rate", f"{return_rate:.1f}%", f"{total_returns} returns"), unsafe_allow_html=True)
    c6.markdown(kpi("💎 Loyalty Rate", f"{loyalty_rate:.1f}%", "Members in dataset"), unsafe_allow_html=True)
    c7.markdown(kpi("🏷️ Avg Discount %", f"{avg_discount:.1f}%", "Across all items"), unsafe_allow_html=True)
    c8.markdown(kpi("🛍️ Avg Basket Size", f"{avg_basket:.1f} items", f"{total_qty:,} total qty"), unsafe_allow_html=True)

    st.markdown("")
    c9,c10,c11,c12 = st.columns(4)
    c9.markdown(kpi("💹 Net Revenue", f"AED {net_rev:,.0f}", "After returns"), unsafe_allow_html=True)
    c10.markdown(kpi("📣 Promo Usage Rate", f"{promo_rate:.1f}%", "Orders with promo"), unsafe_allow_html=True)
    top_city = df.groupby("city")["line_value_aed"].sum().idxmax()
    c11.markdown(kpi("🏙️ Top City", top_city, "By revenue"), unsafe_allow_html=True)
    top_dept = df.groupby("department")["line_value_aed"].sum().idxmax()
    c12.markdown(kpi("🏬 Top Department", top_dept, "By revenue"), unsafe_allow_html=True)

    st.markdown('<div class="section-header">📅 Revenue by Month</div>', unsafe_allow_html=True)
    monthly = df.groupby("order_month")["line_value_aed"].sum().reset_index().sort_values("order_month")
    fig_m = px.area(monthly, x="order_month", y="line_value_aed",
                    color_discrete_sequence=["#00796b"],
                    labels={"order_month":"Month","line_value_aed":"Revenue (AED)"},
                    title="Monthly Revenue Trend")
    fig_m.update_traces(fill="tozeroy", fillcolor="rgba(0,121,107,0.15)")
    st.plotly_chart(teal_fig(fig_m), use_container_width=True)

    st.markdown('<div class="section-header">📡 Channel & Store Format Split</div>', unsafe_allow_html=True)
    cc1, cc2 = st.columns(2)
    with cc1:
        ch = df.groupby("channel")["line_value_aed"].sum().reset_index()
        fig_ch = px.pie(ch, names="channel", values="line_value_aed",
                        title="Revenue by Channel",
                        color_discrete_sequence=TEAL_PALETTE,
                        hole=0.45)
        st.plotly_chart(teal_fig(fig_ch), use_container_width=True)
    with cc2:
        sf = df.groupby("store_format")["line_value_aed"].sum().reset_index()
        fig_sf = px.bar(sf, x="store_format", y="line_value_aed",
                        title="Revenue by Store Format",
                        color="store_format",
                        color_discrete_sequence=TEAL_PALETTE,
                        labels={"line_value_aed":"Revenue (AED)","store_format":"Format"})
        st.plotly_chart(teal_fig(fig_sf), use_container_width=True)

# ══════════════════════════════════════════════
# TAB 2 — REVENUE & SALES
# ══════════════════════════════════════════════
with tab2:
    st.markdown('<div class="section-header">🏙️ Revenue by City</div>', unsafe_allow_html=True)
    city_rev = df.groupby("city").agg(Revenue=("line_value_aed","sum"), Orders=("order_id","nunique")).reset_index().sort_values("Revenue", ascending=False)
    fig_city = px.bar(city_rev, x="city", y="Revenue", text_auto=".2s",
                      color="Revenue", color_continuous_scale=["#b2dfdb","#00796b","#004d40"],
                      title="Total Revenue by City")
    st.plotly_chart(teal_fig(fig_city), use_container_width=True)

    st.markdown('<div class="section-header">📅 Sales Heatmap — Day × Hour</div>', unsafe_allow_html=True)
    pivot = df.pivot_table(index="day_of_week", columns="hour_of_day", values="line_value_aed", aggfunc="sum")
    day_order = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
    pivot = pivot.reindex([d for d in day_order if d in pivot.index])
    fig_heat = go.Figure(go.Heatmap(
        z=pivot.values, x=pivot.columns.tolist(), y=pivot.index.tolist(),
        colorscale=[[0,"#e0f2f1"],[0.5,"#00897b"],[1,"#004d40"]],
        hoverongaps=False
    ))
    fig_heat.update_layout(title="Revenue Heatmap: Day of Week × Hour of Day",
                           xaxis_title="Hour of Day", yaxis_title="Day of Week")
    st.plotly_chart(teal_fig(fig_heat), use_container_width=True)

    rr1, rr2 = st.columns(2)
    with rr1:
        st.markdown('<div class="section-header">💳 Payment Method</div>', unsafe_allow_html=True)
        pm = df.groupby("payment_method")["line_value_aed"].sum().reset_index().sort_values("line_value_aed", ascending=True)
        fig_pm = px.bar(pm, x="line_value_aed", y="payment_method", orientation="h",
                        color="line_value_aed", color_continuous_scale=["#b2dfdb","#004d40"],
                        labels={"line_value_aed":"Revenue","payment_method":""},
                        title="Revenue by Payment Method")
        st.plotly_chart(teal_fig(fig_pm), use_container_width=True)

    with rr2:
        st.markdown('<div class="section-header">🚚 Delivery Type</div>', unsafe_allow_html=True)
        dt = df.groupby("delivery_type")["line_value_aed"].sum().reset_index()
        fig_dt = px.pie(dt, names="delivery_type", values="line_value_aed",
                        hole=0.4, title="Revenue by Delivery Type",
                        color_discrete_sequence=TEAL_PALETTE)
        st.plotly_chart(teal_fig(fig_dt), use_container_width=True)

    st.markdown('<div class="section-header">📣 Ad Channel Performance</div>', unsafe_allow_html=True)
    ad = df.groupby("ad_channel").agg(Revenue=("line_value_aed","sum"), Orders=("order_id","count")).reset_index().sort_values("Revenue", ascending=False)
    fig_ad = px.scatter(ad, x="Orders", y="Revenue", text="ad_channel",
                        size="Revenue", color="Revenue", color_continuous_scale=["#80cbc4","#004d40"],
                        title="Ad Channel: Orders vs Revenue (bubble = revenue)")
    fig_ad.update_traces(textposition="top center")
    st.plotly_chart(teal_fig(fig_ad), use_container_width=True)

# ══════════════════════════════════════════════
# TAB 3 — CUSTOMER INSIGHTS
# ══════════════════════════════════════════════
with tab3:
    st.markdown('<div class="section-header">👤 Demographics</div>', unsafe_allow_html=True)
    d1, d2, d3 = st.columns(3)

    with d1:
        g = df.groupby("gender")["line_value_aed"].sum().reset_index()
        fig_g = px.pie(g, names="gender", values="line_value_aed",
                       hole=0.4, title="Revenue by Gender",
                       color_discrete_sequence=TEAL_PALETTE)
        st.plotly_chart(teal_fig(fig_g), use_container_width=True)

    with d2:
        nat = df.groupby("nationality_group")["line_value_aed"].sum().reset_index().sort_values("line_value_aed", ascending=False)
        fig_nat = px.bar(nat, x="nationality_group", y="line_value_aed", text_auto=".2s",
                         color="line_value_aed", color_continuous_scale=["#b2dfdb","#004d40"],
                         title="Revenue by Nationality",
                         labels={"nationality_group":"","line_value_aed":"Revenue"})
        fig_nat.update_xaxes(tickangle=30)
        st.plotly_chart(teal_fig(fig_nat), use_container_width=True)

    with d3:
        fig_age = px.histogram(df, x="age", nbins=20, title="Age Distribution",
                               color_discrete_sequence=["#00897b"])
        st.plotly_chart(teal_fig(fig_age), use_container_width=True)

    st.markdown('<div class="section-header">💎 Loyalty vs Non-Loyalty</div>', unsafe_allow_html=True)
    l1, l2 = st.columns(2)
    loy = df.groupby("loyalty_member").agg(
        Revenue=("line_value_aed","sum"),
        Orders=("order_id","nunique"),
        AvgBasket=("basket_size_items","mean"),
        ReturnRate=("returned","mean")
    ).reset_index()
    loy["loyalty_member"] = loy["loyalty_member"].map({1:"Loyalty Member", 0:"Non-Member"})
    with l1:
        fig_loy = px.bar(loy, x="loyalty_member", y="Revenue", color="loyalty_member",
                         color_discrete_sequence=["#004d40","#4db6ac"],
                         title="Revenue: Loyalty vs Non-Member", text_auto=".2s")
        st.plotly_chart(teal_fig(fig_loy), use_container_width=True)
    with l2:
        fig_loy2 = px.bar(loy, x="loyalty_member", y=["AvgBasket","ReturnRate"],
                          barmode="group", title="Avg Basket & Return Rate by Loyalty",
                          color_discrete_sequence=["#00897b","#80cbc4"])
        st.plotly_chart(teal_fig(fig_loy2), use_container_width=True)

    st.markdown('<div class="section-header">📱 Device & Channel Behaviour</div>', unsafe_allow_html=True)
    dev = df.groupby(["device_type","channel"])["line_value_aed"].sum().reset_index()
    fig_dev = px.sunburst(dev, path=["channel","device_type"], values="line_value_aed",
                          color="line_value_aed", color_continuous_scale=["#e0f2f1","#004d40"],
                          title="Channel → Device Sunburst")
    st.plotly_chart(teal_fig(fig_dev), use_container_width=True)

# ══════════════════════════════════════════════
# TAB 4 — PRODUCTS & CATEGORIES
# ══════════════════════════════════════════════
with tab4:
    st.markdown('<div class="section-header">🏬 Department Performance</div>', unsafe_allow_html=True)
    dept = df.groupby("department").agg(
        Revenue=("line_value_aed","sum"),
        Qty=("quantity","sum"),
        AvgPrice=("unit_price_after_discount_aed","mean"),
        AvgDiscount=("discount_pct","mean"),
    ).reset_index().sort_values("Revenue", ascending=False)
    fig_dept = px.bar(dept, x="department", y="Revenue", text_auto=".2s",
                      color="Revenue", color_continuous_scale=["#b2dfdb","#004d40"],
                      title="Revenue by Department")
    st.plotly_chart(teal_fig(fig_dept), use_container_width=True)

    st.markdown('<div class="section-header">📂 Top 15 Categories</div>', unsafe_allow_html=True)
    cat = df.groupby("category")["line_value_aed"].sum().reset_index().sort_values("line_value_aed", ascending=False).head(15)
    fig_cat = px.bar(cat, x="line_value_aed", y="category", orientation="h",
                     color="line_value_aed", color_continuous_scale=["#b2dfdb","#004d40"],
                     text_auto=".2s", title="Top 15 Categories by Revenue",
                     labels={"line_value_aed":"Revenue","category":""})
    st.plotly_chart(teal_fig(fig_cat), use_container_width=True)

    b1, b2 = st.columns(2)
    with b1:
        st.markdown('<div class="section-header">🏷️ Top 10 Brands</div>', unsafe_allow_html=True)
        brand = df.groupby("brand")["line_value_aed"].sum().reset_index().sort_values("line_value_aed", ascending=False).head(10)
        fig_br = px.pie(brand, names="brand", values="line_value_aed",
                        hole=0.35, title="Top 10 Brands by Revenue",
                        color_discrete_sequence=TEAL_PALETTE)
        st.plotly_chart(teal_fig(fig_br), use_container_width=True)

    with b2:
        st.markdown('<div class="section-header">📦 Dept × City Revenue</div>', unsafe_allow_html=True)
        dc = df.groupby(["department","city"])["line_value_aed"].sum().reset_index()
        fig_dc = px.bar(dc, x="city", y="line_value_aed", color="department",
                        barmode="stack", title="Department Revenue per City",
                        color_discrete_sequence=TEAL_PALETTE,
                        labels={"line_value_aed":"Revenue","city":""})
        st.plotly_chart(teal_fig(fig_dc), use_container_width=True)

    st.markdown('<div class="section-header">⚠️ Stock-Out Analysis</div>', unsafe_allow_html=True)
    so = df.groupby("department")["stock_out_flag"].mean().reset_index()
    so["stock_out_pct"] = (so["stock_out_flag"] * 100).round(1)
    fig_so = px.bar(so, x="department", y="stock_out_pct", text_auto=True,
                    color="stock_out_pct", color_continuous_scale=["#b2dfdb","#004d40"],
                    title="Stock-Out Rate % by Department",
                    labels={"stock_out_pct":"Stock-Out %","department":""})
    st.plotly_chart(teal_fig(fig_so), use_container_width=True)

# ══════════════════════════════════════════════
# TAB 5 — RETURNS & PROMOS
# ══════════════════════════════════════════════
with tab5:
    st.markdown('<div class="section-header">🔁 Returns Overview</div>', unsafe_allow_html=True)
    r1, r2 = st.columns(2)
    with r1:
        rr = df[df["returned"]==1]["return_reason"].value_counts().reset_index()
        rr.columns = ["reason","count"]
        fig_rr = px.pie(rr, names="reason", values="count",
                        hole=0.4, title="Return Reason Breakdown",
                        color_discrete_sequence=TEAL_PALETTE)
        st.plotly_chart(teal_fig(fig_rr), use_container_width=True)
    with r2:
        rd = df.groupby("department").agg(ReturnRate=("returned","mean")).reset_index()
        rd["ReturnRate"] = (rd["ReturnRate"]*100).round(1)
        fig_rd = px.bar(rd, x="department", y="ReturnRate", text_auto=True,
                        color="ReturnRate", color_continuous_scale=["#b2dfdb","#004d40"],
                        title="Return Rate % by Department",
                        labels={"ReturnRate":"Return %","department":""})
        st.plotly_chart(teal_fig(fig_rd), use_container_width=True)

    st.markdown('<div class="section-header">🎟️ Promo Code Analysis</div>', unsafe_allow_html=True)
    p1, p2 = st.columns(2)
    with p1:
        pc = df[df["promo_used"]==1].groupby("promo_code_type")["line_value_aed"].sum().reset_index()
        fig_pc = px.pie(pc, names="promo_code_type", values="line_value_aed",
                        hole=0.4, title="Revenue by Promo Type",
                        color_discrete_sequence=TEAL_PALETTE)
        st.plotly_chart(teal_fig(fig_pc), use_container_width=True)
    with p2:
        camp = df.groupby("campaign").agg(
            Revenue=("line_value_aed","sum"), Orders=("order_id","count")
        ).reset_index().sort_values("Revenue", ascending=False)
        fig_camp = px.bar(camp, x="campaign", y="Revenue", text_auto=".2s",
                          color="Revenue", color_continuous_scale=["#b2dfdb","#004d40"],
                          title="Revenue by Campaign",
                          labels={"campaign":"","Revenue":"Revenue (AED)"})
        fig_camp.update_xaxes(tickangle=30)
        st.plotly_chart(teal_fig(fig_camp), use_container_width=True)

    st.markdown('<div class="section-header">💸 Discount Distribution</div>', unsafe_allow_html=True)
    fig_disc = px.histogram(df, x="discount_pct", nbins=30, color="department",
                            color_discrete_sequence=TEAL_PALETTE,
                            title="Discount % Distribution by Department",
                            labels={"discount_pct":"Discount %"})
    st.plotly_chart(teal_fig(fig_disc), use_container_width=True)

# ══════════════════════════════════════════════
# TAB 6 — CORRELATIONS & HEATMAPS
# ══════════════════════════════════════════════
with tab6:
    import plotly.figure_factory as ff

    st.markdown('<div class="section-header">🔢 Numeric Correlation Matrix</div>', unsafe_allow_html=True)
    num_cols = ["base_unit_price_aed","discount_aed","unit_price_after_discount_aed",
                "quantity","line_value_aed","basket_size_items","return_value_aed",
                "age","hour_of_day","promo_used","returned","loyalty_member","stock_out_flag"]
    corr = df[num_cols].corr().round(2)
    fig_corr = go.Figure(go.Heatmap(
        z=corr.values, x=corr.columns.tolist(), y=corr.index.tolist(),
        colorscale=[[0,"#e0f2f1"],[0.5,"#26a69a"],[1,"#004d40"]],
        text=corr.values, texttemplate="%{text}",
        hoverongaps=False
    ))
    fig_corr.update_layout(title="Correlation Heatmap — All Numeric Features",
                           height=550)
    st.plotly_chart(teal_fig(fig_corr), use_container_width=True)

    st.markdown('<div class="section-header">📊 Scatter Matrix (Key Metrics)</div>', unsafe_allow_html=True)
    scat_cols = ["line_value_aed","discount_aed","quantity","basket_size_items","age"]
    fig_scat = px.scatter_matrix(df.sample(min(500,len(df))), dimensions=scat_cols,
                                 color="department", color_discrete_sequence=TEAL_PALETTE,
                                 title="Scatter Matrix — Key Metrics",
                                 opacity=0.5)
    fig_scat.update_traces(diagonal_visible=False)
    st.plotly_chart(teal_fig(fig_scat), use_container_width=True)

    st.markdown('<div class="section-header">📦 Box Plots — Revenue Distribution</div>', unsafe_allow_html=True)
    box_by = st.selectbox("Group box plots by:", ["department","channel","city","gender","payment_method"])
    fig_box = px.box(df, x=box_by, y="line_value_aed",
                     color=box_by, color_discrete_sequence=TEAL_PALETTE,
                     title=f"Revenue Distribution by {box_by.title()}",
                     labels={"line_value_aed":"Revenue (AED)"})
    st.plotly_chart(teal_fig(fig_box), use_container_width=True)

    st.markdown('<div class="section-header">🏙️ City × Department Revenue Heatmap</div>', unsafe_allow_html=True)
    pivot2 = df.pivot_table(index="department", columns="city", values="line_value_aed", aggfunc="sum").fillna(0)
    fig_p2 = go.Figure(go.Heatmap(
        z=pivot2.values, x=pivot2.columns.tolist(), y=pivot2.index.tolist(),
        colorscale=[[0,"#e0f2f1"],[0.5,"#26a69a"],[1,"#004d40"]],
        text=np.round(pivot2.values/1000,1), texttemplate="%{text}K",
    ))
    fig_p2.update_layout(title="Revenue (AED thousands): Department × City")
    st.plotly_chart(teal_fig(fig_p2), use_container_width=True)

# ─────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────
st.markdown("---")
st.markdown(f"""
<div style="text-align:center;color:#607d8b;font-size:13px;padding:10px 0;">
  Built with ❤️ using Streamlit &nbsp;|&nbsp;
  Lulu UAE Retail Dataset &nbsp;|&nbsp;
  <a href="{GITHUB_REPO_URL}" target="_blank" style="color:#00796b;font-weight:600;">Star on GitHub</a>
  &nbsp;|&nbsp;
  <a href="{GITHUB_FORK_URL}" target="_blank" style="color:#00796b;font-weight:600;">Fork this Dashboard</a>
  &nbsp;|&nbsp;
</div>
""", unsafe_allow_html=True)