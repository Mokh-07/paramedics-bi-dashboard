# Sprint 02 : Analyse de Données et Indicateurs Clés de Performance
## Rapport Technique Académique - VERSION CORRIGÉE

---

**Projet :** Système d'Intelligence d'Affaires basé sur LangChain  
**Sprint :** 02 - Analyse de Données et KPIs  
**Durée :** 21-28 Décembre 2025  
**Auteur :** [TON NOM]  
**Version :** 3.0 (Corrigée avec données réelles)  
**Prérequis :** Sprint 01 (18 fichiers nettoyés, 22 387 lignes)

---

# 1. Résumé Exécutif

## 1.1 Contexte

Ce rapport présente les résultats de l'analyse des données nettoyées lors du Sprint 01. L'objectif est de calculer les Indicateurs Clés de Performance (KPIs) pour identifier les points d'amélioration opérationnelle.

## 1.2 Résultats Clés

| KPI | Valeur Calculée | Benchmark | Statut |
|-----|-----------------|-----------|--------|
| Concentration Top 10 | **39.8%** | &lt;50% | ✅ BON |
| DSO (Délai Recouvrement) | **201.9 jours** | 30-45 jours | 🔴 CRITIQUE |
| Taux de Recouvrement | **64.1%** | &gt;90% | 🔴 CRITIQUE |
| Créances &gt;90 jours | **70.1%** | &lt;10% | 🔴 TRÈS CRITIQUE |
| Exposition Devises | **1.6%** | &lt;10% | ✅ EXCELLENT |

## 1.3 Découverte Majeure

L'analyse révèle un **problème critique de recouvrement** :
- 70% des créances ont plus de 90 jours d'ancienneté
- Le DSO de 202 jours est 4 à 5 fois supérieur aux normes sectorielles
- Cela représente **11.1 millions LYD** de créances à risque

Cette découverte justifie pleinement l'implémentation d'un système d'alertes automatisé (Sprint 03).

---

# 2. Lien avec Sprint 01

## 2.1 Continuité du Pipeline

| Élément | Sprint 01 | Sprint 02 |
|---------|-----------|-----------|
| Entrée | 20 fichiers sources | 18 fichiers nettoyés |
| Traitement | Nettoyage, validation | Calcul KPIs |
| Sortie | data/curated/v4/ | data/outputs/sprint02/ |
| Qualité | 99.6% amélioration | KPIs calculés |

## 2.2 Fichiers Utilisés

| Fichier | Lignes | Utilisation Sprint 02 |
|---------|--------|----------------------|
| customer_balance.csv | 5 755 | Calcul DSO, créances, CA |
| customer.csv | 2 289 | Référentiel clients |
| payment.csv | 2 748 | Analyse paiements |
| currency_rate.csv | 5 339 | Exposition devises |

---

# 3. Périmètre de l'Analyse

| Dimension | Valeur |
|-----------|--------|
| **Période** | Février 2024 - Mars 2025 |
| **CA Total** | 15 873 822 LYD |
| **Créances Totales** | 5 944 824 LYD |
| **Clients Actifs** | 1 059 |
| **Entreprises** | 11 entités |
| **Devise Principale** | LYD (98.4%) |

---

# 4. KPIs Calculés

## 4.1 Tableau Récapitulatif

| # | KPI | Valeur | Unité | Benchmark | Statut |
|---|-----|--------|-------|-----------|--------|
| 1 | Concentration Top 10 | 39.80 | % | &lt;50% | ✅ |
| 2 | Concentration Top 5 | 29.19 | % | &lt;30% | ✅ |
| 3 | Indice HHI | 250 | index | &lt;1500 | ✅ |
| 4 | DSO Global | 201.86 | jours | 30-45 | 🔴 |
| 5 | Taux Recouvrement | 64.09 | % | &gt;90% | 🔴 |
| 6 | Créances à Risque | 70.08 | % | &lt;10% | 🔴 |
| 7 | Exposition Devises | 1.55 | % | &lt;10% | ✅ |

## 4.2 Interprétation

**Points Positifs :**
- Portefeuille client bien diversifié (HHI = 250)
- Faible dépendance aux grands clients (Top 10 = 40%)
- Exposition minimale aux devises étrangères (1.6%)

**Points Critiques :**
- DSO de 202 jours = 6 mois pour encaisser (vs 1 mois normal)
- 70% des créances ont plus de 90 jours
- Taux de recouvrement de 64% = 36% non recouvrées

---

# 5. Analyse de Concentration Client

## 5.1 Top 10 Clients par CA

| Rang | Code Client | Entreprise | CA (LYD) | % du Total | % Cumulé |
|------|-------------|------------|----------|------------|----------|
| 1 | 38 | 4 | 1 743 126 | 10.98% | 10.98% |
| 2 | 1830 | 3 | 827 359 | 5.21% | 16.19% |
| 3 | 2068 | 15 | 781 216 | 4.92% | 21.11% |
| 4 | 46 | 4 | 698 495 | 4.40% | 25.51% |
| 5 | 1823 | 1 | 582 731 | 3.67% | 29.18% |
| 6 | 2067 | 15 | 476 763 | 3.00% | 32.18% |
| 7 | 306 | 14 | 450 820 | 2.84% | 35.02% |
| 8 | 263 | 14 | 281 130 | 1.77% | 36.79% |
| 9 | 2085 | 15 | 239 674 | 1.51% | 38.30% |
| 10 | 379 | 14 | 235 725 | 1.49% | 39.79% |

