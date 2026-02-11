
import streamlit as st

def apply_custom_css():
    st.markdown(
        """
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');
            * { font-family: 'Inter', sans-serif; }
            .stApp { background: #f4f6f9; }

            /* ===== HEADER PRO ===== */
            .pro-header {
                background: linear-gradient(135deg, #1a0533 0%, #35117F 60%, #5B2D9E 100%);
                padding: 2.5rem 3rem;
                border-radius: 24px;
                margin-bottom: 2rem;
                color: white;
                box-shadow: 0 20px 60px rgba(26, 5, 51, 0.5);
            }
            .pro-header h1 { font-size: 2.8rem; font-weight: 900; margin: 0; letter-spacing: -2px; }
            .pro-header p { color: #E8B84A; font-size: 1.1rem; margin: 8px 0 0 0; font-weight: 500; }

            /* ===== KPI CARDS ===== */
            .kpi-pro {
                background: white;
                border-radius: 20px;
                padding: 2rem;
                box-shadow: 0 8px 32px rgba(0,0,0,0.08);
                border-top: 5px solid #35117F;
                transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
                height: 100%;
            }
            .kpi-pro:hover { transform: translateY(-8px); box-shadow: 0 20px 60px rgba(53, 17, 127, 0.2); }
            .kpi-pro.critical { border-top-color: #ef4444; }
            .kpi-pro.success { border-top-color: #22c55e; }

            .kpi-pro-label {
                font-size: 0.8rem;
                font-weight: 700;
                color: #94a3b8;
                text-transform: uppercase;
                letter-spacing: 1.5px;
                margin-bottom: 1rem;
            }
            .kpi-pro-value { font-size: 3rem; font-weight: 900; color: #1e293b; line-height: 1; }
            .kpi-pro-value.critical { color: #ef4444; }
            .kpi-pro-value.success { color: #22c55e; }
            .kpi-pro-sub { font-size: 0.85rem; color: #64748b; margin-top: 0.8rem; }

            /* ===== SECTION TITLES ===== */
            .sec-title {
                font-size: 1.5rem;
                font-weight: 800;
                color: #1e293b;
                margin: 2.2rem 0 1.2rem 0;
                display: flex;
                align-items: center;
                gap: 12px;
            }
            .sec-title::after { content: ''; flex: 1; height: 3px; background: linear-gradient(90deg, #E8B84A, transparent); border-radius: 3px; }

            /* ===== SCORE CARD ===== */
            .score-card {
                background: white;
                border-radius: 28px;
                padding: 3rem;
                text-align: center;
                box-shadow: 0 16px 64px rgba(0,0,0,0.1);
            }
            .score-big { font-size: 8rem; font-weight: 900; line-height: 1; color: #f59e0b; }
            .score-big.good { color: #22c55e; }
            .score-big.critical { color: #ef4444; }

            .score-badge {
                display: inline-flex;
                align-items: center;
                gap: 8px;
                padding: 12px 28px;
                border-radius: 100px;
                font-weight: 700;
                font-size: 1rem;
                margin-top: 1.5rem;
            }
            .badge-critical { background: #fef2f2; color: #ef4444; }
            .badge-warning { background: #fffbeb; color: #f59e0b; }
            .badge-success { background: #f0fdf4; color: #22c55e; }

            /* ===== SIM CARD + ALERTS ===== */
            .sim-card {
                background: white;
                border-radius: 20px;
                padding: 1.8rem;
                box-shadow: 0 10px 40px rgba(0,0,0,0.06);
                border: 1px solid rgba(2,6,23,0.06);
                margin-bottom: 1rem;
            }
            .alert-pro {
                display: flex;
                gap: 14px;
                align-items: flex-start;
                background: white;
                border-radius: 18px;
                padding: 16px 18px;
                box-shadow: 0 10px 40px rgba(0,0,0,0.06);
                border: 1px solid rgba(2,6,23,0.06);
                margin-top: 1.3rem;
            }
            .alert-danger { border-left: 6px solid #ef4444; }
            .alert-success { border-left: 6px solid #22c55e; }

            /* ===== CHAT PRO ===== */
            .chat-pro {
                background: white;
                border-radius: 24px;
                padding: 1.6rem;
                box-shadow: 0 8px 32px rgba(0,0,0,0.08);
                border: 1px solid rgba(2,6,23,0.06);
            }

            .chat-scroll {
                max-height: 420px;
                overflow-y: auto;
                padding-right: 10px;
                border-radius: 18px;
                background: linear-gradient(180deg, rgba(244,246,249,0.55), rgba(244,246,249,0.20));
                border: 1px solid rgba(2,6,23,0.06);
                padding: 1.1rem;
            }

            .msg-bubble-user {
                background: linear-gradient(135deg, #35117F, #5B2D9E);
                color: white;
                padding: 1.0rem 1.3rem;
                border-radius: 22px 22px 8px 22px;
                margin: 0.8rem 0 0.8rem auto;
                font-size: 1.02rem;
                line-height: 1.65;
                box-shadow: 0 4px 16px rgba(53, 17, 127, 0.22);
                max-width: 78%;
                white-space: pre-wrap;
                word-wrap: break-word;
            }

            .msg-bubble-ai {
                background: #f1f5f9;
                color: #334155;
                padding: 1.0rem 1.3rem;
                border-radius: 22px 22px 22px 8px;
                margin: 0.8rem auto 0.8rem 0;
                font-size: 1.02rem;
                line-height: 1.65;
                border-left: 4px solid #E8B84A;
                max-width: 78%;
                white-space: pre-wrap;
                word-wrap: break-word;
            }

            /* ===== INPUT ZONE ===== */
            div[data-testid="stTextArea"] textarea {
                min-height: 110px !important;
                font-size: 1.05rem !important;
                border-radius: 16px !important;
                border: 2px solid rgba(53,17,127,0.22) !important;
                padding: 14px 14px !important;
                background: #ffffff !important;
            }
            div[data-testid="stTextArea"] textarea:focus {
                border: 2px solid #35117F !important;
                box-shadow: 0 0 0 4px rgba(53,17,127,0.12) !important;
                outline: none !important;
            }

            /* ===== SIDEBAR STYLING - FIXED ===== */
            section[data-testid="stSidebar"] { 
                background: linear-gradient(180deg, #1a0533 0%, #2d1055 50%, #35117F 100%) !important; 
            }
            
            /* Force ALL text in sidebar to WHITE */
            section[data-testid="stSidebar"] * {
                color: white !important;
            }
            
            /* Radio buttons text - force white */
            section[data-testid="stSidebar"] .stRadio label,
            section[data-testid="stSidebar"] .stRadio span,
            section[data-testid="stSidebar"] .stRadio p,
            section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
            section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] span {
                color: white !important;
            }
            
            /* Radio button circles */
            section[data-testid="stSidebar"] .stRadio [role="radiogroup"] label > div:first-child {
                border-color: white !important;
            }
            
            section[data-testid="stSidebar"] hr { 
                border-color: rgba(255,255,255,0.2) !important; 
            }

            /* ===== HIDE ONLY STREAMLIT BRANDING - KEEP ALL CONTROLS ===== */
            #MainMenu { visibility: hidden; }
            footer { visibility: hidden; }
            [data-testid="stDecoration"] { display: none !important; }
            
            /* Keep toolbar visible but transparent */
            [data-testid="stToolbar"] { 
                right: 20px !important;
            }
            
            /* IMPORTANT: Keep header and sidebar toggle ALWAYS visible */
            header[data-testid="stHeader"] {
                background: transparent !important;
            }
            
            /* Sidebar collapse/expand button - ALWAYS VISIBLE */
            [data-testid="collapsedControl"] {
                display: flex !important;
                visibility: visible !important;
                opacity: 1 !important;
                z-index: 999999 !important;
                position: fixed !important;
                top: 10px !important;
                left: 10px !important;
            }
            
            [data-testid="collapsedControl"] > button {
                background-color: #35117F !important;
                color: white !important;
                border: none !important;
                border-radius: 8px !important;
                box-shadow: 0 4px 12px rgba(53, 17, 127, 0.4) !important;
                padding: 8px 12px !important;
            }
            
            [data-testid="collapsedControl"] > button:hover {
                background-color: #5B2D9E !important;
            }
            
            [data-testid="collapsedControl"] svg {
                fill: white !important;
            }
            
            /* Button inside sidebar to close */
            section[data-testid="stSidebar"] button[kind="header"] {
                background-color: rgba(255,255,255,0.1) !important;
                color: white !important;
                border: 1px solid rgba(255,255,255,0.3) !important;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )
