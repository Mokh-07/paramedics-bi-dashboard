
import streamlit as st
from datetime import datetime
from src.domain.models import DashboardData
from src.domain.services import ScoreService, ReportService
from src.ui.components.widgets import Widgets

def render_export(data: DashboardData):
    """Renders the export/report page."""
    Widgets.header("📥 Export Rapport", "Téléchargez votre rapport Business Intelligence")

    score, _ = ScoreService.calculate_score(data.kpis)
    report_txt = ReportService.generate_summary_report(data)

    c1, c2 = st.columns([2, 1])
    with c1:
        st.markdown(
            """<div class="sim-card"><h3 style="color:#1e293b; margin-bottom:1.2rem;">📄 Contenu du Rapport</h3>
            <div style="display:grid; gap:12px;">
              <div style="display:flex; align-items:center; gap:12px; padding:12px; background:#f8fafc; border-radius:12px;"><span style="font-size:1.5rem;">🎯</span><span>Score de santé globale</span></div>
              <div style="display:flex; align-items:center; gap:12px; padding:12px; background:#f8fafc; border-radius:12px;"><span style="font-size:1.5rem;">📊</span><span>Tous les KPIs</span></div>
              <div style="display:flex; align-items:center; gap:12px; padding:12px; background:#f8fafc; border-radius:12px;"><span style="font-size:1.5rem;">📈</span><span>Balance âgée</span></div>
              <div style="display:flex; align-items:center; gap:12px; padding:12px; background:#f8fafc; border-radius:12px;"><span style="font-size:1.5rem;">👥</span><span>Top clients</span></div>
            </div></div>""",
            unsafe_allow_html=True,
        )
        with st.expander("👀 Aperçu du rapport", expanded=True):
            st.code(report_txt, language="text")

    with c2:
        sclass = "critical" if score < 40 else "" if score < 60 else "good"
        st.markdown(
            f"""<div class="score-card">
                <div style="color:#64748b; font-size:0.9rem;">Score Actuel</div>
                <div class="score-big {sclass}" style="font-size:5rem;">{score:.0f}</div>
                <div style="color:#94a3b8; font-size:1.2rem;">/100</div>
            </div>""",
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)
    colp1, colp2 = st.columns([1, 1])
    with colp1:
        st.download_button(
            label="📥 TÉLÉCHARGER LE RAPPORT",
            data=report_txt,
            file_name=f"Paramedics_Rapport_{datetime.now().strftime('%Y%m%d')}.txt",
            mime="text/plain",
            use_container_width=True,
        )
    with colp2:
        st.download_button(
            label="📄 Télécharger l'aperçu (copie)",
            data=report_txt,
            file_name=f"Paramedics_Rapport_APERCU_{datetime.now().strftime('%Y%m%d')}.txt",
            mime="text/plain",
            use_container_width=True,
        )
