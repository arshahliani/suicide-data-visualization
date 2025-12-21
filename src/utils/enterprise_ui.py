"""
🎨 ENTERPRISE-GRADE UI/UX DESIGN SYSTEM
Complete professional styling for Streamlit dashboards
Quality comparable to Tableau, Power BI, and modern SaaS applications
"""

import streamlit as st
from datetime import datetime

# ============================================================================
# COLOR PALETTE - Professional & Calming (Sensitive Data Appropriate)
# ============================================================================

# Primary Palette (Deep Blues - Trust, Calm, Professional)
PRIMARY_COLORS = {
    'primary_900': '#0F172A',      # Deepest blue-gray (headers, text)
    'primary_800': '#1E293B',      # Dark blue-gray
    'primary_700': '#334155',      # Medium-dark
    'primary_600': '#475569',      # Medium
    'primary_500': '#64748B',      # Base gray-blue
    'primary_400': '#94A3B8',      # Light gray-blue
    'primary_300': '#CBD5E1',      # Very light
    'primary_200': '#E2E8F0',      # Background light
    'primary_100': '#F1F5F9',      # Lightest background
    'primary_50': '#F8FAFC',       # Near white
}

# Accent Palette (Teal - Balance, Growth, Harmony)
ACCENT_COLORS = {
    'accent_dark': '#0E7490',      # Dark teal
    'accent_main': '#06B6D4',      # Main teal
    'accent_light': '#67E8F9',     # Light teal
    'accent_pale': '#CFFAFE',      # Pale teal
}

# Semantic Colors
SEMANTIC_COLORS = {
    'success': '#10B981',          # Green
    'success_light': '#D1FAE5',    # Light green bg
    'warning': '#F59E0B',          # Amber
    'warning_light': '#FEF3C7',    # Light amber bg
    'error': '#EF4444',            # Red
    'error_light': '#FEE2E2',      # Light red bg
    'info': '#3B82F6',             # Blue
    'info_light': '#DBEAFE',       # Light blue bg
}

# Chart Colors (Colorblind-safe)
CHART_COLORS = {
    'chart_1': '#06B6D4',          # Teal
    'chart_2': '#8B5CF6',          # Purple
    'chart_3': '#F59E0B',          # Amber
    'chart_4': '#10B981',          # Green
    'chart_5': '#EF4444',          # Red
    'chart_6': '#6366F1',          # Indigo
    'chart_7': '#EC4899',          # Pink
    'chart_8': '#14B8A6',          # Cyan
}

# ============================================================================
# TYPOGRAPHY
# ============================================================================

FONTS = {
    'heading': "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif",
    'body': "'Open Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif",
    'mono': "'JetBrains Mono', 'Courier New', monospace"
}

FONT_SIZES = {
    'h1': '36px',
    'h2': '24px',
    'h3': '20px',
    'h4': '18px',
    'body': '16px',
    'small': '14px',
    'tiny': '12px',
}

# ============================================================================
# SPACING SYSTEM (8px grid)
# ============================================================================

SPACING = {
    'xs': '4px',
    'sm': '8px',
    'md': '16px',
    'lg': '24px',
    'xl': '32px',
    'xxl': '48px',
}

# ============================================================================
# MAIN CSS INJECTION
# ============================================================================

