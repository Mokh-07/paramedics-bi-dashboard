
import streamlit as st
import plotly.graph_objects as go
from datetime import datetime
from src.domain.models import DashboardData
from src.ui.components.widgets import Widgets

def render_dashboard(data: DashboardData):
    """Renders the main dashboard page."""
    Widgets.header("📊 Dashboard", f"Vue d'ensemble • {datetime.now().strftime('%d %B %Y')}")

    # Row 1: Key Metrics
    c1, c2, c3, c4 = st.columns(4)
    
    with c1:
        status = "critical" if data.kpis.dso_global > 45 else "success" # Basic logic for demo
        Widgets.kpi_card(
            label="📅 DSO",
            value=f"{data.kpis.dso_global:.0f}<span style='font-size:1.2rem;'> jours</span>",
            sub="🎯 Benchmark: 45j",
            status="critical" # Hardcoded in original as critical
        )
    with c2:
        Widgets.kpi_card(
            label="💰 Recouvrement",
            value=f"{data.kpis.recovery_rate:.1f}%",
            sub="🎯 Benchmark: >90%",
            status="critical"
        )
    with c3:
        Widgets.kpi_card(
            label="⚠️ Créances >90j",
            value=f"{data.kpis.risk_receivables_pct:.1f}%",
            sub="🎯 Benchmark: <10%",
            status="critical"
        )
    with c4:
        Widgets.kpi_card(
            label="👥 Concentration",
            value=f"{data.kpis.concentration_top10:.1f}%",
            sub="🎯 Benchmark: <50%",
            status="success"
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # Row 2: Secondary Metrics
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        Widgets.kpi_card("💵 Chiffre d'Affaires", f"{data.kpis.total_revenue:,.0f}", "LYD", font_size="2rem")
    with c2:
        Widgets.kpi_card("📋 Créances", f"{data.kpis.total_receivables:,.0f}", "LYD", font_size="2rem")
    with c3:
        Widgets.kpi_card("👤 Clients", f"{data.kpis.client_count}", "actifs", font_size="2rem")
    with c4:
        Widgets.kpi_card("💱 Devises", f"{data.kpis.currency_exposure:.1f}%", "Risque minimal", status="success", font_size="2rem")

    Widgets.section_title("📈 Analyse")

    # Row 3: Charts
    c1, c2 = st.columns(2)
    with c1:
        # Aging Balance Chart
        labels = [entry.label for entry in data.aging_balance]
        values = [entry.amount for entry in data.aging_balance]
        
        fig = go.Figure(
            data=[
                go.Pie(
                    labels=labels,
                    values=values,
                    hole=0.5,
                    marker_colors=["#22c55e", "#f59e0b", "#f97316", "#ef4444"],
                    textinfo="percent+label",
                )
            ]
        )
        fig.update_layout(title="Balance Âgée", font_family="Inter", showlegend=False, height=400, margin=dict(t=50, b=20, l=20, r=20))
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        # Top 5 Clients Chart
        top5 = data.top_clients[:5]
        codes = [f"Client {c.code}" for c in top5]
        revenues = [c.revenue for c in top5]
        
        fig = go.Figure(
            data=[
                go.Bar(
                    x=codes,
                    y=revenues,
                    marker_color=["#35117F", "#5B2D9E", "#7c3aed", "#8b5cf6", "#a78bfa"],
                    text=[f"{x:,.0f}" for x in revenues],
                    textposition="outside",
                )
            ]
        )
        fig.update_layout(title="Top 5 Clients", font_family="Inter", height=400, margin=dict(t=50, b=20, l=20, r=20), yaxis_title="CA (LYD)")
        st.plotly_chart(fig, use_container_width=True)

    # Critical Alert
    Widgets.alert(
        message=f"<strong>Alerte Critique</strong><br>DSO de {data.kpis.dso_global:.0f} jours = {data.kpis.dso_global/45:.1f}x le benchmark",
        level="danger",
        icon="🚨"
    )
