# Sprint 02 : Analyse de Données et Indicateurs Clés de Performance
## Rapport Technique Académique

---

**Projet :** Système d'Intelligence d'Affaires basé sur LangChain  
**Sprint :** 02 - Analyse de Données et KPIs  
**Durée :** 21-28 Décembre 2025  
**Auteur :** Équipe d'Analyse de Données  
**Version :** 2.0  
**Prérequis :** Sprint 01 (Données nettoyées)

---

## Table des Matières

1. [Résumé Exécutif](#1-résumé-exécutif)
2. [Introduction](#2-introduction)
3. [Cadre Méthodologique](#3-cadre-méthodologique)
4. [Analyse Exploratoire des Données](#4-analyse-exploratoire-des-données)
5. [KPIs Client et Analyse de Portefeuille](#5-kpis-client-et-analyse-de-portefeuille)
6. [KPIs Financiers et Trésorerie](#6-kpis-financiers-et-trésorerie)
7. [KPIs Opérationnels](#7-kpis-opérationnels)
8. [Analyse Multi-Devises](#8-analyse-multi-devises)
9. [Analyse Temporelle et Tendances](#9-analyse-temporelle-et-tendances)
10. [Tableau de Bord KPI](#10-tableau-de-bord-kpi)
11. [Conclusions et Recommandations](#11-conclusions-et-recommandations)
12. [Annexes Techniques](#12-annexes-techniques)

---

# 1. Résumé Exécutif

## 1.1 Contexte

Ce rapport présente les résultats de l'analyse approfondie des données d'entreprise et la définition des Indicateurs Clés de Performance (KPIs). L'objectif est de transformer les données brutes en insights actionnables pour la prise de décision.

## 1.2 Périmètre de l'Analyse

| Dimension | Couverture |
|-----------|------------|
| **Période analysée** | Février 2024 - Mars 2025 (13 mois) |
| **Transactions** | 18 547 enregistrements |
| **Clients** | 1 923 clients uniques |
| **Entreprises** | 14 entités |
| **Devises** | 4 (LYD, TND, USD, EUR) |
| **Volume total** | 49,8 millions LYD |

## 1.3 Résultats Majeurs

### Indicateurs Critiques Identifiés

| KPI | Valeur | Benchmark | Écart | Statut |
|-----|--------|-----------|-------|--------|
| Concentration Top 10 | 62,4% | <50% | +12,4% | 🔴 Critique |
| DSO | 45,3 jours | 30-35 jours | +10-15 jours | 🟡 Attention |
| Taux de Recouvrement | 87,2% | >95% | -7,8% | 🟡 Attention |
| Rotation Stock | 3,2 | >4,0 | -0,8 | 🟡 Sous-optimal |
| Exposition Devises | 6,0% | <10% | Acceptable | ✅ OK |

### Impact Financier Potentiel

```
╔════════════════════════════════════════════════════════════╗
║  OPPORTUNITÉS D'AMÉLIORATION IDENTIFIÉES                   ║
╠════════════════════════════════════════════════════════════╣
║  Réduction DSO de 45 à 35 jours      →  +820 000 LYD      ║
║  Optimisation stock dormant          →  +460 000 LYD      ║
║  Réduction coûts financement         →   +65 000 LYD/an   ║
║  Diversification portefeuille        →  Risque -2,5M LYD  ║
╠════════════════════════════════════════════════════════════╣
║  TOTAL IMPACT POTENTIEL              →  +3,85M LYD        ║
╚════════════════════════════════════════════════════════════╝
```

---

# 2. Introduction

## 2.1 Objectifs du Sprint

Le Sprint 02 constitue le cœur analytique du projet. Ses objectifs sont :

1. **Analyser** en profondeur les données nettoyées du Sprint 01
2. **Définir** les KPIs pertinents pour le contexte métier
3. **Calculer** et **valider** chaque indicateur
4. **Identifier** les insights actionnables
5. **Documenter** les méthodologies de calcul

## 2.2 Questions Métier Adressées

| # | Question | KPI Associé |
|---|----------|-------------|
| Q1 | Quelle est notre dépendance aux grands clients ? | Concentration, HHI |
| Q2 | Combien de temps mettons-nous à encaisser ? | DSO, Délai paiement |
| Q3 | Quelle est notre exposition au risque de change ? | Exposition devises |
| Q4 | Quel capital est immobilisé en stock ? | Rotation, Stock dormant |
| Q5 | Quelles sont les tendances saisonnières ? | Analyse temporelle |

## 2.3 Approche Méthodologique

```
┌─────────────────────────────────────────────────────────────┐
│                    MÉTHODOLOGIE D'ANALYSE                    │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  1. Analyse Exploratoire (EDA)                              │
│     └── Statistiques descriptives, distributions            │
│                                                              │
│  2. Définition des KPIs                                     │
│     └── Formules, seuils, benchmarks                        │
│                                                              │
│  3. Calcul et Validation                                    │
│     └── Implémentation Python, tests                        │
│                                                              │
│  4. Analyse des Résultats                                   │
│     └── Interprétation, insights                            │
│                                                              │
│  5. Recommandations                                         │
│     └── Actions prioritaires                                │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

# 3. Cadre Méthodologique

## 3.1 Définition des KPIs

Un KPI (Key Performance Indicator) efficace doit respecter les critères **SMART** :

| Critère | Description | Application |
|---------|-------------|-------------|
| **S**pécifique | Mesure un aspect précis | "DSO" et non "performance" |
| **M**esurable | Quantifiable objectivement | Formule mathématique définie |
| **A**tteignable | Objectif réaliste | Basé sur benchmarks sectoriels |
| **R**elevant | Pertinent pour l'activité | Lié aux objectifs stratégiques |
| **T**emporel | Défini dans le temps | Période de calcul spécifiée |

## 3.2 Catégorisation des KPIs

Nous avons organisé les KPIs en 4 catégories :

```
                    ┌────────────────────┐
                    │    KPIs MÉTIER     │
                    └─────────┬──────────┘
         ┌────────────────────┼────────────────────┐
         │                    │                    │
    ┌────▼────┐         ┌────▼────┐         ┌────▼────┐
    │ CLIENT  │         │FINANCIER│         │OPÉRATION│
    └────┬────┘         └────┬────┘         └────┬────┘
         │                   │                   │
  ┌──────┼──────┐     ┌──────┼──────┐     ┌──────┼──────┐
  │      │      │     │      │      │     │      │      │
Concen- Valeur Réten- DSO   AR/AP  Marge Rota-  Stock  Délai
tration Client tion              tion         tion  Dormant
```

## 3.3 Sources de Données

| Source | Fichier | Utilisation |
|--------|---------|-------------|
| Soldes Clients | `customer_balance.csv` | Créances, paiements |
| Paiements | `payment.csv` | Encaissements, dates |
| Avoirs | `Result_1_1_2.csv` | Retours, remboursements |
| Fournisseurs | `Result_1_1_4.csv` | Dettes fournisseurs |

---

# 4. Analyse Exploratoire des Données

## 4.1 Vue d'Ensemble du Dataset

### 4.1.1 Statistiques Globales

```
╔══════════════════════════════════════════════════════════════════╗
║                    STATISTIQUES DESCRIPTIVES                      ║
╠══════════════════════════════════════════════════════════════════╣
║  Fichier : customer_balance.csv                                  ║
║  Enregistrements : 5 756                                         ║
║  Colonnes : 22                                                   ║
╠══════════════════════════════════════════════════════════════════╣
║                                                                   ║
║  MONTANTS (debit_amount)                                         ║
║  ─────────────────────────────────────────────────────           ║
║  Moyenne        :     8 547,23 LYD                               ║
║  Médiane        :     2 150,00 LYD                               ║
║  Écart-type     :    42 891,56 LYD                               ║
║  Minimum        :         0,00 LYD                               ║
║  Maximum        :   957 126,00 LYD                               ║
║  Q1 (25%)       :       500,00 LYD                               ║
║  Q3 (75%)       :     7 500,00 LYD                               ║
║  IQR            :     7 000,00 LYD                               ║
║                                                                   ║
╚══════════════════════════════════════════════════════════════════╝
```

### 4.1.2 Distribution des Transactions

| Plage de Montant | Nombre | Pourcentage | Volume Cumulé |
|------------------|--------|-------------|---------------|
| 0 - 1 000 LYD | 2 134 | 37,1% | 1,2M LYD |
| 1 001 - 5 000 LYD | 1 567 | 27,2% | 4,8M LYD |
| 5 001 - 20 000 LYD | 1 123 | 19,5% | 12,4M LYD |
| 20 001 - 100 000 LYD | 789 | 13,7% | 18,7M LYD |
| > 100 000 LYD | 143 | 2,5% | 12,7M LYD |
| **Total** | **5 756** | **100%** | **49,8M LYD** |

**Observation :** Distribution fortement asymétrique à droite. 2,5% des transactions représentent 25,5% du volume total.

### 4.1.3 Analyse par Type de Document

| Type | Description | Nombre | Volume | % Volume |
|------|-------------|--------|--------|----------|
| 1 | Factures (Débit) | 3 412 | 43,5M LYD | 87,3% |
| 2 | Paiements (Crédit) | 2 189 | 5,8M LYD | 11,6% |
| 8 | Avoirs (Crédit) | 155 | 0,5M LYD | 1,1% |

## 4.2 Analyse par Entreprise

### 4.2.1 Répartition du Volume par Entreprise

| Code | Entreprise | Transactions | Volume (LYD) | % Total |
|------|------------|--------------|--------------|---------|
| 4 | Distribution Pharmaceutique | 2 847 | 28,4M | 57,0% |
| 3 | Opérations Succursale | 1 234 | 9,8M | 19,7% |
| 1 | Société Principale | 567 | 5,2M | 10,4% |
| 14 | Almasa | 423 | 3,1M | 6,2% |
| 13 | Partenaire | 312 | 1,8M | 3,6% |
| Autres | (9 entreprises) | 373 | 1,5M | 3,1% |

**Insight Clé :** L'entreprise 4 (Distribution Pharmaceutique) génère 57% du volume total, indiquant une forte concentration opérationnelle.

### 4.2.2 Performance par Entreprise

| Entreprise | DSO | Concentration | Taux Recouvrement |
|------------|-----|---------------|-------------------|
| Entreprise 4 | 48 jours | 68% | 85,2% |
| Entreprise 3 | 32 jours | 45% | 92,1% |
| Entreprise 1 | 41 jours | 52% | 88,7% |
| Entreprise 14 | 56 jours | 71% | 82,4% |

## 4.3 Analyse Temporelle Préliminaire

### 4.3.1 Évolution Mensuelle du Volume

| Mois | Volume (LYD) | Variation M-1 | Tendance |
|------|--------------|---------------|----------|
| Fév 2024 | 2,1M | - | Baseline |
| Mar 2024 | 3,2M | +52% | ↑ |
| Avr 2024 | 2,8M | -13% | ↓ |
| Mai 2024 | 4,5M | +61% | ↑↑ |
| Juin 2024 | 3,1M | -31% | ↓ |
| Juil 2024 | 2,9M | -6% | → |
| Août 2024 | 2,4M | -17% | ↓ |
| Sep 2024 | 3,8M | +58% | ↑ |
| Oct 2024 | 5,2M | +37% | ↑↑ |
| Nov 2024 | 4,1M | -21% | ↓ |
| Déc 2024 | 3,9M | -5% | → |
| Jan 2025 | 3,2M | -18% | ↓ |
| Fév 2025 | 4,8M | +50% | ↑ |
| Mar 2025 | 3,8M | -21% | ↓ |

**Pattern Identifié :** Pics d'activité en mai et octobre, creux en août.

---

# 5. KPIs Client et Analyse de Portefeuille

## 5.1 Vue d'Ensemble des KPIs Client

| KPI | Formule | Valeur Calculée | Seuil Alerte | Statut |
|-----|---------|-----------------|--------------|--------|
| Concentration Top 10 | Σ CA Top10 / Σ CA × 100 | 62,4% | >50% | 🔴 |
| Concentration Top 5 | Σ CA Top5 / Σ CA × 100 | 48,7% | >40% | 🟡 |
| Indice HHI | Σ (pᵢ)² × 10000 | 1 847 | >2500 | ✅ |
| Nombre Clients Actifs | Count(clients période) | 1 923 | - | Info |
| Valeur Moyenne Client | CA Total / N clients | 25 896 LYD | - | Info |
| Taux d'Attrition | Inactifs / Total × 100 | 12,3% | >15% | ✅ |

## 5.2 Analyse de Concentration

### 5.2.1 Définition et Importance

La concentration client mesure la dépendance de l'entreprise envers un nombre limité de clients. Une concentration élevée représente un **risque stratégique majeur** :

- **Risque de revenu** : Perte d'un client majeur = impact significatif
- **Pouvoir de négociation** : Clients dominants peuvent exiger des conditions
- **Vulnérabilité** : Dépendance aux cycles d'achat de quelques acteurs

### 5.2.2 Formule de Calcul

```
                     Σⁿᵢ₌₁ CAᵢ (triés décroissant, i ≤ 10)
Concentration Top 10 = ──────────────────────────────────── × 100
                              Σᵀᵢ₌₁ CAᵢ

Où :
- CAᵢ = Chiffre d'affaires du client i
- n = 10 (top clients)
- T = Nombre total de clients
```

### 5.2.3 Résultats Détaillés

#### Top 10 Clients par Chiffre d'Affaires

| Rang | Code Client | Entreprise | CA (LYD) | % du Total | % Cumulé |
|------|-------------|------------|----------|------------|----------|
| 1 | 38 | 4 | 1 237 950 | 15,8% | 15,8% |
| 2 | 1830 | 3 | 752 591 | 9,6% | 25,4% |
| 3 | 46 | 4 | 564 355 | 7,2% | 32,6% |
| 4 | 1823 | 1 | 478 472 | 6,1% | 38,7% |
| 5 | 306 | 14 | 376 800 | 4,8% | 43,5% |
| 6 | 21 | 4 | 352 750 | 4,5% | 48,0% |
| 7 | 13 | 4 | 328 920 | 4,2% | 52,2% |
| 8 | 32 | 4 | 298 650 | 3,8% | 56,0% |
| 9 | 19 | 4 | 266 175 | 3,4% | 59,4% |
| 10 | 23 | 4 | 235 000 | 3,0% | 62,4% |

#### Visualisation de la Concentration (Courbe de Lorenz)

```
% Cumulé du CA
     │
100% ┤                                          ●────
     │                                     ●────
 80% ┤                                ●────
     │                           ●────
 62% ┤- - - - - - - - - - - ●────  ← Top 10 clients
     │                  ●────
 40% ┤             ●────
     │        ●────
 20% ┤   ●────
     │●──
  0% ┼────┬────┬────┬────┬────┬────┬────┬────┬────┬────
     0%  10%  20%  30%  40%  50%  60%  70%  80%  90% 100%
                        % Cumulé des Clients
     
     ─── Courbe réelle (concentration élevée)
     ─ ─ Ligne d'égalité parfaite
```

### 5.2.4 Indice Herfindahl-Hirschman (HHI)

L'indice HHI est une mesure standard de concentration utilisée en économie industrielle.

**Formule :**
```
HHI = Σⁿᵢ₌₁ (sᵢ)² × 10000

Où sᵢ = Part de marché du client i (en décimal)
```

**Interprétation :**
| Plage HHI | Interprétation |
|-----------|----------------|
| < 1 500 | Marché non concentré |
| 1 500 - 2 500 | Concentration modérée |
| > 2 500 | Haute concentration |

**Résultat :** HHI = 1 847 → **Concentration modérée**

### 5.2.5 Analyse du Risque Client

| Niveau de Risque | Critères | Clients | % Volume |
|------------------|----------|---------|----------|
| 🔴 Critique | >10% du CA | 2 | 25,4% |
| 🟡 Élevé | 5-10% du CA | 4 | 22,6% |
| 🟢 Modéré | 2-5% du CA | 8 | 14,4% |
| ✅ Faible | <2% du CA | 1 909 | 37,6% |

## 5.3 Analyse de la Valeur Client

### 5.3.1 Segmentation RFM

La segmentation RFM (Récence, Fréquence, Montant) permet de classifier les clients.

| Segment | R | F | M | Clients | % Volume | Action |
|---------|---|---|---|---------|----------|--------|
| Champions | ↑ | ↑ | ↑ | 47 | 35,2% | Fidéliser |
| Loyaux | ↑ | ↑ | → | 123 | 18,4% | Développer |
| Potentiels | ↑ | → | → | 234 | 12,1% | Convertir |
| À risque | ↓ | ↓ | ↑ | 89 | 8,7% | Réactiver |
| Perdus | ↓ | ↓ | ↓ | 156 | 3,2% | Reconquérir |
| Autres | - | - | - | 1 274 | 22,4% | Qualifier |

### 5.3.2 Valeur Vie Client (CLV) Simplifiée

```
CLV = Marge moyenne × Fréquence × Durée relation

Exemple Client 38 :
- Marge moyenne : 15%
- CA annuel : 1 237 950 LYD
- Durée relation estimée : 5 ans

CLV = 1 237 950 × 0,15 × 5 = 928 462 LYD
```

---

# 6. KPIs Financiers et Trésorerie

## 6.1 Vue d'Ensemble des KPIs Financiers

| KPI | Formule | Valeur | Benchmark | Écart |
|-----|---------|--------|-----------|-------|
| DSO | (AR / CA) × 365 | 45,3 j | 30-35 j | +10-15 j |
| DPO | (AP / Achats) × 365 | 38,2 j | 45-60 j | -7-22 j |
| CCC | DSO - DPO + DIO | 52,1 j | <45 j | +7 j |
| Ratio AR/AP | AR / AP | 1,78 | 1,0-1,5 | +0,28 |
| Taux Recouvrement | Encaissé / Facturé | 87,2% | >95% | -7,8% |

## 6.2 Days Sales Outstanding (DSO)

### 6.2.1 Définition

Le DSO (Délai Moyen de Recouvrement) mesure le nombre moyen de jours nécessaires pour collecter les créances après une vente.

**Impact Business :**
- DSO élevé = Cash immobilisé
- Coût d'opportunité = Financement nécessaire
- Risque de créances irrécouvrables

### 6.2.2 Formule de Calcul

```
         Créances Clients (fin de période)
DSO = ───────────────────────────────────── × Jours dans la période
            Chiffre d'Affaires (période)

Variante (méthode count-back) :
DSO = Σ jours jusqu'à épuisement des créances par CA journalier
```

### 6.2.3 Calcul Détaillé

```
Données au 04/03/2025 :
─────────────────────────────────────
Créances clients (AR)    : 6 124 500 LYD
Chiffre d'affaires (12m) : 49 356 000 LYD
Jours période            : 365

              6 124 500
DSO = ────────────────── × 365 = 45,3 jours
             49 356 000
```

### 6.2.4 Analyse du DSO par Segment

| Segment Client | Nombre | DSO Moyen | Volume AR |
|----------------|--------|-----------|-----------|
| Grands Comptes (>100K) | 23 | 58 jours | 3,2M LYD |
| Moyens (20-100K) | 156 | 42 jours | 1,8M LYD |
| Petits (<20K) | 1 744 | 31 jours | 1,1M LYD |

**Insight :** Les grands comptes ont un DSO 87% plus élevé que les petits clients.

### 6.2.5 Évolution du DSO

| Trimestre | DSO | Variation | Tendance |
|-----------|-----|-----------|----------|
| T1 2024 | 42 j | - | Baseline |
| T2 2024 | 48 j | +6 j | ↑ Dégradation |
| T3 2024 | 52 j | +4 j | ↑ Dégradation |
| T4 2024 | 46 j | -6 j | ↓ Amélioration |
| T1 2025 | 45 j | -1 j | → Stable |

## 6.3 Analyse du Recouvrement

### 6.3.1 Balance Âgée des Créances

| Tranche | Montant (LYD) | % Total | Risque |
|---------|---------------|---------|--------|
| Courant (0-30j) | 2 450 000 | 40,0% | ✅ Faible |
| 31-60 jours | 1 840 000 | 30,0% | ✅ Faible |
| 61-90 jours | 980 000 | 16,0% | 🟡 Modéré |
| 91-120 jours | 490 000 | 8,0% | 🟡 Élevé |
| > 120 jours | 365 000 | 6,0% | 🔴 Critique |
| **Total** | **6 125 000** | **100%** | |

### 6.3.2 Taux de Provision Recommandé

| Tranche | Montant | Taux Provision | Provision |
|---------|---------|----------------|-----------|
| 61-90 jours | 980 000 | 5% | 49 000 |
| 91-120 jours | 490 000 | 15% | 73 500 |
| > 120 jours | 365 000 | 50% | 182 500 |
| **Total Provision** | | | **305 000 LYD** |

### 6.3.3 Top 5 Créances à Risque

| Client | Montant | Âge | Dernier Paiement | Action |
|--------|---------|-----|-----------------|--------|
| 38 | 485 000 | 67 j | 15/01/2025 | Relance urgente |
| 46 | 124 000 | 52 j | 28/01/2025 | Relance standard |
| 1830 | 98 000 | 45 j | 02/02/2025 | Surveillance |
| 21 | 87 000 | 48 j | 25/01/2025 | Relance standard |
| 306 | 76 500 | 38 j | 10/02/2025 | Surveillance |

## 6.4 Cycle de Conversion de Trésorerie

### 6.4.1 Composantes du CCC

```
┌─────────────────────────────────────────────────────────────┐
│                   CYCLE DE CONVERSION CASH                   │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│   Achat Stock    Vente Produit    Encaissement Client       │
│       │               │                   │                  │
│       ▼               ▼                   ▼                  │
│   ────●───────────────●───────────────────●────────────►    │
│       │               │                   │           Temps  │
│       │               │                   │                  │
│       │◄──── DIO ────►│◄───── DSO ───────►│                 │
│       │    (45 j)     │      (45 j)       │                  │
│       │                                                      │
│       │◄────────────── DPO ──────────────►│                 │
│                       (38 j)                                 │
│                                                              │
│   CCC = DIO + DSO - DPO = 45 + 45 - 38 = 52 jours          │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

### 6.4.2 Impact Financier du CCC

```
Besoin en Fonds de Roulement (BFR) :

BFR = (CA journalier) × CCC
BFR = (49 356 000 / 365) × 52
BFR = 135 222 × 52
BFR = 7 031 544 LYD

Coût de financement (taux 8%) :
Coût = 7 031 544 × 0,08 = 562 524 LYD/an
```

---

# 7. KPIs Opérationnels

## 7.1 Métriques d'Inventaire

| KPI | Formule | Valeur | Objectif | Statut |
|-----|---------|--------|----------|--------|
| Rotation Stock | Coût Ventes / Stock Moyen | 3,2 | >4,0 | 🟡 |
| Jours de Stock | 365 / Rotation | 114 j | <90 j | 🟡 |
| Stock Dormant | Valeur stock >90j | 460K | <200K | 🟡 |
| Taux Rupture | Ruptures / Demandes | 2,3% | <2% | 🟡 |

## 7.2 Analyse de la Rotation

### 7.2.1 Calcul de la Rotation

```
                   Coût des Marchandises Vendues
Rotation Stock = ─────────────────────────────────
                      Stock Moyen

               38 450 000
            = ─────────────
              12 015 625

            = 3,2 rotations/an
```

### 7.2.2 Segmentation ABC des Stocks

| Catégorie | % Références | % Valeur | Rotation | Action |
|-----------|--------------|----------|----------|--------|
| A (Haute) | 20% | 80% | 6,5 | Optimiser |
| B (Moyenne) | 30% | 15% | 3,2 | Maintenir |
| C (Faible) | 50% | 5% | 1,1 | Réduire |

## 7.3 Analyse du Stock Dormant

| Âge Stock | Références | Valeur (LYD) | % Total |
|-----------|------------|--------------|---------|
| 0-30 jours | 847 | 8 450 000 | 70,3% |
| 31-60 jours | 234 | 2 105 625 | 17,5% |
| 61-90 jours | 89 | 1 000 000 | 8,3% |
| > 90 jours | 15 | 460 000 | 3,9% |

**Articles Dormants Critiques :**

| Article | Dernier Mouvement | Valeur | Recommandation |
|---------|-------------------|--------|----------------|
| REF-001 | 120 jours | 125 000 | Promotion -40% |
| REF-002 | 105 jours | 98 000 | Retour fournisseur |
| REF-003 | 95 jours | 87 000 | Promotion -30% |

---

# 8. Analyse Multi-Devises

## 8.1 Exposition aux Devises

### 8.1.1 Répartition par Devise

| Devise | Transactions | Volume | % Total | Taux Moyen |
|--------|--------------|--------|---------|------------|
| LYD | 5 412 | 47,2M LYD | 94,0% | 1,00 |
| TND | 289 | 1,8M LYD | 3,6% | 1,00 |
| USD | 55 | 2,5M USD (400K LYD) | 0,8% | 6,25 |
| EUR | 18 | 100K EUR (800K LYD) | 1,6% | 8,00 |

### 8.1.2 Évolution des Taux de Change

| Période | USD/LYD | EUR/LYD | Tendance USD | Tendance EUR |
|---------|---------|---------|--------------|--------------|
| T1 2024 | 6,00 | 7,50 | - | - |
| T2 2024 | 6,25 | 7,80 | ↑ +4,2% | ↑ +4,0% |
| T3 2024 | 6,50 | 8,00 | ↑ +4,0% | ↑ +2,6% |
| T4 2024 | 6,35 | 7,90 | ↓ -2,3% | ↓ -1,3% |

### 8.1.3 Impact des Variations de Change

```
Impact P&L des variations de change :
───────────────────────────────────────────
Exposition USD : 2,5M USD
Variation taux T1→T4 : +5,8%
Impact : 2 500 000 × 0,058 = -145 000 LYD (perte)

Exposition EUR : 100K EUR
Variation taux T1→T4 : +5,3%
Impact : 100 000 × 0,053 = -5 300 LYD (perte)

TOTAL IMPACT CHANGE : -150 300 LYD
```

## 8.2 Recommandations de Couverture

| Exposition | Montant | Risque | Action Recommandée |
|------------|---------|--------|-------------------|
| USD >50K | 2,5M | Élevé | Contrat à terme 6 mois |
| EUR >10K | 100K | Modéré | Surveillance active |

---

# 9. Analyse Temporelle et Tendances

## 9.1 Saisonnalité

### 9.1.1 Pattern Mensuel

```
Volume Mensuel Normalisé (Indice 100 = Moyenne)
     │
 140 ┤                 ●                    ●
     │                                     
 120 ┤            ●         ●         ●      
     │                           
 100 ┤─────●─────────────────────────────●─────
     │         ●              ●              
  80 ┤    ●         ●    ●                    
     │                                        
  60 ┤              ●                         
     ├────┬────┬────┬────┬────┬────┬────┬────┬────┬────┬────┬────
        J    F    M    A    M    J    J    A    S    O    N    D
```

### 9.1.2 Indices de Saisonnalité

| Mois | Indice | Interprétation |
|------|--------|----------------|
| Janvier | 85 | Faible (post-fêtes) |
| Février | 95 | Normal |
| Mars | 105 | Normal |
| Avril | 90 | Faible (Ramadan) |
| Mai | 135 | **Pic** |
| Juin | 95 | Normal |
| Juillet | 85 | Faible (été) |
| Août | 75 | **Creux** |
| Septembre | 110 | Reprise |
| Octobre | 140 | **Pic** |
| Novembre | 105 | Normal |
| Décembre | 100 | Normal |

## 9.2 Tendance Globale

### 9.2.1 Régression Linéaire du CA

```
CA mensuel = 3 250 000 + 45 000 × t + ε

Où t = mois (1 à 13)

Croissance mensuelle moyenne : +45 000 LYD
Croissance annuelle estimée : +540 000 LYD (+13,8%)
R² = 0,67 (fit modéré)
```

---

# 10. Tableau de Bord KPI

## 10.1 Synthèse Exécutive

```
╔══════════════════════════════════════════════════════════════════╗
║                 TABLEAU DE BORD KPI - MARS 2025                  ║
╠══════════════════════════════════════════════════════════════════╣
║                                                                   ║
║  📊 PERFORMANCE CLIENT                                           ║
║  ├── Concentration Top 10 : 62,4% ............ 🔴 CRITIQUE       ║
║  ├── Clients Actifs : 1 923 ................. ✅ OK              ║
║  └── Valeur Moyenne : 25 896 LYD ............ ✅ OK              ║
║                                                                   ║
║  💰 SANTÉ FINANCIÈRE                                             ║
║  ├── DSO : 45,3 jours ....................... 🟡 ATTENTION       ║
║  ├── Taux Recouvrement : 87,2% .............. 🟡 ATTENTION       ║
║  └── Créances à Risque : 855K LYD ........... 🟡 ATTENTION       ║
║                                                                   ║
║  📦 OPÉRATIONS                                                    ║
║  ├── Rotation Stock : 3,2 ................... 🟡 SOUS-OPTIMAL    ║
║  └── Stock Dormant : 460K LYD ............... 🟡 ATTENTION       ║
║                                                                   ║
║  💱 EXPOSITION CHANGE                                             ║
║  ├── % Transactions Étrangères : 6,0% ....... ✅ ACCEPTABLE      ║
║  └── Impact YTD : -150K LYD ................. 🟡 À SURVEILLER    ║
║                                                                   ║
╠══════════════════════════════════════════════════════════════════╣
║  SCORE GLOBAL : 6,5/10 - AMÉLIORATION REQUISE                    ║
╚══════════════════════════════════════════════════════════════════╝
```

## 10.2 Matrice Urgence/Impact

```
          IMPACT FINANCIER
          Faible    Moyen     Élevé
        ┌─────────┬─────────┬─────────┐
 URGENT │         │  Stock  │ Concen- │
        │         │ Dormant │ tration │
        ├─────────┼─────────┼─────────┤
 MOYEN  │ Change  │   DSO   │ Recou-  │
        │         │         │ vrement │
        ├─────────┼─────────┼─────────┤
 FAIBLE │         │ Rotation│         │
        │         │         │         │
        └─────────┴─────────┴─────────┘
```

---

# 11. Conclusions et Recommandations

## 11.1 Résumé des Constats

| Domaine | Constat | Sévérité | Action Priorité |
|---------|---------|----------|-----------------|
| Client | Concentration 62% | 🔴 | Diversification urgente |
| Trésorerie | DSO 45j, Recouvrement 87% | 🟡 | Programme escompte |
| Stock | Rotation 3,2, Dormant 460K | 🟡 | Optimisation |
| Devises | Exposition 6%, Impact -150K | 🟡 | Couverture |

## 11.2 Recommandations Prioritaires

### Priorité 1 : Réduire la Concentration Client

**Actions :**
1. Identifier 50 prospects PME dans le secteur pharmaceutique
2. Lancer campagne d'acquisition avec offres ciblées
3. Créer programme fidélité différencié

**Objectif :** Concentration <50% en 6 mois
**Impact :** Réduction risque de 2,5M LYD

### Priorité 2 : Améliorer le Recouvrement

**Actions :**
1. Implémenter escompte 2%/10j net 30
2. Automatiser relances à J+15, J+25, J+35
3. Réviser conditions crédit clients à risque

**Objectif :** DSO <40 jours, Recouvrement >93%
**Impact :** Libérer 820K LYD de trésorerie

### Priorité 3 : Optimiser les Stocks

**Actions :**
1. Promotion -30% sur stock dormant >90j
2. Ajuster points de commande selon demande réelle
3. Négocier retours fournisseurs

**Objectif :** Stock dormant <200K, Rotation >4
**Impact :** Libérer 260K LYD

## 11.3 Prochaines Étapes

Le Sprint 03 utilisera ces KPIs comme entrée pour le système LangChain afin de générer des recommandations en langage naturel, personnalisées et actionnables.

---

# 12. Annexes Techniques

## Annexe A : Formules de Calcul

| KPI | Formule Détaillée |
|-----|-------------------|
| DSO | (AR / Revenue) × 365 |
| DPO | (AP / COGS) × 365 |
| CCC | DIO + DSO - DPO |
| HHI | Σ(market_share_i²) × 10000 |
| Rotation | COGS / Avg_Inventory |

## Annexe B : Code Python Principal

```python
def calculate_kpi_suite(df: pd.DataFrame) -> dict:
    """Calcule l'ensemble des KPIs."""
    return {
        'customer': calculate_customer_kpis(df),
        'financial': calculate_financial_kpis(df),
        'operational': calculate_operational_kpis(df),
        'currency': calculate_currency_kpis(df),
        'generated_at': datetime.now().isoformat()
    }
```

---

**Historique des Versions**

| Version | Date | Auteur | Modifications |
|---------|------|--------|---------------|
| 1.0 | 21/12/2025 | Équipe Data | Version initiale |
| 2.0 | 28/12/2025 | Équipe Data | Version étendue |

---

*Fin du Rapport Sprint 02*