def inject_enterprise_css():
    """Inject complete enterprise-grade CSS."""
    
    css = f"""
    <style>
    /* ===================================================================
       GOOGLE FONTS IMPORT
       =================================================================== */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Open+Sans:wght@300;400;600;700&family=JetBrains+Mono:wght@400;500&display=swap');
    
    /* ===================================================================
       GLOBAL RESET & BASE STYLES
       =================================================================== */
    * {{
        margin: 0;
        padding: 0;
        box-sizing: border-box;
    }}
    
    html, body, [class*="css"] {{
        font-family: {FONTS['body']};
        color: {PRIMARY_COLORS['primary_900']};
        font-size: {FONT_SIZES['body']};
        line-height: 1.6;
        -webkit-font-smoothing: antialiased;
        -moz-osx-font-smoothing: grayscale;
    }}
    
    /* ===================================================================
       MAIN CONTAINER & LAYOUT
       =================================================================== */
    .main {{
        background: linear-gradient(135deg, {PRIMARY_COLORS['primary_50']} 0%, {PRIMARY_COLORS['primary_100']} 100%);
        padding-bottom: 80px !important;
    }}
    
    .block-container {{
        padding: {SPACING['xl']} {SPACING['lg']} !important;
        max-width: 1400px !important;
    }}
    
    /* ===================================================================
       SIDEBAR - PROFESSIONAL NAVIGATION
       =================================================================== */
    [data-testid="stSidebar"] {{
        background: #1e293b !important;
        padding: 0 !important;
        box-shadow: 4px 0 24px rgba(0, 0, 0, 0.25);
    }}
    
    [data-testid="stSidebar"] > div:first-child {{
        padding: {SPACING['lg']} !important;
        background: #1e293b !important;
    }}
    
    /* Sidebar Logo/Header */
    [data-testid="stSidebar"] .sidebar-header {{
        background: {PRIMARY_COLORS['primary_900']};
        padding: {SPACING['lg']};
        margin: -{SPACING['lg']} -{SPACING['lg']} {SPACING['xl']} -{SPACING['lg']};
        border-bottom: 3px solid {ACCENT_COLORS['accent_main']};
    }}
    
    /* Sidebar Navigation Items */
    [data-testid="stSidebar"] .css-1544g2n {{
        padding: 0 !important;
    }}
    
    [data-testid="stSidebar"] a {{
        color: #f1f5f9 !important;
        text-decoration: none !important;
        display: block !important;
        padding: {SPACING['md']} {SPACING['lg']} !important;
        margin: {SPACING['sm']} 0 !important;
        border-radius: 8px !important;
        font-size: 16px !important;
        font-weight: 600 !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        position: relative !important;
        overflow: hidden !important;
        background: rgba(255, 255, 255, 0.08) !important;
    }}
    
    [data-testid="stSidebar"] a::before {{
        content: '';
        position: absolute;
        left: 0;
        top: 0;
        bottom: 0;
        width: 4px;
        background: {ACCENT_COLORS['accent_main']};
        transform: scaleY(0);
        transition: transform 0.3s ease;
    }}
    
    [data-testid="stSidebar"] a:hover {{
        background: rgba(255, 255, 255, 0.15) !important;
        color: white !important;
        transform: translateX(4px);
    }}
    
    [data-testid="stSidebar"] a:hover::before {{
        transform: scaleY(1);
    }}
    
    /* Active page */
    [data-testid="stSidebar"] .stPageLink-active {{
        background: linear-gradient(90deg, #3b82f6 0%, #60a5fa 100%) !important;
        color: white !important;
        font-weight: 700 !important;
        box-shadow: 0 4px 16px rgba(59, 130, 246, 0.4) !important;
    }}
    
    /* Sidebar Section Headers */
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {{
        color: #f1f5f9 !important;
        font-family: {FONTS['heading']} !important;
        font-weight: 700 !important;
        margin: {SPACING['xl']} 0 {SPACING['md']} 0 !important;
        font-size: 18px !important;
        text-transform: uppercase;
        letter-spacing: 1px;
        border-bottom: 2px solid #475569;
        padding-bottom: {SPACING['sm']};
    }}
    
    /* Sidebar Filters */
    [data-testid="stSidebar"] label {{
        color: #e2e8f0 !important;
        font-weight: 600 !important;
        font-size: 14px !important;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-bottom: {SPACING['sm']} !important;
    }}
    
    /* ===================================================================
       TYPOGRAPHY SCALE
       =================================================================== */
    h1 {{
        font-family: {FONTS['heading']} !important;
        font-size: {FONT_SIZES['h1']} !important;
        font-weight: 800 !important;
        color: #0e7490;  /* Strong Teal */
        line-height: 1.2 !important;
        margin-bottom: {SPACING['md']} !important;
        letter-spacing: -0.5px;
    }}
    
    h2 {{
        font-family: {FONTS['heading']} !important;
        font-size: {FONT_SIZES['h2']} !important;
        font-weight: 700 !important;
        color: #0e7490;  /* Strong Teal */
        margin-top: {SPACING['xl']} !important;
        margin-bottom: {SPACING['md']} !important;
    }}
    
    h3 {{
        font-family: {FONTS['heading']} !important;
        font-size: {FONT_SIZES['h3']} !important;
        font-weight: 600 !important;
        color: #155e75;  /* Slightly darker Teal */
        margin-top: {SPACING['lg']} !important;
        margin-bottom: {SPACING['sm']} !important;
    }}
    
    h4 {{
        font-family: {FONTS['heading']} !important;
        font-size: {FONT_SIZES['h4']} !important;
        font-weight: 600 !important;
        color: {PRIMARY_COLORS['primary_700']};
    }}
    
    /* ===================================================================
       CARDS & CONTAINERS
       =================================================================== */
    .dashboard-card {{
        background: white;
        border-radius: 12px;
        padding: {SPACING['lg']};
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.08), 0 1px 3px rgba(15, 23, 42, 0.04);
        border: 1px solid {PRIMARY_COLORS['primary_200']};
        transition: all 0.3s ease;
        margin-bottom: {SPACING['lg']};
    }}
    
    .dashboard-card:hover {{
        box-shadow: 0 8px 24px rgba(15, 23, 42, 0.12), 0 4px 8px rgba(15, 23, 42, 0.06);
        transform: translateY(-2px);
    }}
    
    /* KPI Cards */
    div[data-testid="metric-container"] {{
        background: white;
        padding: {SPACING['lg']};
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.08);
        border-left: 4px solid {ACCENT_COLORS['accent_main']};
        transition: all 0.3s ease;
    }}
    
    div[data-testid="metric-container"]:hover {{
        transform: translateY(-4px) scale(1.02);
        box-shadow: 0 12px 32px rgba(6, 182, 212, 0.15);
    }}
    
    [data-testid="stMetricValue"] {{
        font-size: 42px !important;
        font-weight: 800 !important;
        color: {PRIMARY_COLORS['primary_900']} !important;
        font-family: {FONTS['heading']} !important;
    }}
    
    [data-testid="stMetricLabel"] {{
        font-size: 14px !important;
        font-weight: 600 !important;
        color: {PRIMARY_COLORS['primary_600']} !important;
        text-transform: uppercase;
        letter-spacing: 1px;
    }}
    
    [data-testid="stMetricDelta"] {{
        font-size: 16px !important;
        font-weight: 600 !important;
    }}
    
    /* ===================================================================
       BUTTONS & INTERACTIVE ELEMENTS
       =================================================================== */
    .stButton > button {{
        background: linear-gradient(135deg, {ACCENT_COLORS['accent_dark']} 0%, {ACCENT_COLORS['accent_main']} 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 12px 32px;
        font-size: 16px;
        font-weight: 600;
        font-family: {FONTS['heading']};
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        box-shadow: 0 4px 12px rgba(6, 182, 212, 0.2);
        cursor: pointer;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }}
    
    .stButton > button:hover {{
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(6, 182, 212, 0.3);
        background: linear-gradient(135deg, {ACCENT_COLORS['accent_main']} 0%, {ACCENT_COLORS['accent_light']} 100%);
    }}
    
    .stButton > button:active {{
        transform: translateY(0);
    }}
    
    /* Secondary Button Style */
    .stButton.secondary > button {{
        background: transparent;
        color: {ACCENT_COLORS['accent_dark']};
        border: 2px solid {ACCENT_COLORS['accent_dark']};
        box-shadow: none;
    }}
    
    .stButton.secondary > button:hover {{
        background: {ACCENT_COLORS['accent_dark']};
        color: white;
    }}
    
    /* ===================================================================
       TABS
       =================================================================== */
    .stTabs [data-baseweb="tab-list"] {{
        gap: {SPACING['sm']};
        background: white;
        padding: {SPACING['sm']};
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.08);
        margin-bottom: {SPACING['lg']};
    }}
    
    .stTabs [data-baseweb="tab"] {{
        height: 56px;
        padding: {SPACING['md']} {SPACING['lg']};
        background-color: transparent;
        border-radius: 8px;
        color: {PRIMARY_COLORS['primary_600']};
        font-size: 16px;
        font-weight: 600;
        font-family: {FONTS['heading']};
        transition: all 0.3s ease;
        border: 2px solid transparent;
    }}
    
    .stTabs [data-baseweb="tab"]:hover {{
        background-color: {PRIMARY_COLORS['primary_100']};
        color: {PRIMARY_COLORS['primary_900']};
    }}
    
    .stTabs [aria-selected="true"] {{
        background: linear-gradient(135deg, {ACCENT_COLORS['accent_dark']} 0%, {ACCENT_COLORS['accent_main']} 100%) !important;
        color: white !important;
        border-color: {ACCENT_COLORS['accent_main']};
        box-shadow: 0 4px 12px rgba(6, 182, 212, 0.2);
    }}
    
    /* ===================================================================
       ALERTS & NOTIFICATIONS
       =================================================================== */
    .stAlert {{
        border-radius: 12px;
        border-left: 4px solid;
        padding: {SPACING['lg']};
        font-size: 15px;
        line-height: 1.6;
        margin: {SPACING['md']} 0;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.06);
    }}
    
    div[data-baseweb="notification"][kind="info"] {{
        background: {SEMANTIC_COLORS['info_light']};
        border-left-color: {SEMANTIC_COLORS['info']};
        color: #1E40AF;
    }}
    
    div[data-baseweb="notification"][kind="warning"] {{
        background: {SEMANTIC_COLORS['warning_light']};
        border-left-color: {SEMANTIC_COLORS['warning']};
        color: #92400E;
    }}
    
    
    div[data-baseweb="notification"][kind="error"] {{
        background: {SEMANTIC_COLORS['error_light']};
        border-left-color: {SEMANTIC_COLORS['error']};
        color: #991B1B;
    }}
    
    div[data-baseweb="notification"][kind="success"] {{
        background: {SEMANTIC_COLORS['success_light']};
        border-left-color: {SEMANTIC_COLORS['success']};
        color: #065F46;
    }}
    
    /* ===================================================================
       FORMS & INPUTS
       =================================================================== */
    .stSelectbox, .stMultiSelect, .stTextInput, .stNumberInput {{
        margin-bottom: {SPACING['md']};
    }}
    
    [data-baseweb="select"], [data-baseweb="input"] {{
        border-radius: 8px !important;
        border-color: {PRIMARY_COLORS['primary_300']} !important;
        font-size: 15px !important;
    }}
    
    [data-baseweb="select"]:hover, [data-baseweb="input"]:hover {{
        border-color: {ACCENT_COLORS['accent_main']} !important;
    }}
    
    [data-baseweb="select"]:focus, [data-baseweb="input"]:focus {{
        border-color: {ACCENT_COLORS['accent_main']} !important;
        box-shadow: 0 0 0 3px rgba(6, 182, 212, 0.1) !important;
    }}
    
    /* Slider */
    .stSlider {{
        padding: {SPACING['md']} 0;
    }}
    
    /* ===================================================================
       DATA TABLES
       =================================================================== */
    .dataframe {{
        border: none !important;
        border-radius: 12px !important;
        overflow: hidden !important;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.08) !important;
    }}
    
    .dataframe thead th {{
        background: linear-gradient(135deg, {PRIMARY_COLORS['primary_900']} 0%, {PRIMARY_COLORS['primary_800']} 100%) !important;
        color: white !important;
        font-weight: 700 !important;
        padding: {SPACING['md']} !important;
        font-size: 14px !important;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        border: none !important;
    }}
    
    .dataframe tbody td {{
        padding: {SPACING['md']} !important;
        border-bottom: 1px solid {PRIMARY_COLORS['primary_200']} !important;
        font-size: 14px;
    }}
    
    .dataframe tbody tr:nth-child(even) {{
        background-color: {PRIMARY_COLORS['primary_50']};
    }}
    
    .dataframe tbody tr:hover {{
        background-color: {ACCENT_COLORS['accent_pale']} !important;
        transition: background-color 0.2s ease;
    }}
    
    /* ===================================================================
       EXPANDERS & ACCORDIONS
       =================================================================== */
    .streamlit-expanderHeader {{
        background: white;
        border-radius: 8px;
        padding: {SPACING['md']} !important;
        font-weight: 600 !important;
        font-size: 16px !important;
        border: 1px solid {PRIMARY_COLORS['primary_200']};
       transition: all 0.3s ease;
    }}
    
    .streamlit-expanderHeader:hover {{
        background: {PRIMARY_COLORS['primary_50']};
        border-color: {ACCENT_COLORS['accent_main']};
    }}
    
    /* ===================================================================
       SCROLLBAR
       =================================================================== */
    ::-webkit-scrollbar {{
        width: 12px;
        height: 12px;
    }}
    
    ::-webkit-scrollbar-track {{
        background: {PRIMARY_COLORS['primary_100']};
        border-radius: 6px;
    }}
    
    ::-webkit-scrollbar-thumb {{
        background: linear-gradient(180deg, {PRIMARY_COLORS['primary_500']} 0%, {PRIMARY_COLORS['primary_600']} 100%);
        border-radius: 6px;
        border: 2px solid {PRIMARY_COLORS['primary_100']};
    }}
    
    ::-webkit-scrollbar-thumb:hover {{
        background: linear-gradient(180deg, {ACCENT_COLORS['accent_dark']} 0%, {ACCENT_COLORS['accent_main']} 100%);
    }}
    
    /* ===================================================================
       LOADING & SPINNERS
       =================================================================== */
    .stSpinner > div {{
        border-top-color: {ACCENT_COLORS['accent_main']} !important;
    }}
    
    /* ===================================================================
       ANIMATIONS
       =================================================================== */
    @keyframes fadeInUp {{
        from {{
            opacity: 0;
            transform: translateY(30px);
        }}
        to {{
            opacity: 1;
            transform: translateY(0);
        }}
    }}
    
    @keyframes slideInRight {{
        from {{
            opacity: 0;
            transform: translateX(-30px);
        }}
        to {{
            opacity: 1;
            transform: translateX(0);
        }}
    }}
    
    .main > div {{
        animation: fadeInUp 0.6s cubic-bezier(0.4, 0, 0.2, 1);
    }}
    
    /* ===================================================================
       RESPONSIVE DESIGN
       =================================================================== */
    @media (max-width: 768px) {{
        .block-container {{
            padding: {SPACING['md']} !important;
        }}
        
       h1 {{ font-size: 28px !important; }}
        h2 {{ font-size: 22px !important; }}
        h3 {{ font-size: 18px !important; }}
        
        [data-testid="stMetricValue"] {{
            font-size: 32px !important;
        }}
        
        .stButton > button {{
            padding: 10px 24px;
            font-size: 14px;
        }}
    }}
    
    /* ===================================================================
       ACCESSIBILITY
       =================================================================== */
    *:focus {{
        outline: 3px solid {ACCENT_COLORS['accent_main']};
        outline-offset: 2px;
    }}
    
    button:focus, a:focus {{
        outline: 3px solid {ACCENT_COLORS['accent_main']};
        outline-offset: 2px;
    }}
    
    /* ===================================================================
       PRINT STYLES
       =================================================================== */
    @media print {{
        .main {{
            background: white !important;
        }}
        
        [data-testid="stSidebar"] {{
            display: none !important;
        }}
        
        .dashboard-card {{
            break-inside: avoid;
        }}
    }}
    
    </style>
    """
    
    st.markdown(css, unsafe_allow_html=True)


