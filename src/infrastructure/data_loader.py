
import pandas as pd
from typing import Tuple
from pathlib import Path
from src.config.settings import Settings
from src.domain.models import KPIData, AgingEntry, Client, DashboardData

class DataLoader:
    """Service to load data from CSV files or provide mock data."""
    
    @staticmethod
    def load_dashboard_data() -> DashboardData:
        """
        Loads all necessary data for the dashboard.
        Returns a DashboardData object.
        """
        data_path = Settings.DATA_DIR / "outputs" / "sprint02"
        found = True

        try:
            if not data_path.exists():
                raise FileNotFoundError()

            kdf = pd.read_csv(data_path / "kpis_sprint02.csv")
            # Convert DF to Dict safely
            kpis_dict = dict(zip(kdf["kpi"], kdf["valeur"]))

            aging_df = pd.read_csv(data_path / "aging_detail.csv")
            clients_df = pd.read_csv(data_path / "top_clients.csv")

            # Map to Domain Objects
            kpi_data = KPIData(
                dso_global=kpis_dict.get("dso_global", 202.0),
                recovery_rate=kpis_dict.get("taux_recouvrement", 64.1),
                risk_receivables_pct=kpis_dict.get("creances_risque_pct", 70.1),
                concentration_top10=kpis_dict.get("concentration_top10", 39.8),
                currency_exposure=kpis_dict.get("exposition_devises", 1.6),
                total_revenue=kpis_dict.get("ca_total", 15873823.0),
                total_receivables=kpis_dict.get("creances_totales", 5944824.0),
                client_count=int(kpis_dict.get("nb_clients", 1059)),
            )

            aging_list = [
                AgingEntry(label=row["tranche"], amount=row["montant"], percentage=row["pct"])
                for _, row in aging_df.iterrows()
            ]

            clients_list = [
                Client(code=int(row["customer_code"]), revenue=row["ca_total"])
                for _, row in clients_df.iterrows()
            ]

        except Exception:
            found = False
            # Fallback / Mock Data
            kpi_data = KPIData(
                dso_global=202.0,
                recovery_rate=64.1,
                risk_receivables_pct=70.1,
                concentration_top10=39.8,
                currency_exposure=1.6,
                total_revenue=15873823.0,
                total_receivables=5944824.0,
                client_count=1059
            )
            
            aging_list = [
                AgingEntry("0-30 jours", 1782447, 30.0),
                AgingEntry("31-60 jours", 1426758, 24.0),
                AgingEntry("61-90 jours", 1485206, 25.0),
                AgingEntry(">90 jours", 1250413, 21.0),
            ]

            clients_list = [
                Client(38, 1743126), Client(176, 1293898), Client(149, 879406),
                Client(259, 770115), Client(232, 632188), Client(105, 521450),
                Client(88, 498230), Client(201, 445120), Client(156, 398560),
                Client(77, 356890)
            ]

        return DashboardData(
            kpis=kpi_data,
            aging_balance=aging_list,
            top_clients=clients_list,
            is_demo_mode=not found
        )
