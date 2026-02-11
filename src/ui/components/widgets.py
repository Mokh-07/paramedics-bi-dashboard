
import streamlit as st
import plotly.graph_objects as go
from datetime import datetime
from src.domain.models import KPIData

class Widgets:
    """Reusable UI components."""

    @staticmethod
    def header(title: str, subtitle: str = ""):
        """Parameters BI standard header."""
        date_str = datetime.now().strftime("%d %B %Y")
        st.markdown(
            f"""<div class="pro-header"><h1>{title}</h1><p>{subtitle or date_str}</p></div>""",
            unsafe_allow_html=True,
        )

    @staticmethod
    def kpi_card(label: str, value: str, sub: str, status: str = "neutral", font_size: str = "3rem"):
        """Displays a KPI card."""
        css_class = "kpi-pro"
        val_class = "kpi-pro-value"
        
        if status == "critical":
            css_class += " critical"
            val_class += " critical"
        elif status == "success":
            css_class += " success"
            val_class += " success"

        st.markdown(
            f"""<div class="{css_class}">
                <div class="kpi-pro-label">{label}</div>
                <div class="{val_class}" style="font-size:{font_size};">{value}</div>
                <div class="kpi-pro-sub">{sub}</div>
            </div>""",
            unsafe_allow_html=True,
        )

    @staticmethod
    def alert(message: str, level: str = "info", icon: str = "ℹ️"):
        """Displays a styled alert."""
        css_class = "alert-pro"
        if level == "danger":
            css_class += " alert-danger"
        elif level == "success":
            css_class += " alert-success"
            
        st.markdown(
            f"""<div class="{css_class}">
                <span style="font-size:2rem;">{icon}</span>
                <div>{message}</div>
            </div>""",
            unsafe_allow_html=True,
        )

    @staticmethod
    def section_title(title: str):
        st.markdown(f'<div class="sec-title">{title}</div>', unsafe_allow_html=True)

    @staticmethod
    def sidebar():
        with st.sidebar:
            st.markdown(
                """<div style="text-align:center; padding:2rem 0;">
                    <div style="font-size:2.5rem; font-weight:900;">💊</div>
                    <div style="font-size:1.8rem; font-weight:800; margin-top:8px; color:white !important;">Paramedics BI</div>
                    <div style="color:#E8B84A !important; font-size:0.9rem; margin-top:4px;">Dashboard Intelligent</div>
                </div>""",
                unsafe_allow_html=True,
            )
            st.divider()
            
            page = st.radio(
                label="Navigation",
                options=["🏠 Dashboard", "🎯 Score Santé", "🔮 Simulation", "💬 Chat IA", "📥 Export"],
                index=0,
                label_visibility="hidden",
            )
            return page

    @staticmethod
    def footer():
        st.markdown(
            """<div style="text-align:center; padding:3rem 0 1rem 0; color:#94a3b8; font-size:0.85rem;">
            <hr style="border:none; border-top:1px solid #e2e8f0; margin-bottom:2rem;">
            💊 <strong>Paramedics BI</strong> | My Partner Information Systems
            </div>""",
            unsafe_allow_html=True,
        )
