
import time
from typing import Optional
import streamlit as st
from groq import Groq
from src.config.settings import settings
from src.domain.models import DashboardData

class LLMClient:
    """Service to interact with Groq LLM."""
    
    def __init__(self):
        self.api_key = settings.GROQ_API_KEY
        if self.api_key:
            self.client = Groq(api_key=self.api_key)
        else:
            self.client = None

    def _get_context_prompt(self, data: DashboardData) -> str:
        """Generates context string for the LLM based on current data."""
        top_client_code = data.top_clients[0].code if data.top_clients else "N/A"
        top_client_rev = data.top_clients[0].revenue if data.top_clients else 0

        return (
            f"PARAMEDICS - Distribution Pharmaceutique Libye\n"
            f"CA={data.kpis.total_revenue:,.0f} LYD | "
            f"Créances={data.kpis.total_receivables:,.0f} LYD | "
            f"Clients={data.kpis.client_count}\n"
            f"DSO: {data.kpis.dso_global:.0f}j | "
            f"Recouvrement: {data.kpis.recovery_rate:.1f}% | "
            f"Créances >90j: {data.kpis.risk_receivables_pct:.1f}%\n"
            f"TOP CLIENT: Client {top_client_code} = {top_client_rev:,.0f} LYD\n"
        )

    def is_bi_question(self, query: str) -> bool:
        """Filters relevant BI questions."""
        q = (query or "").lower()
        allowed = [
            "dso", "recouv", "créance", "creance", "aging", "balance", "client", "top client",
            "ca", "chiffre", "cash", "risque", "benchmark", "paramedics", "facture", "paiement",
            "encaisse", "concentration", "devis", "score", "santé", "sante", "simulation", "what-if",
            "rapport", "kpi", "action", "recommand", "priorit", "urgence", "analyse", "impact",
            "tresorerie", "trésorerie", "delai", "délai", "payer", "impayé", "retard",
        ]
        blocked = [
            "champions league", "ligue des champions", "football", "barcelone", "manchester",
            "messi", "ronaldo", "score final", "uefa", "match", "météo", "meteo", "weather",
        ]
        
        if any(b in q for b in blocked):
            return False
        return any(a in q for a in allowed)

    def ask_assistant(self, query: str, data: DashboardData) -> str:
        """
        Queries the LLM with context.
        """
        if not self.client:
            return "⚠️ GROQ_API_KEY non configurée. Ajoutez-la dans le fichier .env ou st.secrets."

        # Rate limiting check (using session state is tricky here if service is stateless, 
        # but we can rely on caller to handle UI state, or check here if we pass session state)
        if "last_q" in st.session_state and time.time() - st.session_state.last_q < 1.2:
            return "⏳ Patientez 1 seconde…"
        st.session_state.last_q = time.time()

        if not self.is_bi_question(query):
            return (
                "Je suis l'assistant **BI Paramedics**. Je réponds uniquement sur vos KPIs et votre contexte "
                "(DSO, recouvrement, créances, top clients, risques, actions).\n\n"
                "✅ Exemples:\n"
                "- « Analyse le DSO et propose 5 actions »\n"
                "- « Quels sont les risques principaux liés aux >90 jours ? »"
            )

        try:
            system_prompt = (
                "Tu es un assistant BI spécialisé sur PARAMEDICS. "
                "Tu dois répondre UNIQUEMENT sur les données et sujets finance/recouvrement/DSO/KPIs de Paramedics. "
                "Si l'utilisateur demande autre chose (sport, culture, etc.), refuse poliment et recentre sur BI. "
                "Réponds en français, clair, structuré, actionnable. Pas de blabla.\n\n"
                + self._get_context_prompt(data)
            )

            response = self.client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": query},
                ],
                max_tokens=900,
                temperature=0.2,
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"❌ Erreur Groq: {str(e)}"

    def translate_to_french(self, text: str) -> str:
        """Translates text to French using LLM."""
        if not self.client:
            return text
            
        try:
            response = self.client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {"role": "system", "content": "Tu es un traducteur expert. Traduis le texte suivant en français. Ne donne aucune explication, uniquement la traduction."},
                    {"role": "user", "content": text},
                ],
                max_tokens=300,
                temperature=0.0,
            )
            return response.choices[0].message.content.strip()
        except Exception:
            return text
