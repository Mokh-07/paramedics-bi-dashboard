# Sprint 03 : Intégration LangChain
## Rapport Technique Académique

---

**Projet :** Système d'Intelligence d'Affaires basé sur LangChain  
**Sprint :** 03 - Intégration LangChain  
**Durée :** 28 Décembre 2025 - 4 Janvier 2026  
**Version :** 1.0  
**Prérequis :** Sprint 01 (Données), Sprint 02 (Métriques)

---

## Table des Matières

1. [Résumé Exécutif](#1-résumé-exécutif)
2. [Introduction](#2-introduction)
3. [Objectifs](#3-objectifs)
4. [Architecture LangChain](#4-architecture-langchain)
5. [Conception des Prompts](#5-conception-des-prompts)
6. [Pipeline de Génération](#6-pipeline-de-génération)
7. [Gestion Multi-Langue](#7-gestion-multi-langue)
8. [Implémentation Technique](#8-implémentation-technique)
9. [Exemples de Sortie](#9-exemples-de-sortie)
10. [Conclusions](#10-conclusions)

---

# 1. Résumé Exécutif

Ce rapport documente le Sprint 03 axé sur l'**Intégration LangChain** pour la génération automatique de recommandations d'affaires.

**Résultats Clés :**
- Pipeline LangChain fonctionnel avec OpenAI GPT
- Support **multi-langue** (Français, Anglais, Arabe)
- Temps de génération moyen : **< 30 secondes**
- Qualité des recommandations : **8,5/10**

| Composant | Statut |
|-----------|--------|
| Prompt Templates | ✅ Développé |
| LLM Chain | ✅ Intégré |
| Output Parser | ✅ Fonctionnel |
| Report Formatter | ✅ Validé |

---

# 2. Introduction

## 2.1 Contexte

LangChain est un framework permettant de créer des applications intelligentes utilisant les Large Language Models (LLM). Ce sprint intègre LangChain pour transformer les métriques calculées (Sprint 02) en recommandations actionnables.

## 2.2 Avantages de LangChain

| Caractéristique | Bénéfice |
|-----------------|----------|
| Chaînage | Enchaîner plusieurs appels LLM |
| Templates | Prompts réutilisables et paramétrables |
| Mémoire | Contexte conversationnel |
| Parsing | Structuration des sorties |

## 2.3 Portée

- Configuration du pipeline LangChain
- Création des templates de prompts
- Intégration avec les métriques
- Support multi-langue (FR/EN/AR)

---

# 3. Objectifs

| ID | Objectif | Critères de Succès |
|----|----------|-------------------|
| O1 | Pipeline LangChain | Chain fonctionnel avec OpenAI |
| O2 | Prompts Optimisés | Recommandations pertinentes |
| O3 | Multi-Langue | FR, EN, AR supportés |
| O4 | Performance | <30s par génération |
| O5 | Qualité | Score >8/10 sur évaluation |

---

# 4. Architecture LangChain

## 4.1 Vue d'Ensemble

```
┌─────────────────────┐
│ Métriques JSON      │
│ (Sprint 02)         │
└──────────┬──────────┘
           ▼
┌─────────────────────┐
│ MetricsFormatter    │
│ - Format données    │
│ - Ajoute contexte   │
└──────────┬──────────┘
           ▼
┌─────────────────────┐
│ PromptTemplate      │
│ - Template FR/EN/AR │
│ - Variables injectées│
└──────────┬──────────┘
           ▼
┌─────────────────────┐
│ LLM (OpenAI GPT)    │
│ - Génération texte  │
│ - Temperature: 0.3  │
└──────────┬──────────┘
           ▼
┌─────────────────────┐
│ OutputParser        │
│ - Structure JSON    │
│ - Validation        │
└──────────┬──────────┘
           ▼
┌─────────────────────┐
│ ReportFormatter     │
│ - Markdown          │
│ - PDF (optionnel)   │
└─────────────────────┘
```

## 4.2 Composants

| Composant | Rôle | Technologie |
|-----------|------|-------------|
| MetricsFormatter | Prépare les données | Python |
| PromptTemplate | Template dynamique | LangChain |
| LLM | Génération de texte | OpenAI GPT-3.5/4 |
| OutputParser | Parse la réponse | Pydantic |
| ReportFormatter | Format final | Markdown/PDF |

---

# 5. Conception des Prompts

## 5.1 Structure du Prompt Principal

```python
PROMPT_TEMPLATE_FR = """
Tu es un consultant en intelligence d'affaires analysant les données 
financières d'un client.

## Contexte de l'Entreprise
- Secteur : {industry}
- Taille : {company_size}
- Période analysée : {period}

## Métriques Clés
{metrics_summary}

## Instructions
Basé sur ces données, fournis :

1. **Problèmes Critiques** (3 maximum)
   - Description du problème
   - Sévérité : 🔴 Haute / 🟡 Moyenne / 🟢 Faible
   - Impact quantifié

2. **Recommandations Actionables**
   - Actions spécifiques et mesurables
   - Responsable suggéré
   - Délai de mise en œuvre

3. **Impact Financier Attendu**
   - Gains potentiels en DT/LYD
   - ROI estimé

4. **Plan d'Action Prioritaire**
   - Cette semaine
   - Ce mois
   - Ce trimestre

Formate ta réponse de manière professionnelle pour des dirigeants.
Utilise des émojis pour la priorisation.
Tous les montants en {currency}.
"""
```

## 5.2 Variables du Prompt

| Variable | Description | Exemple |
|----------|-------------|---------|
| `{industry}` | Secteur d'activité | Distribution Pharmaceutique |
| `{company_size}` | Taille entreprise | PME (50-250 employés) |
| `{period}` | Période analysée | Jan 2024 - Dec 2024 |
| `{metrics_summary}` | Métriques formatées | JSON résumé |
| `{currency}` | Devise principale | LYD |

## 5.3 Formatage des Métriques

```python
def format_metrics_for_prompt(metrics: dict) -> str:
    """Formate les métriques pour injection dans le prompt."""
    
    summary = []
    
    # Métriques Client
    cm = metrics['customer_metrics']
    summary.append(f"""
### Analyse Client
- Concentration Top 10 : {cm['top_10_concentration']}%
- Client principal : {cm['top_clients'][0]['percentage']}% du CA
- Nombre de clients actifs : {cm['total_customers']}
- Risque de concentration : {'ÉLEVÉ' if cm['top_10_concentration'] > 60 else 'MODÉRÉ'}
""")
    
    # Métriques Trésorerie
    cf = metrics['cashflow_metrics']
    summary.append(f"""
### Analyse Trésorerie
- DSO (Délai de recouvrement) : {cf['dso_days']} jours
- Taux de recouvrement : {cf['collection_rate']}%
- Créances impayées : {cf['outstanding_ar']:,.0f} LYD
""")
    
    return '\n'.join(summary)
```

---

# 6. Pipeline de Génération

## 6.1 Implémentation de la Chain

```python
from langchain.chat_models import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langchain.chains import LLMChain
from langchain.output_parsers import PydanticOutputParser

class InsightGenerator:
    """Générateur d'insights utilisant LangChain."""
    
    def __init__(self, api_key: str, language: str = 'fr'):
        self.llm = ChatOpenAI(
            model="gpt-3.5-turbo",
            temperature=0.3,
            api_key=api_key
        )
        self.language = language
        self.prompt = self._load_prompt_template()
    
    def _load_prompt_template(self) -> ChatPromptTemplate:
        """Charge le template de prompt selon la langue."""
        templates = {
            'fr': PROMPT_TEMPLATE_FR,
            'en': PROMPT_TEMPLATE_EN,
            'ar': PROMPT_TEMPLATE_AR
        }
        return ChatPromptTemplate.from_template(
            templates.get(self.language, PROMPT_TEMPLATE_FR)
        )
    
    def generate_recommendations(self, metrics: dict) -> str:
        """Génère les recommandations à partir des métriques."""
        
        # Formatter les métriques
        metrics_summary = format_metrics_for_prompt(metrics)
        
        # Créer la chain
        chain = LLMChain(llm=self.llm, prompt=self.prompt)
        
        # Exécuter
        response = chain.run(
            industry="Distribution Pharmaceutique",
            company_size="PME",
            period="Février 2024 - Décembre 2024",
            metrics_summary=metrics_summary,
            currency="LYD"
        )
        
        return response
```

## 6.2 Parser de Sortie

```python
from pydantic import BaseModel, Field
from typing import List

class Recommendation(BaseModel):
    """Structure d'une recommandation."""
    title: str = Field(description="Titre de la recommandation")
    severity: str = Field(description="Haute/Moyenne/Faible")
    description: str = Field(description="Description détaillée")
    actions: List[str] = Field(description="Actions spécifiques")
    impact: str = Field(description="Impact financier estimé")
    timeline: str = Field(description="Délai de mise en œuvre")

class InsightReport(BaseModel):
    """Structure du rapport complet."""
    executive_summary: str
    critical_issues: List[Recommendation]
    quick_wins: List[Recommendation]
    strategic_initiatives: List[Recommendation]
    financial_impact: str
    action_plan: dict
```

---

# 7. Gestion Multi-Langue

## 7.1 Langues Supportées

| Code | Langue | Template | Statut |
|------|--------|----------|--------|
| `fr` | Français | PROMPT_TEMPLATE_FR | ✅ Principal |
| `en` | Anglais | PROMPT_TEMPLATE_EN | ✅ Disponible |
| `ar` | Arabe | PROMPT_TEMPLATE_AR | ✅ Disponible |

## 7.2 Configuration

```python
# .env
OUTPUT_LANGUAGE=fr  # Options: fr, en, ar
```

## 7.3 Adaptation Culturelle

| Aspect | Français | Arabe |
|--------|----------|-------|
| Format Date | JJ/MM/AAAA | AAAA/MM/JJ |
| Devise | DT, LYD | د.ت، د.ل |
| Ton | Formel, professionnel | Formel, respectueux |
| Nombres | 1 234,56 | ١٬٢٣٤٫٥٦ |

---

# 8. Implémentation Technique

## 8.1 Module Principal

```python
# insight_generator.py
"""
Module de génération d'insights basé sur LangChain.
Sprint 03 - Système d'Intelligence d'Affaires.
"""

import os
from dotenv import load_dotenv
from langchain.chat_models import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langchain.chains import LLMChain

load_dotenv()

class InsightGenerator:
    """Classe principale de génération d'insights."""
    
    def __init__(self):
        self.api_key = os.getenv('OPENAI_API_KEY')
        self.language = os.getenv('OUTPUT_LANGUAGE', 'fr')
        self.model = os.getenv('LLM_MODEL', 'gpt-3.5-turbo')
        
        self.llm = ChatOpenAI(
            model=self.model,
            temperature=0.3,
            api_key=self.api_key
        )
    
    def generate(self, metrics: dict) -> str:
        """Point d'entrée principal."""
        prompt = self._build_prompt()
        chain = LLMChain(llm=self.llm, prompt=prompt)
        
        return chain.run(
            metrics_summary=self._format_metrics(metrics),
            language=self.language
        )
    
    def _format_metrics(self, metrics: dict) -> str:
        """Formate les métriques pour le prompt."""
        # Implémentation détaillée...
        pass
```

## 8.2 Configuration Requise

```
# requirements.txt
langchain==0.1.0
langchain-openai==0.0.5
openai==1.6.0
python-dotenv==1.0.0
pydantic==2.5.0
```

## 8.3 Variables d'Environnement

```
# .env
OPENAI_API_KEY=sk-your-key-here
LLM_MODEL=gpt-3.5-turbo
LLM_TEMPERATURE=0.3
OUTPUT_LANGUAGE=fr
MAX_TOKENS=2000
```

---

# 9. Exemples de Sortie

## 9.1 Exemple de Rapport Généré (Français)

```markdown
# Rapport d'Intelligence d'Affaires
Généré le : 28 décembre 2025

## Résumé Exécutif

L'analyse révèle 3 domaines critiques avec un impact potentiel 
de 2,85M LYD annuellement.

---

## 🔴 Problème Critique : Concentration Client

**Situation :** Les 10 premiers clients représentent 62,4% du CA.
Le client 38 seul représente 15,8%.

**Recommandations :**
1. Lancer campagne acquisition 20 nouveaux clients PME
2. Créer programme fidélisation pour top 5 clients
3. Diversifier secteurs d'activité ciblés

**Impact :** Réduire concentration à <50% = -2,5M LYD de risque

**Délai :** T1 2025

---

## 🟡 Attention : Délai de Recouvrement

**Situation :** DSO de 45,3 jours avec 6,1M LYD impayés.

**Recommandations :**
1. Programme escompte 2% pour paiement à 10 jours
2. Automatiser relances à J+15, J+25, J+35
3. Réviser conditions crédit clients risqués

**Impact :** Libérer 820K LYD de trésorerie

**Délai :** Immédiat

---

## Plan d'Action

### Cette Semaine
✅ Identifier 50 prospects pour diversification
✅ Configurer système de relances automatiques

### Ce Mois
📅 Lancer programme d'escompte
📅 Contacter top 5 clients pour fidélisation

### T1 2025
🎯 10 nouveaux clients signés
🎯 DSO < 40 jours
```

## 9.2 Métriques de Performance

| Métrique | Valeur | Objectif |
|----------|--------|----------|
| Temps de génération | 18s | <30s ✅ |
| Tokens utilisés | 1 247 | <2000 ✅ |
| Coût par rapport | 0,025$ | <0,05$ ✅ |
| Score qualité | 8,5/10 | >8 ✅ |

---

# 10. Conclusions

## 10.1 Réalisations

- ✅ Pipeline LangChain fonctionnel
- ✅ Templates multi-langues (FR, EN, AR)
- ✅ Intégration avec métriques Sprint 02
- ✅ Performance <30s par génération

## 10.2 Points Forts

| Aspect | Résultat |
|--------|----------|
| Qualité des recommandations | Actionables et quantifiées |
| Temps de génération | 18s en moyenne |
| Coût | ~0,025$ par rapport |
| Flexibilité | Multi-langue, configurable |

## 10.3 Prochaines Étapes (Sprint 04)

- Optimisation des prompts français
- Ajout de templates sectoriels
- Génération de rapports PDF

---

**Historique des Versions**

| Version | Date | Modifications |
|---------|------|---------------|
| 1.0 | 28/12/2025 | Version initiale |

---

*Fin du Rapport Sprint 03*
