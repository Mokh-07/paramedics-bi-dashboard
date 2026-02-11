
import streamlit as st
import plotly.graph_objects as go
from src.domain.models import DashboardData
from src.domain.services import ScoreService, SimulationService
from src.ui.components.widgets import Widgets

def render_simulation(data: DashboardData):
    """Renders the what-if simulation page."""
    Widgets.header("🔮 Simulation What-If", "Modélisez l'impact de vos actions")

    # This assumes we have this info. If not, defaults to 0.
    aging_90 = next((e for e in data.aging_balance if ">90" in e.label), None)
    m90 = aging_90.amount if aging_90 else 0.0
    
    cur_dso = data.kpis.dso_global
    old_score, _ = ScoreService.calculate_score(data.kpis)

    st.markdown('<div class="sim-card">', unsafe_allow_html=True)
    st.markdown("### 💡 Scénario: Récupération des créances >90 jours")
    pct = st.slider(
        label="Taux de récupération",
        min_value=0,
        max_value=100,
        value=50,
        step=5,
        format="%d%%",
    )
    st.markdown("</div>", unsafe_allow_html=True)

    cash, new_dso, new_score, _ = SimulationService.simulate_recovery(data, pct)

    Widgets.section_title("📊 Résultats")

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        Widgets.kpi_card("💰 Cash Récupéré", f"{cash:,.0f} <span style='font-size:1rem'>LYD</span>", "", status="success")
    with c2:
        decrease = cur_dso - new_dso
        Widgets.kpi_card("📅 Nouveau DSO", f"{new_dso:.0f}<span style='font-size:1rem;'>j</span>", f"↓ {decrease:.0f} jours", status="success")
    with c3:
        increase = new_score - old_score
        Widgets.kpi_card("🎯 Nouveau Score", f"{new_score:.0f}", f"↑ +{increase:.0f} pts", status="success")
    with c4:
        delta_pct = ((new_score - old_score) / old_score * 100) if old_score > 0 else 0
        Widgets.kpi_card("📈 Amélioration", f"+{delta_pct:.0f}%", "Performance", status="success")

    Widgets.section_title("📈 Analyse Comparative")

    c1, c2 = st.columns(2)
    with c1:
        fig = go.Figure()
        fig.add_trace(go.Bar(name="Avant", x=["DSO", "Score"], y=[cur_dso, old_score], marker_color="#ef4444"))
        fig.add_trace(go.Bar(name="Après", x=["DSO", "Score"], y=[new_dso, new_score], marker_color="#22c55e"))
        fig.update_layout(title="Comparaison Avant/Après", barmode="group", font_family="Inter", height=400, legend=dict(orientation="h", yanchor="bottom", y=1.02))
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        months = ["Actuel", "M+1", "M+2", "M+3", "M+4", "M+5", "M+6"]
        baseline = [cur_dso] * 7
        optimistic = [cur_dso - (cur_dso - new_dso) * i / 6 for i in range(7)]
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=months, y=baseline, mode="lines+markers", name="Sans action", line=dict(color="#ef4444", width=3, dash="dot")))
        fig.add_trace(go.Scatter(x=months, y=optimistic, mode="lines+markers", name="Avec action", line=dict(color="#22c55e", width=3)))
        fig.add_hline(y=45, line_dash="dash", line_color="#64748b", annotation_text="Benchmark")
        fig.update_layout(title="Projection DSO sur 6 mois", font_family="Inter", height=400, yaxis_title="DSO (jours)", legend=dict(orientation="h", yanchor="bottom", y=1.02))
        st.plotly_chart(fig, use_container_width=True)

    if pct >= 50:
        Widgets.alert(
            f"<strong>Excellent Scénario!</strong><br>Récupération de {cash:,.0f} LYD et amélioration du score de +{new_score - old_score:.0f} points.",
            level="success",
            icon="✅"
        )
