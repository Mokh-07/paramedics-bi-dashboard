
from dataclasses import dataclass, field
from typing import Dict, List, Optional

@dataclass
class AgingEntry:
    """Represents an aging bucket for receivables."""
    label: str  # tranche
    amount: float # montant
    percentage: float # pct

@dataclass
class Client:
    """Represents a customer with their code and total revenue."""
    code: int
    revenue: float # ca_total

@dataclass
class KPIData:
    """Core Key Performance Indicators for the business."""
    dso_global: float = 202.0
    recovery_rate: float = 64.1  # taux_recouvrement
    risk_receivables_pct: float = 70.1 # creances_risque_pct
    concentration_top10: float = 39.8
    currency_exposure: float = 1.6 # exposition_devises
    total_revenue: float = 15873823.0 # ca_total
    total_receivables: float = 5944824.0 # creances_totales
    client_count: int = 1059 # nb_clients

    @property
    def formatted_revenue(self) -> str:
        return f"{self.total_revenue:,.0f}"

@dataclass
class DashboardData:
    """Container for all dashboard data."""
    kpis: KPIData
    aging_balance: List[AgingEntry]
    top_clients: List[Client]
    is_demo_mode: bool = False

@dataclass
class ScoreDetail:
    """Detail for a single score component."""
    name: str
    points: float
    max_points: float

    @property
    def percentage(self) -> float:
        return (self.points / self.max_points) * 100 if self.max_points > 0 else 0