# ============================================================================
# REUSABLE COMPONENTS
# ============================================================================

def create_page_header(title: str, subtitle: str = None, icon: str = "📊"):
    """Create professional page header with gradient background."""
    
    header_html = f"""
    <div style='
        background: linear-gradient(135deg, #0e7490 0%, #06b6d4 100%);
        padding: 32px 40px;
        border-radius: 16px;
        margin-bottom: 32px;
        box-shadow: 0 4px 16px rgba(6, 182, 212, 0.2);
    '>
        <h1 style='
            margin: 0 0 8px 0;
            font-size: 36px;
            font-weight: 800;
            color: #ffffff !important;
            text-shadow: none !important;
            letter-spacing: -0.5px;
        '>{title}</h1>
        {f"<p style='margin: 0; font-size: 16px; color: #ffffff; opacity: 1.0; font-weight: 500;'>{subtitle}</p>" if subtitle else ""}
    </div>
    """
    
    st.markdown(header_html, unsafe_allow_html=True)


def create_kpi_card(label: str, value: str, delta: str = None, delta_color: str = "normal", icon: str = "📈"):
    """Create professional KPI card."""
    
    delta_colors = {
        "positive": SEMANTIC_COLORS['success'],
        "negative": SEMANTIC_COLORS['error'],
        "normal": PRIMARY_COLORS['primary_500']
    }
    
    delta_icon = "▲" if delta_color == "positive" else "▼" if delta_color == "negative" else "→"
    
    card_html = f"""
    <div class='dashboard-card' style='
        background: white;
        padding: {SPACING['lg']};
        border-radius: 12px;
        border-left: 4px solid {ACCENT_COLORS['accent_main']};
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.08);
        transition: all 0.3s ease;
        min-height: 170px;
    '>
        <div style='display: flex; justify-content: space-between; align-items: flex-start;'>
            <div>
                <div style='
                    font-size: {FONT_SIZES['small']};
                    font-weight: 600;
                    color: {PRIMARY_COLORS['primary_600']};
                    text-transform: uppercase;
                    letter-spacing: 1px;
                    margin-bottom: {SPACING['sm']};
                '>{label}</div>
                <div style='
                    font-size: 42px;
                    font-weight: 800;
                    color: {PRIMARY_COLORS['primary_900']};
                    font-family: {FONTS['heading']};
                    line-height: 1;
                    margin-bottom: {SPACING['sm']};
                '>{value}</div>
                {f"<div style='font-size: 14px; color: {delta_colors[delta_color]}; font-weight: 600;'>{delta_icon} {delta}</div>" if delta else ""}
            </div>
            <div style='font-size: 36px; opacity: 0.5;'>{icon}</div>
        </div>
    </div>
    """
    
    return card_html


