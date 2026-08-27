"""
Streamlit Web Application — News Intelligence & Big Data Analytics Platform.
Ultra-Premium Dark Neon UI Design System matching Target Architecture.
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

from config.database import check_connection, get_collection
from database.schema import CATEGORIES, PUBLISHERS
from database.seed_data import seed_database
from database.indexes import create_all_indexes, get_index_explanations
from services.search_service import search_articles, get_predefined_queries
from services.analytics_service import (
    get_overview_kpis, get_publisher_analysis, get_category_analysis,
    get_monthly_trend_analysis, get_monthly_publisher_trend,
    get_keyword_trend_analysis, get_recent_articles
)
from services.report_service import generate_pdf_report
from utils.helpers import format_number, format_datetime, apply_plotly_theme, COLOR_PALETTE

# Page Configuration
st.set_page_config(
    page_title="News Intelligence — Big Data Platform",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Target Design System CSS (Matching Image 2 Exactly)
st.markdown("""
<style>
    /* Force Entire App & Sidebar Dark Navy Background (#050816) */
    .stApp, [data-testid="stSidebar"], [data-testid="stSidebarContent"] {
        background-color: #050816 !important;
        color: #F8FAFC !important;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif !important;
    }

    /* Hide Default Streamlit Header Bar Background */
    header[data-testid="stHeader"] {
        background-color: transparent !important;
        height: 0px !important;
    }

    /* Sidebar Border & Background Styling */
    [data-testid="stSidebar"] {
        border-right: 1px solid #1E293B !important;
        background-color: #050816 !important;
    }
    [data-testid="stSidebarNav"], [data-testid="stSidebarUserContent"], div[data-testid="stSidebarHeader"] {
        background-color: #050816 !important;
    }
    
    .block-container {
        padding-top: 1rem !important;
        padding-bottom: 2rem !important;
        max-width: 1350px !important;
    }

    /* Sidebar Brand Section */
    .sidebar-brand-box {
        padding: 8px 0 20px 0;
        border-bottom: 1px solid #1E293B;
        margin-bottom: 16px;
        display: flex;
        align-items: center;
        gap: 12px;
    }
    .brand-icon-box {
        background: linear-gradient(135deg, #00F5FF 0%, #7C3AED 100%);
        width: 36px;
        height: 36px;
        border-radius: 8px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 18px;
    }
    .brand-title-text {
        font-size: 17px;
        font-weight: 900;
        letter-spacing: 1px;
        background: linear-gradient(90deg, #FFFFFF 0%, #00F5FF 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        line-height: 1.1;
    }
    .brand-sub-text {
        font-size: 11px;
        color: #94A3B8;
        font-weight: 500;
    }

    /* Custom Radio Navigation Button Styling */
    div[data-testid="stRadio"] > label {
        display: none !important;
    }
    div[data-testid="stRadio"] > div {
        gap: 6px !important;
    }
    div[data-testid="stRadio"] label[role="radio"] {
        background: transparent !important;
        border: 1px solid transparent !important;
        border-radius: 8px !important;
        padding: 10px 14px !important;
        color: #F8FAFC !important;
        font-size: 14.5px !important;
        font-weight: 600 !important;
        cursor: pointer !important;
        transition: all 0.2s ease !important;
        display: flex !important;
        align-items: center !important;
        margin: 0 !important;
    }
    div[data-testid="stRadio"] label p,
    div[data-testid="stRadio"] label span,
    div[data-testid="stRadio"] div[data-testid="stMarkdownContainer"] p {
        color: #F8FAFC !important;
        font-size: 14.5px !important;
        font-weight: 600 !important;
    }
    div[data-testid="stRadio"] label[role="radio"]:hover {
        background: rgba(0, 245, 255, 0.08) !important;
        color: #00F5FF !important;
    }
    div[data-testid="stRadio"] label[role="radio"]:hover p,
    div[data-testid="stRadio"] label[role="radio"]:hover span,
    div[data-testid="stRadio"] label[role="radio"]:hover div[data-testid="stMarkdownContainer"] p {
        color: #00F5FF !important;
    }
    div[data-testid="stRadio"] label[data-checked="true"] {
        background: linear-gradient(135deg, rgba(37, 99, 235, 0.5) 0%, rgba(124, 58, 237, 0.7) 100%) !important;
        border: 1px solid #7C3AED !important;
        box-shadow: 0 0 15px rgba(124, 58, 237, 0.4) !important;
        color: #FFFFFF !important;
    }
    div[data-testid="stRadio"] label[data-checked="true"] p,
    div[data-testid="stRadio"] label[data-checked="true"] span,
    div[data-testid="stRadio"] label[data-checked="true"] div[data-testid="stMarkdownContainer"] p {
        color: #FFFFFF !important;
        font-weight: 800 !important;
    }
    /* Hide Radio Dot Circle Graphic Completely */
    div[data-testid="stRadio"] label > div:first-child {
        display: none !important;
    }
    div[data-testid="stRadio"] input[type="radio"] {
        display: none !important;
    }

    /* Sidebar Status Card */
    .sidebar-status-card {
        background: #0B1120;
        border: 1px solid #1E293B;
        border-radius: 10px;
        padding: 16px;
        margin-top: 24px;
        position: relative;
        overflow: hidden;
    }
    .sidebar-status-card::after {
        content: '';
        position: absolute;
        right: -10px;
        bottom: -10px;
        width: 70px;
        height: 70px;
        background: radial-gradient(circle, rgba(0, 245, 255, 0.2) 0%, transparent 70%);
        border-radius: 50%;
    }
    .status-card-header {
        font-size: 10px;
        font-weight: 700;
        color: #64748B;
        letter-spacing: 1px;
        text-transform: uppercase;
        margin-bottom: 8px;
    }
    .status-card-dot {
        color: #00F5FF;
        font-size: 12px;
        font-weight: 700;
    }
    .status-card-num {
        font-size: 24px;
        font-weight: 900;
        color: #F8FAFC;
        margin-top: 8px;
    }

    /* Top Navigation Header Banner */
    .top-nav-banner {
        background: #0B1120;
        border: 1px solid #1E293B;
        border-radius: 10px;
        padding: 14px 22px;
        margin-bottom: 22px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
    }
    .top-banner-title {
        font-size: 20px;
        font-weight: 900;
        background: linear-gradient(90deg, #FFFFFF 0%, #00F5FF 50%, #7C3AED 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        letter-spacing: 0.5px;
    }
    .top-banner-sub {
        font-size: 12px;
        color: #94A3B8;
        margin-top: 1px;
    }
    .top-banner-badges {
        display: flex;
        gap: 8px;
        align-items: center;
    }
    .banner-badge {
        background: #0F172A;
        border: 1px solid #1E293B;
        color: #CBD5E1;
        padding: 5px 12px;
        border-radius: 6px;
        font-size: 11.5px;
        font-weight: 600;
    }
    .banner-badge-active {
        border-color: #00F5FF;
        color: #00F5FF;
    }

    /* Page Header */
    .page-title-text {
        font-size: 26px;
        font-weight: 900;
        letter-spacing: 0.5px;
        background: linear-gradient(90deg, #00F5FF 0%, #7C3AED 50%, #FF4FD8 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 2px;
    }
    .page-subtitle-text {
        font-size: 13px;
        color: #94A3B8;
        margin-bottom: 20px;
    }

    /* KPI Cards Matching Image 2 */
    .kpi-card-target {
        background: #0B1120;
        border: 1px solid #1E293B;
        border-radius: 10px;
        padding: 18px 20px;
        position: relative;
        overflow: hidden;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
    }
    .kpi-card-cyan { border-top: 2px solid #00F5FF; }
    .kpi-card-purple { border-top: 2px solid #7C3AED; }
    .kpi-card-pink { border-top: 2px solid #FF4FD8; }
    .kpi-card-blue { border-top: 2px solid #22D3EE; }

    .kpi-card-top-row {
        display: flex;
        justify-content: space-between;
        align-items: center;
    }
    .kpi-card-label {
        font-size: 11px;
        font-weight: 700;
        color: #94A3B8;
        letter-spacing: 1px;
        text-transform: uppercase;
    }
    .kpi-card-icon {
        width: 32px;
        height: 32px;
        border-radius: 6px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 16px;
    }
    .kpi-icon-cyan { background: rgba(0, 245, 255, 0.1); color: #00F5FF; }
    .kpi-icon-purple { background: rgba(124, 58, 237, 0.15); color: #A78BFA; }
    .kpi-icon-pink { background: rgba(255, 79, 216, 0.15); color: #FF4FD8; }
    .kpi-icon-blue { background: rgba(34, 211, 238, 0.15); color: #22D3EE; }

    .kpi-card-num {
        font-size: 30px;
        font-weight: 900;
        color: #F8FAFC;
        margin-top: 8px;
        letter-spacing: -0.5px;
    }
    .kpi-card-sub {
        font-size: 11.5px;
        color: #64748B;
        margin-top: 4px;
        font-weight: 500;
    }

    /* Chart Container Card (Unified Header + Chart in ONE Container) */
    .unified-chart-card {
        background: #0B1120;
        border: 1px solid #1E293B;
        border-radius: 10px;
        padding: 20px;
        margin-bottom: 20px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.25);
    }
    .unified-card-title {
        font-size: 15px;
        font-weight: 800;
        color: #F8FAFC;
        letter-spacing: 0.5px;
        text-transform: uppercase;
    }
    .unified-card-sub {
        font-size: 12px;
        color: #94A3B8;
        margin-top: 2px;
        margin-bottom: 12px;
    }

    /* Recent Article Item Row */
    .recent-item-row {
        background: #0F172A;
        border: 1px solid #1E293B;
        border-radius: 8px;
        padding: 12px 16px;
        margin-bottom: 8px;
        display: flex;
        justify-content: space-between;
        align-items: center;
    }
    .recent-item-title {
        font-size: 13.5px;
        font-weight: 700;
        color: #F8FAFC;
    }
    .recent-item-meta {
        display: flex;
        gap: 8px;
        align-items: center;
    }

    /* Dynamic Insight Dark Card */
    .insight-card-item {
        background: #0F172A;
        border: 1px solid #1E293B;
        border-radius: 8px;
        padding: 16px;
        margin-bottom: 10px;
        display: flex;
        gap: 14px;
        align-items: center;
    }
    .insight-card-icon {
        width: 36px;
        height: 36px;
        border-radius: 8px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 18px;
        flex-shrink: 0;
    }
    .insight-card-text {
        font-size: 13px;
        color: #CBD5E1;
        line-height: 1.4;
    }

    /* News Search Result Dark Card */
    .search-card-dark {
        background: #0B1120;
        border: 1px solid #1E293B;
        border-left: 4px solid #00F5FF;
        border-radius: 8px;
        padding: 20px;
        margin-bottom: 14px;
    }
    .search-card-title-text {
        font-size: 17.5px;
        font-weight: 700;
        color: #F8FAFC;
        margin-bottom: 8px;
    }
    .search-meta-pill {
        background: #0F172A;
        color: #CBD5E1;
        padding: 3px 10px;
        border-radius: 4px;
        font-size: 11.5px;
        font-weight: 600;
        border: 1px solid #1E293B;
    }
    .search-meta-cyan { background: rgba(0, 245, 255, 0.1); color: #00F5FF; border-color: #00F5FF; }
    .search-meta-purple { background: rgba(124, 58, 237, 0.15); color: #A78BFA; border-color: #7C3AED; }

    /* High-Contrast Streamlit Input Widgets (text_input, selectbox, slider) */
    div[data-baseweb="input"],
    div[data-baseweb="select"] > div,
    div[data-baseweb="base-input"] {
        background-color: #0F172A !important;
        border: 1px solid #1E293B !important;
        color: #F8FAFC !important;
        border-radius: 8px !important;
    }
    div[data-baseweb="input"] input,
    div[data-baseweb="select"] input,
    div[data-baseweb="select"] span,
    div[data-baseweb="select"] div {
        color: #F8FAFC !important;
        font-weight: 600 !important;
        font-size: 14px !important;
    }
    
    /* Fix Selectbox Overlay Dropdown Menu Options */
    ul[data-baseweb="menu"], div[data-baseweb="popover"] {
        background-color: #0F172A !important;
        border: 1px solid #1E293B !important;
    }
    li[data-baseweb="option"] {
        background-color: #0F172A !important;
        color: #F8FAFC !important;
    }
    li[data-baseweb="option"]:hover, li[aria-selected="true"] {
        background-color: #1E293B !important;
        color: #00F5FF !important;
    }

    /* Fix Quick Search Chips & Action Buttons */
    .stButton > button {
        background-color: #0F172A !important;
        border: 1px solid #1E293B !important;
        color: #F8FAFC !important;
        font-weight: 600 !important;
        border-radius: 8px !important;
        padding: 8px 16px !important;
        transition: all 0.2s ease !important;
    }
    .stButton > button p, .stButton > button span {
        color: #F8FAFC !important;
        font-weight: 600 !important;
    }
    .stButton > button:hover {
        background-color: rgba(0, 245, 255, 0.12) !important;
        border-color: #00F5FF !important;
        color: #00F5FF !important;
        box-shadow: 0 0 10px rgba(0, 245, 255, 0.25) !important;
    }
    .stButton > button:hover p, .stButton > button:hover span {
        color: #00F5FF !important;
    }
    
    /* Fix Widget Labels Text Color */
    label[data-testid="stWidgetLabel"],
    label[data-testid="stWidgetLabel"] p,
    .stSelectbox label p, .stTextInput label p, .stSlider label p {
        color: #F8FAFC !important;
        font-weight: 700 !important;
        font-size: 13.5px !important;
    }

    /* Fix Slider Value Text Color */
    div[data-testid="stSlider"] div[data-testid="stMarkdownContainer"] p,
    div[data-testid="stSlider"] span {
        color: #00F5FF !important;
        font-weight: 700 !important;
    }

    /* Personalized Dark Neon Footer Card */
    .footer-personalized-card {
        margin-top: 40px;
        padding: 22px;
        background: #0B1120;
        border: 1px solid #1E293B;
        border-top: 2px solid #00F5FF;
        border-radius: 10px;
        text-align: center;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
    }
    .footer-social-links {
        display: flex;
        justify-content: center;
        gap: 24px;
        margin-top: 10px;
        font-size: 12px;
    }
    .footer-social-links a {
        color: #A78BFA !important;
        text-decoration: none !important;
        font-weight: 600;
        transition: color 0.2s ease;
    }
    .footer-social-links a:hover {
        color: #00F5FF !important;
        text-decoration: underline !important;
    }
</style>
""", unsafe_allow_html=True)


# Render Top Header Banner (Matching Image 2)
is_conn, is_mock, conn_msg = check_connection()
collection = get_collection()
current_count = collection.count_documents({})

status_str = "MongoDB Connected" if not is_mock else "Local Mock Mode"
curr_time_str = datetime.now().strftime("%H:%M  %d %b %Y")

st.markdown(f"""
<div class="top-nav-banner">
    <div style="display: flex; align-items: center; gap: 12px;">
        <div style="background: linear-gradient(135deg, #00F5FF, #7C3AED); width: 34px; height: 34px; border-radius: 8px; display: flex; align-items: center; justify-content: center; font-size: 18px;">⚡</div>
        <div>
            <div class="top-banner-title">NEWS INTELLIGENCE</div>
            <div class="top-banner-sub">Big Data Search & Analytics Platform</div>
        </div>
    </div>
    <div class="top-banner-badges">
        <span class="banner-badge banner-badge-active">🟢 {status_str}</span>
        <span class="banner-badge banner-badge-active">📊 {current_count:,} Articles</span>
        <span class="banner-badge">⚡ Full-Text Engine Active</span>
        <span class="banner-badge">⏰ {curr_time_str}</span>
    </div>
</div>
""", unsafe_allow_html=True)


# Render Sidebar (Matching Image 2)
st.sidebar.markdown("""
<div class="sidebar-brand-box">
    <div class="brand-icon-box">⚡</div>
    <div>
        <div class="brand-title-text">NEWS</div>
        <div class="brand-sub-text">INTELLIGENCE</div>
    </div>
</div>
""", unsafe_allow_html=True)

nav_option = st.sidebar.radio(
    "Navigation Menu",
    [
        "🚀  Overview",
        "🔍  Search Articles",
        "📊  Publisher Analytics",
        "🏷️  Category Analytics",
        "📈  Trend Analysis",
        "📄  Reports",
        "⚡  Index Strategy"
    ]
)

# Clean string identifier for navigation
clean_nav = nav_option.split("  ")[-1].strip()

st.sidebar.markdown(f"""
<div class="sidebar-status-card">
    <div class="status-card-header">SYSTEM STATUS</div>
    <div class="status-card-dot">● DATABASE CONNECTED</div>
    <div style="font-size: 12px; color: #94A3B8; margin-top: 2px;">MongoDB Atlas</div>
    <div class="status-card-num">{current_count:,}</div>
    <div style="font-size: 10px; font-weight: 700; color: #64748B; letter-spacing: 1px; margin-top: 2px;">DOCUMENTS</div>
    <div style="font-size: 11px; color: #00F5FF; margin-top: 6px; font-weight: 600;">Indexed & Ready</div>
</div>
""", unsafe_allow_html=True)

with st.sidebar.expander("⚙️ Dataset Seeder"):
    seed_cnt = st.number_input("Target Count:", min_value=500, max_value=100000, value=50000, step=5000)
    if st.button("Re-Seed Database"):
        with st.spinner(f"Generating {seed_cnt:,} articles..."):
            seed_database(total_count=seed_cnt, batch_size=2500)
        st.success(f"Generated {seed_cnt:,} articles!")
        st.rerun()

if current_count == 0:
    st.info("Database empty: Seeding dataset automatically...")
    with st.spinner("Seeding initial dataset..."):
        seed_database(total_count=5000, batch_size=2500)
    st.rerun()


# ==========================================
# 1. OVERVIEW PAGE
# ==========================================
if clean_nav == "Overview":
    c_head, c_sel = st.columns([4, 1])
    with c_head:
        st.markdown("""
        <div class="page-title-text">NEWS INTELLIGENCE DASHBOARD</div>
        <div class="page-subtitle-text">Explore, search and analyze large-scale news data stored in MongoDB.</div>
        """, unsafe_allow_html=True)
    with c_sel:
        st.selectbox("Timeframe:", ["Last 12 Months", "All Time", "Past 30 Days"], label_visibility="collapsed")

    with st.spinner("Calculating overview KPIs..."):
        kpis = get_overview_kpis()

    min_year = kpis['min_date'].strftime('%Y') if kpis['min_date'] else '2025'
    max_year = kpis['max_date'].strftime('%Y') if kpis['max_date'] else '2026'

    # KPI Cards Grid (Matching Image 2 exactly in 1 row)
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(f"""
        <div class="kpi-card-target kpi-card-cyan">
            <div class="kpi-card-top-row">
                <div class="kpi-card-label">TOTAL ARTICLES</div>
                <div class="kpi-card-icon kpi-icon-cyan">📄</div>
            </div>
            <div class="kpi-card-num">{format_number(kpis['total_articles'])}</div>
            <div class="kpi-card-sub">Indexed Documents</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="kpi-card-target kpi-card-purple">
            <div class="kpi-card-top-row">
                <div class="kpi-card-label">PUBLISHERS</div>
                <div class="kpi-card-icon kpi-icon-purple">🏛️</div>
            </div>
            <div class="kpi-card-num">{format_number(kpis['total_publishers'])}</div>
            <div class="kpi-card-sub">Active News Agencies</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="kpi-card-target kpi-card-pink">
            <div class="kpi-card-top-row">
                <div class="kpi-card-label">CATEGORIES</div>
                <div class="kpi-card-icon kpi-icon-pink">🎛️</div>
            </div>
            <div class="kpi-card-num">{format_number(kpis['total_categories'])}</div>
            <div class="kpi-card-sub">Topic Domains</div>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div class="kpi-card-target kpi-card-blue">
            <div class="kpi-card-top-row">
                <div class="kpi-card-label">DATA COVERAGE</div>
                <div class="kpi-card-icon kpi-icon-blue">📅</div>
            </div>
            <div class="kpi-card-num" style="font-size: 22px; margin-top: 12px;">{min_year} – {max_year}</div>
            <div class="kpi-card-sub">Timeline Span</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br/>", unsafe_allow_html=True)

    # 2-Column Main Visual Section (Matching Image 2)
    c1, c2 = st.columns([3, 2])

    with c1:
        st.markdown("""
        <div class="unified-chart-card">
            <div style="display: flex; justify-content: space-between; align-items: center;">
                <div>
                    <div class="unified-card-title">📈 NEWS VOLUME OVER TIME</div>
                    <div class="unified-card-sub">Monthly article production timeline</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        month_df = pd.DataFrame(get_monthly_trend_analysis())
        if not month_df.empty:
            fig_line = px.area(
                month_df, x="month", y="article_count",
                markers=True, line_shape="spline",
                color_discrete_sequence=["#00F5FF"]
            )
            apply_plotly_theme(fig_line, "", "", "")
            st.plotly_chart(fig_line, use_container_width=True, config={"displayModeBar": False})

    with c2:
        st.markdown("""
        <div class="unified-chart-card">
            <div class="unified-card-title">📊 CATEGORY DISTRIBUTION</div>
            <div class="unified-card-sub">Market share across major news categories</div>
        </div>
        """, unsafe_allow_html=True)
        cat_df = pd.DataFrame(get_category_analysis())
        if not cat_df.empty:
            fig_donut = px.pie(
                cat_df, names="category", values="article_count",
                hole=0.6, color_discrete_sequence=COLOR_PALETTE
            )
            fig_donut.add_annotation(text=f"<b>{len(cat_df)}</b><br>CATEGORIES", x=0.5, y=0.5, showarrow=False, font=dict(size=15, color="#F8FAFC"))
            apply_plotly_theme(fig_donut, "")
            st.plotly_chart(fig_donut, use_container_width=True, config={"displayModeBar": False})

    # Lower Dashboard Grid (Matching Image 2)
    lc1, lc2 = st.columns([3, 2])

    with lc1:
        st.markdown("""
        <div class="unified-chart-card">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px;">
                <div>
                    <div class="unified-card-title">📰 RECENT ARTICLES</div>
                    <div class="unified-card-sub">Latest news articles from the database</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        recents = get_recent_articles(limit=5)
        for r in recents:
            pub_date_str = format_datetime(r["published_at"])[:12]
            st.markdown(f"""
            <div class="recent-item-row">
                <div style="display: flex; align-items: center; gap: 10px;">
                    <span style="color: #00F5FF; font-size: 10px;">●</span>
                    <span class="recent-item-title">{r['title'][:55]}...</span>
                </div>
                <div class="recent-item-meta">
                    <span class="search-meta-pill search-meta-purple">{r['category']}</span>
                    <span style="font-size: 11px; color: #64748B;">{r['source']} • {pub_date_str}</span>
                </div>
            </div>
            """, unsafe_allow_html=True)

    with lc2:
        st.markdown("""
        <div class="unified-chart-card">
            <div class="unified-card-title">💡 KEY INSIGHTS</div>
            <div class="unified-card-sub">Automatically generated insights from your data</div>
        </div>
        """, unsafe_allow_html=True)
        if not cat_df.empty:
            total_arts = cat_df["article_count"].sum()
            top_c = cat_df.iloc[0]
            top_share = (top_c["article_count"] / total_arts) * 100
            top_3 = cat_df.head(3)
            top_3_share = (top_3["article_count"].sum() / total_arts) * 100

            st.markdown(f"""
            <div class="insight-card-item">
                <div class="insight-card-icon" style="background: rgba(0, 245, 255, 0.1); color: #00F5FF;">🏆</div>
                <div class="insight-card-text"><b>{top_c['category']}</b> represents the largest domain share (<b>{top_share:.1f}%</b>) with <b>{top_c['article_count']:,}</b> articles.</div>
            </div>
            <div class="insight-card-item">
                <div class="insight-card-icon" style="background: rgba(124, 58, 237, 0.15); color: #A78BFA;">🎛️</div>
                <div class="insight-card-text">News article coverage is distributed across <b>{len(cat_df)} major categories</b>.</div>
            </div>
            <div class="insight-card-item">
                <div class="insight-card-icon" style="background: rgba(255, 79, 216, 0.15); color: #FF4FD8;">⭐</div>
                <div class="insight-card-text">The top three categories account for <b>{top_3_share:.1f}%</b> of total news coverage.</div>
            </div>
            """, unsafe_allow_html=True)


# ==========================================
# 2. SEARCH ARTICLES PAGE
# ==========================================
elif clean_nav == "Search Articles":
    st.markdown("""
    <div class="page-title-text">SEARCH THE NEWS</div>
    <div class="page-subtitle-text">Search thousands of articles using MongoDB full-text indexing.</div>
    """, unsafe_allow_html=True)

    # Predefined Quick Chips
    st.markdown("**Quick Searches:** Click any chip to quick search:")
    demo_cols = st.columns(6)
    predefined = get_predefined_queries()

    selected_query = ""
    for idx, q_text in enumerate(predefined):
        if demo_cols[idx].button(f"🔍 {q_text.title()}", key=f"chip_{idx}"):
            selected_query = q_text

    # Search Bar
    search_query = st.text_input(
        "Search Query:",
        value=selected_query if selected_query else "artificial intelligence",
        placeholder='Search for "artificial intelligence", "climate change", "cricket"...'
    )

    # Filter Controls Grid
    fc1, fc2, fc3, fc4 = st.columns(4)
    with fc1:
        cat_filter = st.selectbox("Category Filter:", ["All Categories"] + CATEGORIES)
    with fc2:
        src_filter = st.selectbox("Publisher Filter:", ["All Sources"] + PUBLISHERS)
    with fc3:
        sort_by = st.selectbox("Sort Order:", ["relevance", "date_desc", "date_asc"], format_func=lambda x: "Relevance Score" if x=="relevance" else ("Newest First" if x=="date_desc" else "Oldest First"))
    with fc4:
        limit = st.select_slider("Results count:", options=[5, 10, 20, 50, 100], value=10)

    # Execute Search Query
    with st.spinner("Querying MongoDB $text index..."):
        search_res = search_articles(
            query=search_query,
            category=cat_filter,
            source=src_filter,
            sort_by=sort_by,
            limit=limit
        )

    st.markdown(f"**Found {search_res['total_matches']:,} matching articles** for query: *'{search_res['query']}'*")

    # Render Search Result Cards
    if search_res["results"]:
        for art in search_res["results"]:
            score_tag = f"<span class='search-meta-pill search-meta-cyan'>TextScore: {art['score']}</span>" if art.get("score") else ""
            st.markdown(f"""
            <div class="search-card-dark">
                <div class="search-card-title-text">{art['title']}</div>
                <div style="display: flex; gap: 8px; margin-bottom: 10px;">
                    <span class="search-meta-pill">Source: {art['source']}</span>
                    <span class="search-meta-pill search-meta-purple">Category: {art['category']}</span>
                    <span class="search-meta-pill">Date: {format_datetime(art['published_at'])}</span>
                    {score_tag}
                </div>
                <div class="snippet-dark-box">{art['snippet']}</div>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div style="background: #0B1120; border: 1px dashed #1E293B; border-radius: 8px; padding: 30px; text-align: center;">
            <div style="font-weight: 700; color: #94A3B8;">No Matching Articles Found</div>
            <div style="font-size: 13px; color: #64748B; margin-top: 4px;">Try searching for broader terms like "technology", "elections", or selecting "All Categories".</div>
        </div>
        """, unsafe_allow_html=True)


# ==========================================
# 3. PUBLISHER ANALYTICS PAGE
# ==========================================
elif clean_nav == "Publisher Analytics":
    st.markdown("""
    <div class="page-title-text">PUBLISHER INTELLIGENCE</div>
    <div class="page-subtitle-text">Analyze news production volume across active media outlets.</div>
    """, unsafe_allow_html=True)

    with st.spinner("Aggregating publisher statistics..."):
        pub_df = pd.DataFrame(get_publisher_analysis())
        m_pub_df = pd.DataFrame(get_monthly_publisher_trend())

    if not pub_df.empty:
        total_pubs = len(pub_df)
        top_pub_name = pub_df.iloc[0]["publisher"]
        top_pub_count = pub_df.iloc[0]["article_count"]
        avg_pub_count = int(pub_df["article_count"].mean())

        # Top KPI Cards
        pk1, pk2, pk3, pk4 = st.columns(4)
        with pk1:
            st.markdown(f"""
            <div class="kpi-card-target kpi-card-cyan">
                <div class="kpi-card-top-row">
                    <div class="kpi-card-label">TOTAL PUBLISHERS</div>
                    <div class="kpi-card-icon kpi-icon-cyan">🏛️</div>
                </div>
                <div class="kpi-card-num">{total_pubs}</div>
                <div class="kpi-card-sub">Active Outlets</div>
            </div>
            """, unsafe_allow_html=True)
        with pk2:
            st.markdown(f"""
            <div class="kpi-card-target kpi-card-purple">
                <div class="kpi-card-top-row">
                    <div class="kpi-card-label">TOP PUBLISHER</div>
                    <div class="kpi-card-icon kpi-icon-purple">🏆</div>
                </div>
                <div class="kpi-card-num" style="font-size: 18px; margin-top: 10px;">{top_pub_name}</div>
                <div class="kpi-card-sub">Leading Output</div>
            </div>
            """, unsafe_allow_html=True)
        with pk3:
            st.markdown(f"""
            <div class="kpi-card-target kpi-card-pink">
                <div class="kpi-card-top-row">
                    <div class="kpi-card-label">TOP OUTPUT VOLUME</div>
                    <div class="kpi-card-icon kpi-icon-pink">📈</div>
                </div>
                <div class="kpi-card-num">{top_pub_count:,}</div>
                <div class="kpi-card-sub">Articles Published</div>
            </div>
            """, unsafe_allow_html=True)
        with pk4:
            st.markdown(f"""
            <div class="kpi-card-target kpi-card-blue">
                <div class="kpi-card-top-row">
                    <div class="kpi-card-label">AVG / PUBLISHER</div>
                    <div class="kpi-card-icon kpi-icon-blue">📊</div>
                </div>
                <div class="kpi-card-num">{avg_pub_count:,}</div>
                <div class="kpi-card-sub">Mean Production</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<br/>", unsafe_allow_html=True)

        st.markdown("""
        <div class="unified-chart-card">
            <div class="unified-card-title">Top Publishers Ranking</div>
            <div class="unified-card-sub">Total articles published per news agency ($group by source pipeline).</div>
        </div>
        """, unsafe_allow_html=True)
        fig_pub_bar = px.bar(
            pub_df, x="article_count", y="publisher", orientation="h",
            color="article_count", color_continuous_scale="Viridis", text="article_count"
        )
        apply_plotly_theme(fig_pub_bar, "", "Articles", "Publisher")
        st.plotly_chart(fig_pub_bar, use_container_width=True, config={"displayModeBar": False})

        st.markdown("""
        <div class="unified-chart-card">
            <div class="unified-card-title">Monthly Publisher Trends</div>
            <div class="unified-card-sub">Chronological publishing velocity across publishers.</div>
        </div>
        """, unsafe_allow_html=True)
        if not m_pub_df.empty:
            fig_m_pub = px.line(m_pub_df, x="month", y="article_count", color="publisher", markers=True)
            apply_plotly_theme(fig_m_pub, "", "Month", "Articles")
            st.plotly_chart(fig_m_pub, use_container_width=True, config={"displayModeBar": False})

        st.subheader("Top Publishers Ranking Table")
        st.dataframe(pub_df, use_container_width=True, hide_index=True)


# ==========================================
# 4. CATEGORY ANALYTICS PAGE
# ==========================================
elif clean_nav == "Category Analytics":
    st.markdown("""
    <div class="page-title-text">CATEGORY INTELLIGENCE</div>
    <div class="page-subtitle-text">Understand how news coverage is distributed across major domains.</div>
    """, unsafe_allow_html=True)

    with st.spinner("Calculating category aggregations..."):
        cat_df = pd.DataFrame(get_category_analysis())
        total_arts = cat_df["article_count"].sum() if not cat_df.empty else 0

    if not cat_df.empty:
        top_cat = cat_df.iloc[0]
        top_cat_name = top_cat["category"]
        top_cat_count = top_cat["article_count"]
        leading_share = (top_cat_count / total_arts) * 100 if total_arts > 0 else 0

        # 4 Top Insight KPI Cards Grid
        ck1, ck2, ck3, ck4 = st.columns(4)

        with ck1:
            st.markdown(f"""
            <div class="kpi-card-target kpi-card-cyan">
                <div class="kpi-card-top-row">
                    <div class="kpi-card-label">TOP CATEGORY</div>
                    <div class="kpi-card-icon kpi-icon-cyan">🏆</div>
                </div>
                <div class="kpi-card-num" style="font-size: 20px; margin-top: 8px;">{top_cat_name}</div>
                <div class="kpi-card-sub">Most Published Domain</div>
            </div>
            """, unsafe_allow_html=True)

        with ck2:
            st.markdown(f"""
            <div class="kpi-card-target kpi-card-purple">
                <div class="kpi-card-top-row">
                    <div class="kpi-card-label">CATEGORY COUNT</div>
                    <div class="kpi-card-icon kpi-icon-purple">🎛️</div>
                </div>
                <div class="kpi-card-num">{len(cat_df)}</div>
                <div class="kpi-card-sub">Topic Categories</div>
            </div>
            """, unsafe_allow_html=True)

        with ck3:
            st.markdown(f"""
            <div class="kpi-card-target kpi-card-pink">
                <div class="kpi-card-top-row">
                    <div class="kpi-card-label">LEADING SHARE</div>
                    <div class="kpi-card-icon kpi-icon-pink">📊</div>
                </div>
                <div class="kpi-card-num">{leading_share:.1f}%</div>
                <div class="kpi-card-sub">Top Category Weight</div>
            </div>
            """, unsafe_allow_html=True)

        with ck4:
            st.markdown(f"""
            <div class="kpi-card-target kpi-card-blue">
                <div class="kpi-card-top-row">
                    <div class="kpi-card-label">TOTAL ARTICLES</div>
                    <div class="kpi-card-icon kpi-icon-blue">📄</div>
                </div>
                <div class="kpi-card-num">{total_arts:,}</div>
                <div class="kpi-card-sub">Indexed Payload</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<br/>", unsafe_allow_html=True)

        # 2-Column Chart Grid
        col_cat1, col_cat2 = st.columns(2)

        with col_cat1:
            st.markdown("""
            <div class="unified-chart-card">
                <div class="unified-card-title">Category Distribution</div>
                <div class="unified-card-sub">Donut chart showing proportional category market share.</div>
            </div>
            """, unsafe_allow_html=True)
            fig_donut = px.pie(
                cat_df, names="category", values="article_count",
                hole=0.55, color_discrete_sequence=COLOR_PALETTE
            )
            apply_plotly_theme(fig_donut, "")
            st.plotly_chart(fig_donut, use_container_width=True, config={"displayModeBar": False})

        with col_cat2:
            st.markdown("""
            <div class="unified-chart-card">
                <div class="unified-card-title">Article Volume by Category</div>
                <div class="unified-card-sub">Horizontal bar breakdown of documents stored per category.</div>
            </div>
            """, unsafe_allow_html=True)
            fig_bar_cat = px.bar(
                cat_df, x="article_count", y="category", orientation="h",
                color="category", color_discrete_sequence=COLOR_PALETTE, text="article_count"
            )
            apply_plotly_theme(fig_bar_cat, "", "Articles", "Category")
            st.plotly_chart(fig_bar_cat, use_container_width=True, config={"displayModeBar": False})

        # Dynamic Key Insights Panel
        top_3 = cat_df.head(3)
        top_3_names = ", ".join(top_3["category"].tolist())
        top_3_share = (top_3["article_count"].sum() / total_arts) * 100 if total_arts > 0 else 0

        st.markdown(f"""
        <div class="unified-chart-card">
            <div class="unified-card-title" style="color: #00F5FF;">💡 KEY INSIGHTS</div>
            <div class="unified-card-sub">Automatically generated insights from your data</div>
            <div style="margin-top: 14px;">
                <div class="insight-card-item">
                    <div class="insight-card-icon" style="background: rgba(0, 245, 255, 0.1); color: #00F5FF;">🏆</div>
                    <div class="insight-card-text"><b>{top_cat_name}</b> represents the largest domain share (<b>{leading_share:.1f}%</b>) with <b>{top_cat_count:,}</b> articles.</div>
                </div>
                <div class="insight-card-item">
                    <div class="insight-card-icon" style="background: rgba(124, 58, 237, 0.15); color: #A78BFA;">🎛️</div>
                    <div class="insight-card-text">News article coverage is distributed across <b>{len(cat_df)} major topic domains</b>.</div>
                </div>
                <div class="insight-card-item">
                    <div class="insight-card-icon" style="background: rgba(255, 79, 216, 0.15); color: #FF4FD8;">⭐</div>
                    <div class="insight-card-text">The top three categories (<b>{top_3_names}</b>) account for <b>{top_3_share:.1f}%</b> of total media coverage.</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)


# ==========================================
# 5. TREND ANALYSIS PAGE
# ==========================================
elif clean_nav == "Trend Analysis":
    st.markdown("""
    <div class="page-title-text">NEWS TRENDS</div>
    <div class="page-subtitle-text">Track article publication velocity and keyword popularity over time.</div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="unified-chart-card">
        <div class="unified-card-title">ARTICLES PUBLISHED OVER TIME</div>
        <div class="unified-card-sub">Monthly article production timeline.</div>
    </div>
    """, unsafe_allow_html=True)

    month_df = pd.DataFrame(get_monthly_trend_analysis())
    if not month_df.empty:
        fig_area = px.area(
            month_df, x="month", y="article_count",
            markers=True, line_shape="spline",
            color_discrete_sequence=["#00F5FF"]
        )
        apply_plotly_theme(fig_area, "", "Month", "Articles")
        st.plotly_chart(fig_area, use_container_width=True, config={"displayModeBar": False})

    st.markdown("---")
    st.markdown("### TRENDING TOPICS")
    st.caption("Enter a keyword to plot term occurrence frequency chronologically:")

    kw_query = st.text_input("Track Keyword:", value="artificial intelligence")
    if kw_query.strip():
        with st.spinner(f"Computing frequency timeline for '{kw_query}'..."):
            kw_df = pd.DataFrame(get_keyword_trend_analysis(kw_query.strip()))

        if not kw_df.empty:
            fig_kw_line = px.line(
                kw_df, x="month", y="frequency", markers=True,
                color_discrete_sequence=["#22D3EE"]
            )
            apply_plotly_theme(fig_kw_line, f"Mentions of '{kw_query}' Over Time", "Month", "Occurrences")
            st.plotly_chart(fig_kw_line, use_container_width=True, config={"displayModeBar": False})
            st.dataframe(kw_df, use_container_width=True, hide_index=True)


# ==========================================
# 6. REPORTS PAGE
# ==========================================
elif clean_nav == "Reports":
    st.markdown("""
    <div class="page-title-text">ANALYTICS REPORTS</div>
    <div class="page-subtitle-text">Generate a comprehensive PDF report from the current dataset.</div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="unified-chart-card">
        <div class="unified-card-title">Executive BDA PDF Report Generator</div>
        <div class="unified-card-sub">Compiles live MongoDB aggregation metrics into an academic PDF report using ReportLab.</div>
        <div style="font-size: 13px; color: #CBD5E1; margin-top: 12px; line-height: 1.6;">
            <b>Report Contents Included:</b>
            <ul>
                <li>Dataset Overview & KPI Metrics</li>
                <li>Full-Text Search Engine Architecture</li>
                <li>Publisher Volume Breakdown</li>
                <li>Category Share Analytics</li>
                <li>Monthly Production Trend Analysis</li>
                <li>Automated Key Insights & Conclusion</li>
            </ul>
        </div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("GENERATE PDF REPORT", type="primary"):
        with st.spinner("Compiling PDF report via ReportLab..."):
            pdf_path = generate_pdf_report()

        st.success("✅ Report generated successfully!")

        with open(pdf_path, "rb") as pdf_file:
            pdf_bytes = pdf_file.read()

        st.download_button(
            label="📥 Download News_Big_Data_Analytics_Report.pdf",
            data=pdf_bytes,
            file_name="News_Big_Data_Analytics_Report.pdf",
            mime="application/pdf"
        )


# ==========================================
# 7. INDEX STRATEGY PAGE
# ==========================================
elif clean_nav == "Index Strategy":
    st.markdown("""
    <div class="page-title-text">MONGODB INDEX STRATEGY</div>
    <div class="page-subtitle-text">Active MongoDB performance indexes configured to support sub-second full-text search and aggregations.</div>
    """, unsafe_allow_html=True)

    explanations = get_index_explanations()
    for idx_key, idx_info in explanations.items():
        with st.expander(f"🔹 Index: {idx_key} ({idx_info['type']})"):
            st.markdown(f"**Fields Indexed:** `{idx_info['fields']}`")
            st.markdown(f"**System Purpose:** {idx_info['purpose']}")
            st.markdown(f"**Academic Justification:** {idx_info['why_useful']}")


# Render Personalized Footer for Rakshita D
st.markdown("""
<div class="footer-personalized-card">
    <div style="font-weight: 900; font-size: 15px; background: linear-gradient(90deg, #FFFFFF, #00F5FF); -webkit-background-clip: text; -webkit-text-fill-color: transparent; letter-spacing: 0.5px;">
        NEWS ARTICLE BIG DATA SEARCH ENGINE
    </div>
    <div style="font-size: 13px; color: #CBD5E1; margin-top: 6px;">
        Designed & Developed by <span style="color: #00F5FF; font-weight: 800;">RAKSHITA D</span> • Information Science & Engineering, SKIT
    </div>
    <div class="footer-social-links">
        <a href="mailto:rakshitad76@gmail.com" target="_blank">📧 rakshitad76@gmail.com</a>
        <a href="https://github.com/rakshitad22" target="_blank">💻 github.com/rakshitad22</a>
        <a href="https://linkedin.com/in/rakshita-d-8b7539308" target="_blank">💼 linkedin.com/in/rakshita-d-8b7539308</a>
    </div>
    <div style="font-size: 11px; color: #64748B; margin-top: 10px;">
        Big Data Analytics (BDA) Capstone Project • Powered by MongoDB Atlas & Streamlit
    </div>
</div>
""", unsafe_allow_html=True)
