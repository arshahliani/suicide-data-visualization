"""
Custom CSS utility for Suicide Analysis Dashboard
Fixes all UI issues including sidebar visibility, fonts, colors, and code visibility
"""

import streamlit as st

def apply_custom_css():
    """
    Apply comprehensive custom CSS to fix all UI issues
    Call this function at the TOP of EVERY page
    """
    st.markdown("""
    <style>
    /* ========================================
       1. HIDE ANY DEBUG CODE/HTML AT TOP
       ======================================== */
    
    /* Hide code blocks that may appear */
    div[data-testid="stMarkdownContainer"] pre {
        display: none !important;
    }
    
    /* Hide stray HTML rendering - Removed aggressive rule that hides charts */
    /* .element-container:first-child div[style*="position: relative"] {
        display: none !important;
    } */
    
    /* ========================================
       2. SIDEBAR - DARK THEME WITH HIGH CONTRAST
       ======================================== */
    
    /* Sidebar background */
    section[data-testid="stSidebar"] {
        background-color: #1e293b !important;
        border-right: 2px solid #334155 !important;
    }
    
    /* All sidebar text - white/light gray */
    section[data-testid="stSidebar"] * {
        color: #f1f5f9 !important;
    }
    
    /* Sidebar navigation links */
    section[data-testid="stSidebar"] a {
        color: #f1f5f9 !important;
        font-size: 16px !important;
        font-weight: 600 !important;
        padding: 12px 16px !important;
        border-radius: 8px !important;
        transition: all 0.3s ease !important;
        display: block !important;
        margin: 4px 8px !important;
        background-color: rgba(255, 255, 255, 0.08) !important;
    }
    
    /* Sidebar link hover */
    section[data-testid="stSidebar"] a:hover {
        background-color: rgba(255, 255, 255, 0.15) !important;
        color: #ffffff !important;
        transform: translateX(4px) !important;
    }
    
    /* Active page highlight */
    section[data-testid="stSidebar"] div[data-testid="stSidebarNav"] li[aria-selected="true"] a,
    section[data-testid="stSidebar"] div[data-testid="stSidebarNav"] li.active a {
        background: linear-gradient(90deg, #3b82f6 0%, #60a5fa 100%) !important;
        color: #ffffff !important;
        font-weight: 700 !important;
        box-shadow: 0 4px 16px rgba(59, 130, 246, 0.4) !important;
    }
    
    /* Sidebar headers */
    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3 {
        color: #f1f5f9 !important;
        font-weight: 700 !important;
        font-size: 18px !important;
        margin-top: 24px !important;
        margin-bottom: 12px !important;
        padding-bottom: 8px !important;
        border-bottom: 2px solid #475569 !important;
    }
    
    /* Sidebar labels (for filters) */
    section[data-testid="stSidebar"] label {
        color: #e2e8f0 !important;
        font-weight: 600 !important;
        font-size: 14px !important;
    }
    
    /* ========================================
       3. MAIN CONTENT BACKGROUND
       ======================================== */
    
    .main .block-container {
        background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%) !important;
        padding: 2rem 3rem !important;
        max-width: 1400px !important;
    }
    
    .stApp {
        background-color: #f8fafc !important;
    }
    
    /* ========================================
       4. TYPOGRAPHY - PROFESSIONAL HIERARCHY
       ======================================== */
    
    /* Page titles (H1) */
    .main h1 {
        font-size: 36px !important;
        font-weight: 800 !important;
        color: #0f172a !important;
        margin-bottom: 16px !important;
        line-height: 1.2 !important;
        letter-spacing: -0.5px !important;
    }
    
    /* Section headers (H2) */
    .main h2 {
        font-size: 24px !important;
        font-weight: 700 !important;
        color: #1e293b !important;
        margin-top: 32px !important;
        margin-bottom: 16px !important;
    }
    
    /* Subsections (H3) */
    .main h3 {
        font-size: 20px !important;
        font-weight: 600 !important;
        color: #334155 !important;
        margin-top: 24px !important;
        margin-bottom: 12px !important;
    }
    
    /* Small headers (H4) */
    .main h4 {
        font-size: 18px !important;
        font-weight: 600 !important;
        color: #475569 !important;
    }
    
    /* Body text */
    .main p, .main li, .main span {
        font-size: 16px !important;
        line-height: 1.6 !important;
        color: #334155 !important;
    }
    
    /* ========================================
       5. CARDS & CHARTS
       ======================================== */
    
    /* Chart containers */
    div[data-testid="stPlotlyChart"] {
        background-color: white !important;
        border-radius: 12px !important;
        padding: 20px !important;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.08) !important;
        margin: 20px 0 !important;
        border: 1px solid #e2e8f0 !important;
        overflow-x: auto !important; /* Enable horizontal scroll */
        overflow-y: hidden !important; /* Disable vertical scroll on chart to prevent double scrollbars */
        display: block !important;
    }
    
    /* Metric cards */
    div[data-testid="stMetric"] {
        background-color: white !important;
        border-radius: 12px !important;
        padding: 20px !important;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.08) !important;
        border-left: 4px solid #06b6d4 !important;
    }
    
    div[data-testid="stMetricValue"] {
        font-size: 42px !important;
        font-weight: 800 !important;
        color: #0f172a !important;
    }
    
    div[data-testid="stMetricLabel"] {
        font-size: 14px !important;
        font-weight: 600 !important;
        color: #64748b !important;
        text-transform: uppercase !important;
        letter-spacing: 1px !important;
    }
    
    /* ========================================
       6. WARNING/ALERT BOXES
       ======================================== */
    
    /* Warning boxes */
    div[data-baseweb="notification"][kind="warning"] {
        background-color: #fef3c7 !important;
        border-left: 4px solid #f59e0b !important;
        border-radius: 12px !important;
        padding: 20px !important;
        margin: 24px 0 !important;
        box-shadow: 0 2px 8px rgba(245, 158, 11, 0.1) !important;
    }
    
    /* Info boxes */
    div[data-baseweb="notification"][kind="info"] {
        background-color: #dbeafe !important;
        border-left: 4px solid #3b82f6 !important;
        border-radius: 12px !important;
        padding: 20px !important;
    }
    
    /* Success boxes */
    div[data-baseweb="notification"][kind="success"] {
        background-color: #d1fae5 !important;
        border-left: 4px solid #10b981 !important;
        border-radius: 12px !important;
        padding: 20px !important;
    }
    
    /* ========================================
       7. BUTTONS
       ======================================== */
    
    .stButton button {
        background: linear-gradient(135deg, #0e7490 0%, #06b6d4 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 12px 32px !important;
        font-size: 16px !important;
        font-weight: 600 !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        box-shadow: 0 4px 12px rgba(6, 182, 212, 0.2) !important;
        text-transform: uppercase !important;
        letter-spacing: 0.5px !important;
    }
    
    .stButton button:hover {
        background: linear-gradient(135deg, #06b6d4 0%, #67e8f9 100%) !important;
        box-shadow: 0 8px 20px rgba(6, 182, 212, 0.3) !important;
        transform: translateY(-2px) !important;
    }
    
    /* ========================================
       8. TABS
       ======================================== */
    
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px !important;
        background-color: white !important;
        padding: 8px !important;
        border-radius: 12px !important;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.08) !important;
        margin-bottom: 24px !important;
    }
    
    .stTabs [data-baseweb="tab"] {
        height: 56px !important;
        padding: 16px 24px !important;
        background-color: transparent !important;
        border-radius: 8px !important;
        color: #64748b !important;
        font-size: 16px !important;
        font-weight: 600 !important;
        transition: all 0.3s ease !important;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        background-color: #f1f5f9 !important;
        color: #0f172a !important;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #0e7490 0%, #06b6d4 100%) !important;
        color: white !important;
        box-shadow: 0 4px 12px rgba(6, 182, 212, 0.2) !important;
    }
    
    /* ========================================
       9. DATA TABLES
       ======================================== */
    
    .dataframe {
        border: none !important;
        border-radius: 12px !important;
        overflow: hidden !important;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.08) !important;
    }
    
    .dataframe thead th {
        background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%) !important;
        color: white !important;
        font-weight: 700 !important;
        padding: 16px !important;
        font-size: 14px !important;
        text-transform: uppercase !important;
        letter-spacing: 0.5px !important;
        border: none !important;
    }
    
    .dataframe tbody td {
        padding: 16px !important;
        border-bottom: 1px solid #e2e8f0 !important;
        font-size: 14px !important;
    }
    
    .dataframe tbody tr:nth-child(even) {
        background-color: #f8fafc !important;
    }
    
    .dataframe tbody tr:hover {
        background-color: #cffafe !important;
        transition: background-color 0.2s ease !important;
    }
    
    /* ========================================
       10. RESPONSIVE DESIGN
       ======================================== */
    
    @media (max-width: 768px) {
        .main h1 { font-size: 28px !important; }
        .main h2 { font-size: 22px !important; }
        .main h3 { font-size: 18px !important; }
        
        .main .block-container {
            padding: 16px !important;
        }
        
        div[data-testid="stMetricValue"] {
            font-size: 32px !important;
        }
        
        .stButton button {
            padding: 10px 24px !important;
            font-size: 14px !important;
        }
    }
    
    /* ========================================
       11. SCROLLBAR STYLING
       ======================================== */
    
    ::-webkit-scrollbar {
        width: 12px !important;
        height: 12px !important;
    }
    
    ::-webkit-scrollbar-track {
        background: #f1f5f9 !important;
        border-radius: 6px !important;
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(180deg, #64748b 0%, #475569 100%) !important;
        border-radius: 6px !important;
        border: 2px solid #f1f5f9 !important;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(180deg, #0e7490 0%, #06b6d4 100%) !important;
    }
    
    /* ========================================
       12. ACCESSIBILITY
       ======================================== */
    
    *:focus {
        outline: 3px solid #06b6d4 !important;
        outline-offset: 2px !important;
    }
    
    button:focus, a:focus {
        outline: 3px solid #06b6d4 !important;
        outline-offset: 2px !important;
    }
    
    /* ========================================
       13. HIDE STREAMLIT BRANDING
       ======================================== */
    
    #MainMenu {visibility: hidden !important;}
    footer {visibility: hidden !important;}
    
    /* Hide "Deploy" button */
    .stDeployButton {display: none !important;}
    
    </style>
    """, unsafe_allow_html=True)