def create_content_card(title: str, content: str, color: str = ACCENT_COLORS['accent_main']):
    """Create content card with custom color accent."""
    
    card_html = f"""
    <div class='dashboard-card' style='border-left: 4px solid {color};'>
        <h3 style='margin-top: 0; color: {PRIMARY_COLORS['primary_900']};'>{title}</h3>
        <div style='color: {PRIMARY_COLORS['primary_700']};'>{content}</div>
    </div>
    """
    
    st.markdown(card_html, unsafe_allow_html=True)


def create_footer():
    """Create professional sticky footer."""
    
    footer_html = f"""
    <div style='
        position: fixed;
        bottom: 0;
        left: 0;
        right: 0;
        background: linear-gradient(135deg, {PRIMARY_COLORS['primary_900']} 0%, {PRIMARY_COLORS['primary_800']} 100%);
        color: white;
        padding: {SPACING['md']} {SPACING['xl']};
        font-size: 14px;
        box-shadow: 0 -4px 20px rgba(0, 0, 0, 0.15);
        z-index: 999;
        backdrop-filter: blur(10px);
    '>
        <div style='max-width: 1400px; margin: 0 auto; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: {SPACING['md']};'>
            <div>
                <strong>Global Suicide Analysis Dashboard</strong> v1.0 | 
                Built with Python & Streamlit | 
                Last Updated: {datetime.now().strftime('%B %Y')}
            </div>
            <div style='display: flex; gap: {SPACING['lg']};'>
                <a href='mailto:arehman.bscs23seecs@seecs.edu.pk' style='color: white; text-decoration: none;'>
                    📧 arehman.bscs23seecs@seecs.edu.pk
                </a>
                <a href='https://wa.me/923003701066' style='color: white; text-decoration: none;' target='_blank'>
                    📱 +92 300 3701066
                </a>
            </div>
        </div>
    </div>
    """
    
    st.markdown(footer_html, unsafe_allow_html=True)


