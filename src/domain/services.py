
from typing import List, Tuple
from datetime import datetime
from src.domain.models import KPIData, ScoreDetail, DashboardData
from src.config.settings import Settings

class ScoreService:
    """Service responsible for calculating the financial health score."""

    @staticmethod
    def calculate_score(kpis: KPIData) -> Tuple[float, List[ScoreDetail]]:
        """
        Calculates the overall score based on weighed KPI components.
        Returns:
            Tuple[float, List[ScoreDetail]]: Total score (0-100) and breakdown by component.
        """
        score = 0.0
        details = []

        # 1. DSO (25 pts)
        # Target: 45 days. Max points if <= 45. Linear penalty above 45.
        dso_points = max(0, 25 - (kpis.dso_global - Settings.DSO_TARGET) / 8) if kpis.dso_global > Settings.DSO_TARGET else 25
        score += dso_points
        details.append(ScoreDetail("DSO", dso_points, 25))

        # 2. Recovery Rate (25 pts)
        # Target: Usually higher is better. Logic: min(25, rate/4) -> 100% -> 25pts
        rec_points = min(25, kpis.recovery_rate / 4)
        score += rec_points
        details.append(ScoreDetail("Recouvrement", rec_points, 25))

        # 3. Risk Receivables >90j (25 pts)
        # Target: Lower is better. Logic: max(0, 25 - risk/3). 75% risk -> 0 pts.
        risk_points = max(0, 25 - kpis.risk_receivables_pct / 3)
        score += risk_points
        details.append(ScoreDetail("Créances >90j", risk_points, 25))

        # 4. Concentration (15 pts)
        # Target: <= 50%. Logic: 15 pts if <=50, else decay.
        conc_points = 15 if kpis.concentration_top10 <= Settings.CONCENTRATION_TARGET else max(0, 15 - (kpis.concentration_top10 - Settings.CONCENTRATION_TARGET) / 5)
        score += conc_points
        details.append(ScoreDetail("Concentration", conc_points, 15))

        # 5. Currency Exposure (10 pts)
        # Target: <= 10%. Logic: 10 pts if <=10, else decay.
        expo_points = 10 if kpis.currency_exposure <= 10 else max(0, 10 - kpis.currency_exposure / 2)
        score += expo_points
        details.append(ScoreDetail("Devises", expo_points, 10))

        return min(100, max(0, score)), details

class SimulationService:
    """Service for running what-if simulations."""

    @staticmethod
    def simulate_recovery(current_data: DashboardData, recovery_rate_pct: float) -> Tuple[float, float, float, float]:
        """
        Simulates the impact of recovering a percentage of >90 days receivables.
        
        Args:
            current_data (DashboardData): Current state.
            recovery_rate_pct (float): Percentage of >90d receivables recovered (0-100).

        Returns:
            Tuple[float, float, float, float]: 
                - Cash recovered
                - New DSO
                - New Score
                - Old Score
        """
        # Find amount for >90 days
        aging_90 = next((entry for entry in current_data.aging_balance if ">90" in entry.label), None)
        amount_90 = aging_90.amount if aging_90 else 0.0

        cash_recovered = amount_90 * recovery_rate_pct / 100.0
        
        # Simplified DSO impact model: reducing receivables reduces DSO proportionally (heuristic)
        # original logic: new_dso = max(45, cur_dso * (1 - pct / 200))
        # Note: recovering cash reduces outstanding receivables, thus reducing DSO.
        current_dso = current_data.kpis.dso_global
        new_dso = max(Settings.DSO_TARGET, current_dso * (1 - recovery_rate_pct / 200.0))

        # New Risk %
        # original logic: risk * (1 - pct/100)
        new_risk_pct = current_data.kpis.risk_receivables_pct * (1 - recovery_rate_pct / 100.0)

        # Create new KPI object for scoring
        new_kpis = KPIData(
            dso_global=new_dso,
            recovery_rate=current_data.kpis.recovery_rate, # kept constant in original model
            risk_receivables_pct=new_risk_pct,
            concentration_top10=current_data.kpis.concentration_top10,
            currency_exposure=current_data.kpis.currency_exposure,
            total_revenue=current_data.kpis.total_revenue,
            total_receivables=current_data.kpis.total_receivables - cash_recovered, # Logic addition: receivables decrease
            client_count=current_data.kpis.client_count
        )

        old_score, _ = ScoreService.calculate_score(current_data.kpis)
        new_score, _ = ScoreService.calculate_score(new_kpis)

        return cash_recovered, new_dso, new_score, old_score

class ReportService:
    """Service for generating text reports."""

    @staticmethod
    def generate_summary_report(data: DashboardData) -> str:
        score, _ = ScoreService.calculate_score(data.kpis)
        return f"""PARAMEDICS BI - RAPPORT {datetime.now().strftime("%d/%m/%Y")}
SCORE: {score:.0f}/100
DSO: {data.kpis.dso_global:.0f}j | Recouvrement: {data.kpis.recovery_rate:.1f}%
CA: {data.kpis.total_revenue:,.0f} LYD | Créances: {data.kpis.total_receivables:,.0f} LYD
"""
