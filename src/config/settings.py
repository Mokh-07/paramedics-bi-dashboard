
import os
import sys
from pathlib import Path
from dotenv import load_dotenv
import streamlit as st

# Load environment variables
load_dotenv()

class Settings:
    """Centralized configuration management."""
    
    BASE_DIR: Path = Path(__file__).parent.parent.parent
    DATA_DIR: Path = BASE_DIR / "data"
    
    # API Keys
    # Look in st.secrets first, then os.getenv
    GROQ_API_KEY: str = st.secrets.get("GROQ_API_KEY", os.getenv("GROQ_API_KEY", "")).strip()

    # Application constants
    APP_NAME: str = "Paramedics BI"
    APP_VERSION: str = "7.2.1"
    APP_ICON: str = "💊"
    
    # Benchmarks (Domain constants)
    DSO_TARGET: int = 45
    RECOVERY_RATE_TARGET: float = 90.0
    RISK_TARGET: float = 10.0
    CONCENTRATION_TARGET: float = 50.0

    @staticmethod
    def validate_python_version():
        """Ensure the application is running on Python 3.10."""
        if not (sys.version_info.major == 3 and sys.version_info.minor == 10):
            st.set_page_config(page_title=Settings.APP_NAME, page_icon=Settings.APP_ICON, layout="wide")
            st.error(
                f"❌ Ce projet doit être lancé avec Python 3.10.\n\n"
                f"Version détectée: {sys.version.split()[0]}\n\n"
                f"✅ Lance avec:\n"
                f"python -m streamlit run src/ui/main.py"
            )
            st.stop()

settings = Settings()