def create_sidebar_logo():
    """Create sidebar logo/brand section with mental health icon."""
    
    logo_html = f"""
    <div class='sidebar-header' style='text-align: center; background: #0f172a; padding: 24px; margin: -24px -24px 32px -24px; border-bottom: 3px solid #3b82f6;'>
        <div style='font-size: 56px; margin-bottom: 12px;'>🧠</div>
        <h1 style='
            color: #f1f5f9 !important;
            margin: 0 0 8px 0 !important;
            font-size: 24px !important;
            font-weight: 800 !important;
            border: none !important;
            padding: 0 !important;
            letter-spacing: 2px;
        '>MENTAL HEALTH</h1>
        <h2 style='
            color: #f1f5f9 !important;
            margin: 0 !important;
            font-size: 16px !important;
            font-weight: 600 !important;
            border: none !important;
            padding: 0 !important;
        '>Suicide Analysis Dashboard</h2>
        <div style='color: #94a3b8; font-size: 13px; margin-top: 8px;'>
            Data-Driven Insights
        </div>
    </div>
    """
    
    st.sidebar.markdown(logo_html, unsafe_allow_html=True)


def create_section_divider(text: str = ""):
    """Create visual section divider."""
    
    divider_html = f"""
    <div style='
        margin: {SPACING['xl']} 0;
        text-align: center;
        position: relative;
    '>
        <hr style='
            border: none;
            height: 2px;
            background: linear-gradient(90deg, transparent 0%, {ACCENT_COLORS['accent_main']} 50%, transparent 100%);
        '/>
        {f"<span style='position: absolute; top: -12px; left: 50%; transform: translateX(-50%); background: {PRIMARY_COLORS['primary_50']}; padding: 0 {SPACING['md']}; color: {PRIMARY_COLORS['primary_600']}; font-weight: 600; font-size: 14px; text-transform: uppercase; letter-spacing: 1px;'>{text}</span>" if text else ""}
    </div>
    """
    
    st.markdown(divider_html, unsafe_allow_html=True)