## 5.2 Indice HHI

| Plage HHI | Interprétation | Notre Valeur |
|-----------|----------------|--------------|
| &lt; 1 500 | Non concentré | **250** ✅ |
| 1 500 - 2 500 | Concentration modérée | |
| &gt; 2 500 | Haute concentration | |

**Conclusion :** Portefeuille très bien diversifié.

---

# 6. Analyse du DSO et Recouvrement

## 6.1 DSO Global

**Formule :**
```
DSO = (Créances / CA) × Jours période
DSO = (5 944 824 / 15 873 823) × 539 = 201.86 jours
```

**Interprétation :**
- Benchmark sectoriel : 30-45 jours
- Valeur calculée : **202 jours**
- Écart : **+157 jours** (4-5× le benchmark)

## 6.2 DSO par Entreprise

| Entreprise | CA (LYD) | Créances (LYD) | DSO (jours) | Statut |
|------------|----------|----------------|-------------|--------|
| 4 | 3 411 273 | 369 333 | **58** | ✅ Bon |
| 15 | 3 267 635 | 493 461 | **81** | 🟡 Attention |
| 1 | 702 390 | 276 657 | **212** | 🔴 Critique |
| 14 | 6 583 741 | 3 077 603 | **252** | 🔴 Critique |
| 3 | 1 781 231 | 1 651 714 | **500** | 🔴 Très Critique |

## 6.3 Taux de Recouvrement

```
Taux = Total Crédits / Total Débits × 100 = 64.09%
```

**Impact :** 36% des factures restent impayées = 5.7M LYD à risque

---

# 7. Balance Âgée des Créances

## 7.1 Répartition par Tranche

| Tranche | Montant (LYD) | Nb Factures | % Total | Risque |
|---------|---------------|-------------|---------|--------|
| 0-30 jours | 1 845 985 | 575 | 11.6% | ✅ Faible |
| 31-60 jours | 1 426 450 | 497 | 9.0% | ✅ Faible |
| 61-90 jours | 1 476 926 | 402 | 9.3% | 🟡 Modéré |
| **&gt;90 jours** | **11 124 461** | **1 557** | **70.1%** | 🔴 Critique |

## 7.2 Provision Recommandée

| Tranche | Montant | Taux | Provision |
|---------|---------|------|-----------|
| 61-90 jours | 1 476 926 | 5% | 73 846 LYD |
| &gt;90 jours | 11 124 461 | 25% | 2 781 115 LYD |
| **TOTAL** | | | **2 854 961 LYD** |

---

# 8. Analyse Multi-Devises

| Devise | % Transactions | Risque |
|--------|----------------|--------|
| LYD | **98.4%** | Aucun |
| Autres | **1.6%** | Négligeable |

**Conclusion :** Exposition très faible, pas de couverture nécessaire.

---

# 9. Tableau de Bord Final

| Catégorie | KPI | Valeur | Statut |
|-----------|-----|--------|--------|
| **Client** | CA Total | 15.9M LYD | Info |
| | Clients Actifs | 1 059 | Info |
| | Concentration Top 10 | 39.8% | ✅ BON |
| | Indice HHI | 250 | ✅ BON |
| **Recouvrement** | DSO | 201.9 jours | 🔴 CRITIQUE |
| | Taux Recouvrement | 64.1% | 🔴 CRITIQUE |
| | Créances &gt;90j | 70.1% | 🔴 CRITIQUE |
| | Montant à Risque | 11.1M LYD | 🔴 CRITIQUE |
| **Devises** | Exposition | 1.6% | ✅ EXCELLENT |

**SCORE GLOBAL : 4/10 - ACTION URGENTE REQUISE**

---

# 10. Conclusions et Recommandations

## 10.1 Constats

| Domaine | Constat | Sévérité |
|---------|---------|----------|
| Concentration | Bien diversifié | ✅ |
| DSO | 202j (vs 30-45 benchmark) | 🔴 |
| Recouvrement | 64% (vs 90% benchmark) | 🔴 |
| Créances âgées | 70% &gt;90 jours | 🔴 |
| Devises | 1.6% exposition | ✅ |

## 10.2 Recommandations Prioritaires

1. **Recouvrement urgent** : Relance intensive des créances &gt;90j
2. **Politique crédit** : Réviser limites par client
3. **Sprint 03** : Système d'alertes automatisé LangChain

## 10.3 Passage Sprint 03

Les KPIs serviront d'entrée au pipeline LangChain pour :
- Alertes automatiques sur factures &gt;60 jours
- Recommandations IA personnalisées
- Rapports en français

---

# Annexes

## A. Livrables Sprint 02

| Fichier | Emplacement |
|---------|-------------|
| KPI_Sprint02.ipynb | Racine |
| fig_01_pareto_clients.png | figures/sprint02/ |
| fig_02_dso_entreprise.png | figures/sprint02/ |
| fig_03_aging_creances.png | figures/sprint02/ |
| fig_04_dashboard_kpis.png | figures/sprint02/ |
| kpis_sprint02.csv | data/outputs/sprint02/ |
| top_clients.csv | data/outputs/sprint02/ |
| aging_detail.csv | data/outputs/sprint02/ |
| dso_par_entreprise.csv | data/outputs/sprint02/ |

---

**Version 3.0 - Corrigée avec données réelles - 03/01/2026**
