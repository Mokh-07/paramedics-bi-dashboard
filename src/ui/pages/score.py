
import streamlit as st
import plotly.graph_objects as go
from src.domain.models import DashboardData
from src.domain.services import ScoreService
from src.ui.components.widgets import Widgets

def render_score(data: DashboardData):
    """Renders the health score page."""
    Widgets.header("🎯 Score de Santé", "Évaluation globale de la santé financière")

    score, details = ScoreService.calculate_score(data.kpis)
    
    # Determine Style
    if score < 40:
        sclass, badge_class, badge_txt = "critical", "badge-critical", "🔴 CRITIQUE"
        color_range = "#fee2e2"
    elif score < 60:
        sclass, badge_class, badge_txt = "", "badge-warning", "🟡 ATTENTION"
        color_range = "#fef3c7"
    else:
        sclass, badge_class, badge_txt = "good", "badge-success", "🟢 BON"
        color_range = "#dcfce7"

    # Score Card & Gauge
    c1, c2 = st.columns([1, 1])
    with c1:
        st.markdown(
            f"""<div class="score-card">
                <div style="color:#64748b; font-size:1rem; font-weight:600; text-transform:uppercase; letter-spacing:2px;">Santé Financière</div>
                <div class="score-big {sclass}">{score:.0f}</div>
                <div style="font-size:2rem; color:#94a3b8;">/100</div>
                <div class="score-badge {badge_class}">{badge_txt}</div>
            </div>""",
            unsafe_allow_html=True,
        )

    with c2:
        fig = go.Figure(
            go.Indicator(
                mode="gauge+number",
                value=score,
                domain={"x": [0, 1], "y": [0, 1]},
                gauge={
                    "axis": {"range": [0, 100], "tickwidth": 2},
                    "bar": {"color": "#35117F"},
                    "bgcolor": "white",
                    "borderwidth": 2,
                    "bordercolor": "#e2e8f0",
                    "steps": [
                        {"range": [0, 40], "color": "#fee2e2"},
                        {"range": [40, 60], "color": "#fef3c7"},
                        {"range": [60, 100], "color": "#dcfce7"},
                    ],
                    "threshold": {"line": {"color": "#1e293b", "width": 4}, "thickness": 0.8, "value": score},
                },
            )
        )
        fig.update_layout(font_family="Inter", height=350, margin=dict(t=20, b=20, l=40, r=40))
        st.plotly_chart(fig, use_container_width=True)

    Widgets.section_title("📊 Détail par Indicateur")

    cols = st.columns(5)
    for i, detail in enumerate(details):
        pct = detail.percentage
        color = "#ef4444" if pct < 40 else "#f59e0b" if pct < 70 else "#22c55e"
        with cols[i]:
            st.markdown(
                f"""<div class="kpi-pro" style="text-align:center; border-top-color:{color};">
                    <div class="kpi-pro-label">{detail.name}</div>
                    <div class="kpi-pro-value" style="color:{color};">{detail.points:.0f}</div>
                    <div class="kpi-pro-sub">/{detail.max_points} pts</div>
                </div>""",
                unsafe_allow_html=True,
            )

    Widgets.section_title("📈 Radar Performance")
    
    categories = [d.name for d in details]
    values = [d.percentage for d in details]
    
    # Close the loop
    if values:
        values.append(values[0])
        categories.append(categories[0])

    fig = go.Figure(
        data=go.Scatterpolar(
            r=values,
            theta=categories,
            fill="toself",
            fillcolor="rgba(53, 17, 127, 0.2)",
            line=dict(color="#35117F", width=3),
        )
    )
    fig.update_layout(polar=dict(radialaxis=dict(visible=True, range=[0, 100]), bgcolor="white"), font_family="Inter", height=450, margin=dict(t=40, b=40, l=80, r=80))
    st.plotly_chart(fig, use_container_width=True)