# ============================================================================
# THEME TOGGLE (Session State)
# ============================================================================

def initialize_theme():
    """Initialize theme in session state."""
    if 'theme_mode' not in st.session_state:
        st.session_state.theme_mode = 'light'

def toggle_theme():
    """Toggle between light and dark mode."""
    st.session_state.theme_mode = 'dark' if st.session_state.theme_mode == 'light' else 'light'


# ============================================================================
# PLOTLY CHART THEME
# ============================================================================

def get_plotly_theme():
    """Return Plotly theme matching dashboard colors."""
    
    return {
        'layout': {
            'font': {'family': FONTS['body'], 'size': 14, 'color': PRIMARY_COLORS['primary_900']},
            'title': {'font': {'family': FONTS['heading'], 'size': 20, 'color': PRIMARY_COLORS['primary_900']}},
            'paper_bgcolor': 'white',
            'plot_bgcolor': PRIMARY_COLORS['primary_50'],
            'colorway': list(CHART_COLORS.values()),
            'hovermode': 'closest',
        }
    }


# ============================================================================
# SCROLLABLE CHART CONTAINER
# ============================================================================

def render_scrollable_chart(fig, height=500, chart_width=2000):
    """
    Render a Plotly chart in a horizontally scrollable container.
    Forces chart to be wide enough to show ALL data, labels, legends, and scales clearly.
    
    Args:
        fig: Plotly figure object
        height: Chart height in pixels (default: 500)
        chart_width: Fixed width of the chart in pixels (default: 2000px for full visibility)
    """
    import uuid
    
    # Generate unique ID for this chart container
    chart_id = f"chart_{uuid.uuid4().hex[:8]}"
    
    # Update figure layout to use explicit width and proper margins
    fig.update_layout(
        width=chart_width,
        height=height,
        autosize=False,  # Prevent auto-resizing
        margin=dict(r=150, l=100, t=80, b=80)  # Increase right margin for legends
    )
    
    # Inject CSS for scrollable container
    scroll_css = f"""
    <style>
    .scroll-chart-container-{chart_id} {{
        overflow-x: auto !important;
        overflow-y: hidden !important;
        width: 100% !important;
        border-radius: 8px;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.08);
        background: white;
        padding: 16px;
        margin-bottom: 24px;
        position: relative;
    }}
    
    /* Ensure the plotly chart doesn't shrink */
    .scroll-chart-container-{chart_id} .plotly {{
        width: {chart_width}px !important;
        min-width: {chart_width}px !important;
    }}
    
    .scroll-chart-container-{chart_id} .js-plotly-plot {{
        width: {chart_width}px !important;
        min-width: {chart_width}px !important;
    }}
    
    /* Custom scrollbar for chart containers */
    .scroll-chart-container-{chart_id}::-webkit-scrollbar {{
        height: 14px;
    }}
    
    .scroll-chart-container-{chart_id}::-webkit-scrollbar-track {{
        background: {PRIMARY_COLORS['primary_100']};
        border-radius: 7px;
        margin: 0 12px;
    }}
    
    .scroll-chart-container-{chart_id}::-webkit-scrollbar-thumb {{
        background: linear-gradient(90deg, {ACCENT_COLORS['accent_dark']}, {ACCENT_COLORS['accent_main']});
        border-radius: 7px;
        border: 3px solid {PRIMARY_COLORS['primary_100']};
    }}
    
    .scroll-chart-container-{chart_id}::-webkit-scrollbar-thumb:hover {{
        background: {ACCENT_COLORS['accent_dark']};
        cursor: pointer;
    }}
    
    /* Ensure inner content doesn't shrink */
    .scroll-chart-container-{chart_id} > div {{
        width: {chart_width}px !important;
        min-width: {chart_width}px !important;
        display: block !important;
    }}
    </style>
    """
    
    st.markdown(scroll_css, unsafe_allow_html=True)
    
    # Create the scrollable container
    st.markdown(f'<div class="scroll-chart-container-{chart_id}">', unsafe_allow_html=True)
    
    # Render the chart WITHOUT use_container_width to preserve the fixed width
    st.plotly_chart(fig, use_container_width=False, config={'displayModeBar': True, 'displaylogo': False})
    
    # Close the container div
    st.markdown('</div>', unsafe_allow_html=True)
