# Sprint 01 : Nettoyage et Définition des Données
## Rapport Technique Académique

---

**Projet :** Système d'Intelligence d'Affaires basé sur LangChain  
**Sprint :** 01 - Nettoyage et Définition des Données  
**Durée :** 14-21 Décembre 2025  
**Auteur :** [TON NOM]  
**Version :** 2.0 (Corrigée V4)  

---

## Table des Matières

1. [Résumé Exécutif](#1-résumé-exécutif)
2. [Introduction](#2-introduction)
3. [Objectifs](#3-objectifs)
4. [Méthodologie](#4-méthodologie)
5. [Inventaire et Analyse des Données](#5-inventaire-et-analyse-des-données)
6. [Détection des Doublons AP/AR](#6-détection-des-doublons-apar)
7. [Évaluation de la Qualité des Données](#7-évaluation-de-la-qualité-des-données)
8. [Dictionnaire de Données](#8-dictionnaire-de-données)
9. [Procédures de Nettoyage](#9-procédures-de-nettoyage)
10. [Résultats et Conclusions](#10-résultats-et-conclusions)
11. [Annexes](#11-annexes)

---

# 1. Résumé Exécutif

Ce rapport documente le premier sprint du projet de **Système d'Analyse et d'Alertes basé sur LangChain**, axé sur les activités de nettoyage et de définition des données. Le sprint a analysé **20 fichiers CSV sources** contenant des données financières, clients, fournisseurs et transactionnelles provenant d'un système ERP multi-entreprises opérant en Tunisie et en Libye.

## Résultats Clés V4

| Métrique | Valeur |
|----------|--------|
| Fichiers sources analysés | **20** |
| Fichiers sans header détectés | **12** |
| Doublons AP/AR identifiés (MD5) | **2** |
| Fichiers finaux traités | **18** |
| Total enregistrements | **22 387 lignes** |
| Violations AVANT (V3) | **8 494** |
| Violations APRÈS (V4) | **36** |
| **Amélioration** | **99,6%** |

## Livrables Accomplis

| Livrable | Description | Emplacement |
|----------|-------------|-------------|
| `Data_clean_v4.ipynb` | Notebook de nettoyage final avec visualisations | Racine |
| `data_contract.py` | Schémas et mapping pour 15 tables | Racine |
| `ap_ar_duplicate_detection.py` | Script de détection des doublons MD5 | Racine |
| Données curées | 18 fichiers nettoyés | `data/curated/v4/` |
| Figures | 10 visualisations PNG | `figures/sprint01/` |

## Découvertes Majeures

1. **Doublons AP/AR** : Les dossiers `AP_Payments/` et `AR_Payments/` contenaient 2 fichiers identiques (même hash MD5). Décision : exclure AP_Payments.

2. **Schéma currency_code** : La colonne `currency_code` était mal positionnée dans le schéma V3 (position 25 au lieu de 18), causant 8 468 faux positifs de violations.

3. **Amélioration 99,6%** : Après correction du schéma et exclusion des doublons, les violations sont passées de 8 494 à 36.

---

# 2. Introduction

## 2.1 Contexte

Les systèmes de Business Intelligence (BI) traditionnels reposent sur des données propres et bien structurées pour générer des insights significatifs. Cependant, les systèmes de planification des ressources d'entreprise (ERP) stockent souvent des données dans des formats nécessitant un prétraitement important avant l'analyse.

## 2.2 Contexte du Projet

**Entreprise d'accueil :** My Partner (Tunisie)  
**Client final :** Paramedics (Libye)  
**Objectif :** Développer un système de recommandation intelligent utilisant LangChain et les Grands Modèles de Langage (LLM) capable de :
- Analyser les données financières et opérationnelles
- Générer des recommandations d'affaires actionnables
- Produire des rapports prêts pour le client en langue française

## 2.3 Portée du Sprint 01

Ce sprint se concentre sur :
1. Le catalogage de tous les ensembles de données disponibles
2. La détection et l'exclusion des doublons
3. L'identification des problèmes de qualité des données
4. La correction des schémas (fichiers sans header)
5. L'export des données nettoyées

---

# 3. Objectifs

## 3.1 Objectifs Principaux

| ID | Objectif | Critères de Succès | Statut |
|----|----------|-------------------|--------|
| O1 | Catalogage des Données | 20 fichiers identifiés | ✅ |
| O2 | Détection des Doublons | Hash MD5 vérifié | ✅ |
| O3 | Correction des Schémas | 12 fichiers sans header corrigés | ✅ |
| O4 | Réduction des Violations | <100 violations résiduelles | ✅ (36) |
| O5 | Export des Données Curées | 18 fichiers exportés | ✅ |

## 3.2 Indicateurs Clés de Performance

| KPI | Objectif | Résultat |
|-----|----------|----------|
| Taux de réduction des violations | >90% | **99,6%** |
| Fichiers traités | 18/20 | **18/18** (2 doublons exclus) |
| Couverture des schémas | 100% | **100%** |

---

# 4. Méthodologie

## 4.1 Cadre d'Analyse

La méthodologie suit le cadre **CRISP-DM** (Cross-Industry Standard Process for Data Mining) :

```
┌─────────────────────┐
│ 1. Découverte       │  → 20 fichiers CSV identifiés
│    des Données      │
└──────────┬──────────┘
           ▼
┌─────────────────────┐
│ 2. Détection        │  → 2 doublons AP/AR (MD5)
│    Doublons         │
└──────────┬──────────┘
           ▼
┌─────────────────────┐
│ 3. Correction       │  → 12 schémas appliqués
│    Schémas          │
└──────────┬──────────┘
           ▼
┌─────────────────────┐
│ 4. Validation       │  → 36 violations restantes
│    Règles Métier    │
└──────────┬──────────┘
           ▼
┌─────────────────────┐
│ 5. Export           │  → 18 fichiers curated
│    Données Curées   │
└─────────────────────┘
```

## 4.2 Outils et Technologies

| Outil | Objectif | Version |
|-------|----------|---------|
| Python | Analyse de données | 3.12 |
| Pandas | Manipulation de données | 2.3.3 |
| Matplotlib/Seaborn | Visualisations | Latest |
| Hashlib | Détection doublons MD5 | Standard |

## 4.3 Évolution des Versions

| Version | Focus | Problème |
|---------|-------|----------|
| V2 | EDA initial | Obsolète |
| V3 | Visualisations | Schéma incorrect, 8 494 violations |
| **V4** | **Production** | **Schéma corrigé, 36 violations** |
| V5 | Fusion V3+V4 | Incomplet (10/18 fichiers) |

**Décision :** V4 est la version de référence pour le rapport et les analyses futures.

---

# 5. Inventaire et Analyse des Données

## 5.1 Sources de Données

Toutes les données proviennent de l'export du système ERP situé à :
```
C:\Users\Mokhtar\Desktop\stage safwene\
```

## 5.2 Inventaire des 20 Fichiers Sources

### 5.2.1 Paiements

| Dossier | Fichier | Lignes | Taille | Statut |
|---------|---------|--------|--------|--------|
| AP_Payments | payment.csv | 2 748 | 565 KB | ❌ **DOUBLON** |
| AP_Payments | payment_order.csv | 197 | 29 KB | ❌ **DOUBLON** |
| AR_Payments | payment.csv | 2 748 | 565 KB | ✅ Traité |
| AR_Payments | payment_details.csv | 2 086 | 79 KB | ✅ Traité |
| AR_Payments | payment_order.csv | 197 | 29 KB | ✅ Traité |
| AR_Payments | payment_order_details.csv | 165 | 6 KB | ✅ Traité |

### 5.2.2 Référentiels

| Dossier | Fichier | Lignes | Taille | Statut |
|---------|---------|--------|--------|--------|
| Référentiels Clients | customer.csv | 2 289 | 476 KB | ✅ Traité |
| Référentiels Clients | customer_balance.csv | 5 755 | 599 KB | ✅ Traité |
| Référentiels Clients | customer_category.csv | 69 | 7 KB | ✅ Traité |
| Référentiels Clients | customer_contact.csv | 784 | 60 KB | ✅ Traité |
| Référentiel Fournisseurs | supplier.csv | 311 | 74 KB | ✅ Traité |
| Référentiel Fournisseurs | item_supplier.csv | 803 | 79 KB | ✅ Traité |

### 5.2.3 Devises et Stock

| Dossier | Fichier | Lignes | Taille | Statut |
|---------|---------|--------|--------|--------|
| Devises | currency.csv | 3 | 215 B | ✅ Traité |
| Devises | currency_rate.csv | 5 339 | 423 KB | ✅ Traité |
| Stock actuel | inventory.csv | 19 | 2 KB | ✅ Traité |
| Stock actuel | inventory_details.csv | 698 | 157 KB | ✅ Traité |

### 5.2.4 Fichiers Racine

| Fichier | Lignes | Taille | Statut |
|---------|--------|--------|--------|
| DB_Paramedics_Stg_stdelivery_note_details.csv | 147 | 44 KB | ✅ Traité |
| DB_Paramedics_Stg_stock_T_supp_invoice.csv | 826 | 222 KB | ✅ Traité |
| Result_1_1_2.csv | 43 | 14 KB | ✅ Traité |
| Result_1_1_4.csv | 99 | 25 KB | ✅ Traité |

## 5.3 Résumé de l'Inventaire

| Métrique | Valeur |
|----------|--------|
| Total fichiers sources | 20 |
| Fichiers avec header | 8 (40%) |
| Fichiers sans header | 12 (60%) |
| Doublons identifiés | 2 |
| **Fichiers finaux** | **18** |

---

# 6. Détection des Doublons AP/AR

## 6.1 Problématique

Les dossiers `AP_Payments/` (Accounts Payable - Fournisseurs) et `AR_Payments/` (Accounts Receivable - Clients) contenaient des fichiers avec les mêmes noms. Question : sont-ils identiques ou différents ?

## 6.2 Méthode de Détection

**Algorithme :** Calcul du hash MD5 de chaque fichier pour comparaison bit à bit.

```python
def compute_file_hash(file_path: str) -> str:
    """Calcule le hash MD5 d'un fichier."""
    with open(file_path, 'rb') as f:
        return hashlib.md5(f.read()).hexdigest()
```

## 6.3 Résultats

### payment.csv

| Source | Hash MD5 | Lignes |
|--------|----------|--------|
| AP_Payments/payment.csv | `28a6c241cf2ed52d2ec1e5b2fa26621e` | 2 748 |
| AR_Payments/payment.csv | `28a6c241cf2ed52d2ec1e5b2fa26621e` | 2 748 |

**Verdict :** ✅ **IDENTIQUES** (même hash)

### payment_order.csv

| Source | Hash MD5 | Lignes |
|--------|----------|--------|
| AP_Payments/payment_order.csv | `ce02a65137b732d246efdd2d29225d28` | 197 |
| AR_Payments/payment_order.csv | `ce02a65137b732d246efdd2d29225d28` | 197 |

**Verdict :** ✅ **IDENTIQUES** (même hash)

## 6.4 Décision

**Action :** Exclure les fichiers `AP_Payments/` (convention : conserver AR = Accounts Receivable = créances clients, plus pertinent pour l'analyse financière).

**Impact :**
- Fichiers sources : 20 → **18**
- Lignes économisées : 2 945 (doublons non comptés deux fois)

---

# 7. Évaluation de la Qualité des Données

## 7.1 Analyse des Headers

| Catégorie | Nombre | Fichiers |
|-----------|--------|----------|
| Avec header | 8 | customer_category.csv, customer_contact.csv, currency.csv, etc. |
| Sans header | 12 | payment.csv, customer.csv, supplier.csv, etc. |

**Solution :** Application des schémas définis dans `data_contract.py` pour les 12 fichiers sans header.

## 7.2 Problème du Schéma currency_code

### 7.2.1 Erreur V3

Dans la version V3, le schéma `customer.csv` définissait `currency_code` à la **position 25** :

```python
# SCHÉMA V3 (INCORRECT)
SCHEMAS['customer.csv'] = [
    'id', 'code', 'name', ..., 
    'currency_code',  # Position 25 → valeurs: "false", "true", "admin"
    ...
]
```

**Résultat :** 8 468 violations `valid_currency` car les valeurs lues ("false", "true") n'étaient pas des devises valides.

### 7.2.2 Correction V4

Le schéma a été corrigé avec `currency_code` à la **position 18** :

```python
# SCHÉMA V4 (CORRECT)
SCHEMAS['customer.csv'] = [
    'id', 'code', 'name', ..., 
    'currency_code',  # Position 18 → valeurs: "TND", "LYD", "USD", "EUR"
    ...
]
```

**Résultat :** 7 violations `valid_currency` (valeurs numériques résiduelles comme "952.0").

## 7.3 Comparaison AVANT/APRÈS

| Métrique | AVANT (V3) | APRÈS (V4) | Amélioration |
|----------|------------|------------|--------------|
| Fichiers traités | 20 | 18 | -2 (doublons) |
| Total lignes | 25 328 | 22 387 | -2 941 |
| Violations currency | 8 468 | 7 | **-99,9%** |
| Violations rate | 23 | 26 | +3 |
| Violations amount | 3 | 3 | 0 |
| **TOTAL violations** | **8 494** | **36** | **-99,6%** |

## 7.4 Violations Résiduelles (36)

| Règle | Fichier | Violations | Cause |
|-------|---------|------------|-------|
| valid_currency | customer.csv | 7 | Valeurs numériques ("952.0", "953.0") |
| rate_positive | currency_rate.csv | 26 | Taux ≤ 0 |
| amount_positive | payment.csv | 3 | Montants négatifs |

**Note :** Ces 36 violations sont des anomalies réelles dans les données sources (pas des erreurs de schéma).

---

# 8. Dictionnaire de Données

## 8.1 data_contract.py

Le fichier `data_contract.py` définit :
- **15 schémas** pour les fichiers sans header
- **4 règles de validation** (amount_positive, rate_positive, valid_currency, date_range)
- **5 métriques métier** pour Sprint 02 (DSO, concentration client, exposition devises, rotation stock, AR/AP ratio)

## 8.2 Devises Valides

```python
VALID_CURRENCIES = ['TND', 'LYD', 'USD', 'EUR']
```

| Code | Nom | Pays |
|------|-----|------|
| TND | Dinar Tunisien | Tunisie |
| LYD | Dinar Libyen | Libye |
| USD | Dollar US | International |
| EUR | Euro | International |

## 8.3 Schéma Principal : customer_balance.csv

| # | Colonne | Type | Description |
|---|---------|------|-------------|
| 1 | id | INT | Clé primaire |
| 2 | company_code | INT | Code entreprise |
| 3 | customer_code | INT | FK vers customer.csv |
| 4 | debit_amount | DECIMAL | Montant facturé |
| 5 | credit_amount | DECIMAL | Montant reçu |
| 6 | document_code | INT | Référence document |
| 7 | document_type | INT | 1=Facture, 2=Paiement, 8=Avoir |
| 8 | transaction_date | DATE | Date transaction |
| 9 | currency_code | VARCHAR(3) | Devise ISO |
| 10 | currency_rate | DECIMAL | Taux de change |

---

# 9. Procédures de Nettoyage

## 9.1 Pipeline V4

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│ 1. Découverte   │ ──► │ 2. Détection    │ ──► │ 3. Chargement   │
│    20 fichiers  │     │    Doublons MD5 │     │    avec Schémas │
└─────────────────┘     └─────────────────┘     └─────────────────┘
                                                        │
                                                        ▼
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│ 6. Export       │ ◄── │ 5. Nettoyage    │ ◄── │ 4. Validation   │
│    18 fichiers  │     │    Données      │     │    Règles       │
└─────────────────┘     └─────────────────┘     └─────────────────┘
```

## 9.2 Règles de Validation

| ID | Règle | Description | Code |
|----|-------|-------------|------|
| R1 | amount_positive | Montant ≥ 0 | `df['amount'] >= 0` |
| R2 | rate_positive | Taux > 0 | `df['rate'] > 0` |
| R3 | valid_currency | Devise dans liste | `df['currency_code'].isin(VALID_CURRENCIES)` |
| R4 | date_range | Date valide | `2020-01-01 ≤ date ≤ today` |

## 9.3 Gestion des Valeurs Manquantes

**Stratégie :** FLAG plutôt que REPLACE (pour conserver l'intégrité des données ERP).

| Type de Colonne | Action |
|-----------------|--------|
| Montants | Conserver NULL, flag pour analyse |
| Booléens | `fillna(False)` |
| Dates | Conserver NULL, flag invalide |
| FK | Conserver NULL, flag pour audit |

---

# 10. Résultats et Conclusions

## 10.1 Figures Générées

| Figure | Description | Fichier |
|--------|-------------|---------|
| Fig. 1 | Répartition des fichiers par dossier | `fig_01_fichiers_par_dossier.png` |
| Fig. 2 | Analyse des headers | `fig_02_headers_analysis.png` |
| Fig. 3 | Impact des doublons | `fig_03_doublons_impact.png` |
| Fig. 4 | Dimensions des données | `fig_04_dimensions_donnees.png` |
| Fig. 5 | Types de données | `fig_05_types_donnees.png` |
| Fig. 6 | Valeurs manquantes | `fig_06_valeurs_manquantes.png` |
| Fig. 7 | Outliers (boxplots) | `fig_07_outliers_boxplot.png` |
| Fig. 8 | Violations règles métier | `fig_08_violations_regles.png` |
| Fig. 9 | Comparaison AVANT/APRÈS | `fig_09_avant_apres.png` |
| Fig. 10 | Résumé Sprint 01 | `fig_10_resume_sprint01.png` |

## 10.2 Conclusions

1. **Qualité des Données :** Après nettoyage V4, seulement **36 violations** résiduelles sur 22 387 lignes (0,16%).

2. **Doublons :** La détection MD5 a permis d'identifier et d'exclure 2 fichiers doublons, évitant le double comptage.

3. **Schémas :** La correction du schéma `currency_code` a éliminé 8 461 faux positifs.

4. **Export :** 18 fichiers nettoyés exportés dans `data/curated/v4/` avec structure hiérarchique.

## 10.3 Recommandations pour Sprint 02

| Priorité | Action | Justification |
|----------|--------|---------------|
| Haute | Calculer DSO par client | Données customer_balance prêtes |
| Haute | Analyser concentration client | Top clients identifiés |
| Moyenne | Dashboard exposition devises | 4 devises identifiées |
| Moyenne | Alertes taux de change | 26 violations rate détectées |

---

# 11. Annexes

## Annexe A : Structure des Exports V4

```
data/curated/v4/
├── AR_Payments/
│   ├── payment.csv (2 748 lignes)
│   ├── payment_details.csv (2 086 lignes)
│   ├── payment_order.csv (197 lignes)
│   └── payment_order_details.csv (165 lignes)
├── Devises/
│   ├── currency.csv (3 lignes)
│   └── currency_rate.csv (5 339 lignes)
├── Référentiel Fournisseurs/
│   ├── supplier.csv (311 lignes)
│   └── item_supplier.csv (803 lignes)
├── Référentiels Clients/
│   ├── customer.csv (2 289 lignes)
│   ├── customer_balance.csv (5 755 lignes)
│   ├── customer_category.csv (69 lignes)
│   └── customer_contact.csv (784 lignes)
├── Stock actuel/
│   ├── inventory.csv (19 lignes)
│   └── inventory_details.csv (698 lignes)
├── DB_Paramedics_Stg_stdelivery_note_details.csv (147 lignes)
├── DB_Paramedics_Stg_stock_T_supp_invoice.csv (826 lignes)
├── Result_1_1_2.csv (43 lignes)
└── Result_1_1_4.csv (99 lignes)
```

## Annexe B : Preuves Clés

### B.1 Hash MD5 des Doublons

```
AP_Payments/payment.csv : 28a6c241cf2ed52d2ec1e5b2fa26621e
AR_Payments/payment.csv : 28a6c241cf2ed52d2ec1e5b2fa26621e
→ IDENTIQUES ✅

AP_Payments/payment_order.csv : ce02a65137b732d246efdd2d29225d28
AR_Payments/payment_order.csv : ce02a65137b732d246efdd2d29225d28
→ IDENTIQUES ✅
```

### B.2 Amélioration des Violations

```
AVANT (V3) : 8 494 violations
APRÈS (V4) : 36 violations
AMÉLIORATION : 99,6%
```

---

**Historique des Versions du Document**

| Version | Date | Auteur | Modifications |
|---------|------|--------|---------------|
| 1.0 | 14/12/2025 | Équipe | Version initiale (chiffres V2) |
| **2.0** | **03/01/2026** | **[TON NOM]** | **Correction avec chiffres V4, ajout section doublons** |

---

*Fin du Rapport Sprint 01 - Version 2.0 Corrigée*
