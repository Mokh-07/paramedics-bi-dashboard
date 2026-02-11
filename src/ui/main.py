
import streamlit as st
from src.config.settings import settings
from src.ui.components.styles import apply_custom_css
from src.ui.components.widgets import Widgets
from src.infrastructure.data_loader import DataLoader
from src.infrastructure.llm_client import LLMClient
from src.ui.pages.dashboard import render_dashboard
from src.ui.pages.score import render_score
from src.ui.pages.simulation import render_simulation
from src.ui.pages.chat import render_chat
from src.ui.pages.export import render_export

def main():
    # 1. Validation & Config
    settings.validate_python_version()
    st.set_page_config(
        page_title=settings.APP_NAME,
        page_icon=settings.APP_ICON,
        layout="wide",
        initial_sidebar_state="expanded",
    )

    # 2. Styles
    apply_custom_css()

    # 3. Data Loading
    @st.cache_data
    def get_data():
        return DataLoader.load_dashboard_data()

    @st.cache_resource
    def get_llm():
        return LLMClient()

    data = get_data()
    llm_client = get_llm()

    if data.is_demo_mode:
        Widgets.alert("⚠️ Mode Démo : Données réelles non trouvées.", level="warning")

    # 4. Navigation
    page = Widgets.sidebar()

    # 5. Routing
    if page == "🏠 Dashboard":
        render_dashboard(data)
    elif page == "🎯 Score Santé":
        render_score(data)
    elif page == "🔮 Simulation":
        render_simulation(data)
    elif page == "💬 Chat IA":
        render_chat(data, llm_client)
    elif page == "📥 Export":
        render_export(data)
    
    # 6. Footer
    Widgets.footer()

if __name__ == "__main__":
    main()
