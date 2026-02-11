
# 💊 Paramedics BI - Business Intelligence Dashboard

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10-blue?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.42+-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Production%20Ready-success?style=for-the-badge)

[![Architecture](https://img.shields.io/badge/Architecture-DDD%20%2F%20Clean-blue?style=flat-square)](https://github.com/Mokh-07/paramedics-bi)
[![Last Commit](https://img.shields.io/github/last-commit/Mokh-07/paramedics-bi?style=flat-square)](https://github.com/Mokh-07/paramedics-bi/commits)
[![Stars](https://img.shields.io/github/stars/Mokh-07/paramedics-bi?style=flat-square)](https://github.com/Mokh-07/paramedics-bi/stargazers)

</div>

> **Système expert d'analyse financière et de pilotage du recouvrement.**
> 
> Conçu pour optimiser le DSO, sécuriser le cash-flow et faciliter la prise de décision grâce à l'Intelligence Artificielle.

---

## 📑 Table des Matières
- [🌟 Vue d'ensemble](#-vue-densemble)
- [✨ Démonstration](#-démonstration)
- [🛠️ Technologies Utilisées](#️-technologies-utilisées)
- [🚀 Fonctionnalités Clés](#-fonctionnalités-clés)
- [🏗️ Architecture Technique](#️-architecture-technique)
- [💻 Installation](#-installation)
- [⚙️ Configuration](#️-configuration)
- [▶️ Utilisation](#️-utilisation)
- [📂 Structure du Projet](#-structure-du-projet)
- [📸 Captures d'écran](#-captures-décran)
- [🗺️ Roadmap](#️-roadmap)
- [❓ FAQ](#-faq)
- [🤝 Contribution](#-contribution)
- [📄 Licence](#-licence)

---

## 🌟 Vue d'ensemble

**Paramedics BI** est une solution de Business Intelligence avancée développée pour le secteur pharmaceutique. Elle agrège, analyse et restitue les données financières critiques pour permettre un pilotage proactif de la trésorerie.

### 🎯 Objectifs
- **Réduire le DSO** de 20% en moyenne
- **Identifier les risques** clients avant les impayés
- **Automatiser le reporting** financier
- **Optimiser le recouvrement** grâce à l'IA

### 💡 Innovation
Contrairement aux tableaux de bord classiques, cette application intègre :
1. Une **logique métier forte** (calcul de scores, benchmarks sectoriels)
2. De la **simulation prédictive** ("What-If analysis")
3. Un **Assistant IA Générative** contextuel capable d'analyser les données en langage naturel

---

## ✨ Démonstration

### 🎥 Vidéo de présentation

> **Note** : Toutes les données affichées sont fictives et anonymisées pour des raisons de confidentialité.

[![Démo Paramedics BI](https://img.shields.io/badge/▶️_Voir_la_démo-YouTube-red?style=for-the-badge&logo=youtube)](https://www.youtube.com/watch?v=YOUR_VIDEO_ID)

### 🌐 Essayer en ligne

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://paramedics-bi-demo.streamlit.app)

---

## 🛠️ Technologies Utilisées

### Backend & Core
![Python](https://img.shields.io/badge/Python-3.10-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)

### Data Visualization
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)

### AI & Machine Learning
![Groq](https://img.shields.io/badge/Groq-000000?style=for-the-badge&logo=ai&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-121212?style=for-the-badge&logo=chainlink&logoColor=white)
![Llama](https://img.shields.io/badge/Llama_3-0467DF?style=for-the-badge&logo=meta&logoColor=white)

### Architecture & Patterns
![Clean Architecture](https://img.shields.io/badge/Clean_Architecture-00599C?style=for-the-badge)
![DDD](https://img.shields.io/badge/Domain_Driven_Design-FF6B6B?style=for-the-badge)

---

## 🚀 Fonctionnalités Clés

### 1. 📊 Dashboard Stratégique
Visualisation temps réel des KPIs critiques avec alertes automatiques :
- **DSO (Days Sales Outstanding)** : Suivi vs Benchmark (45j)
- **Taux de Recouvrement** et Balance Âgée
- **Risque Client** : Identification des créances douteuses >90 jours
- **Concentration** : Analyse de l'exposition aux Top Clients

**📈 Graphiques interactifs**
- Évolution temporelle du DSO
- Balance âgée par tranche (0-30j, 30-60j, 60-90j, >90j)
- Top 10 clients par exposition

### 2. 🎯 Score de Santé Financière
Un algorithme propriétaire évalue la santé financière sur **100 points** :
- Pondération dynamique de 5 indicateurs clés
- Classification automatique : *Critique / Attention / Bon*
- Visualisation radar pour identifier les axes d'amélioration
- Historique d'évolution du score

**Indicateurs pris en compte :**
- DSO (30% du score)
- Taux de recouvrement (25%)
- Créances >90j (20%)
- Concentration clients (15%)
- Tendance mensuelle (10%)

### 3. 🔮 Moteur de Simulation (What-If)
Outil d'aide à la décision permettant de modéliser l'impact des actions de recouvrement :
- *"Si je récupère 50% de mes créances >90j, quel sera l'impact sur mon DSO et mon Score ?"*
- Projection graphique comparative avant/après
- Calcul automatique du ROI des actions de recouvrement
- Recommandations intelligentes

**Scénarios simulables :**
- Recouvrement partiel ou total des créances
- Extension des délais de paiement
- Modification du mix client

### 4. 💬 Assistant IA (Groq / Llama 3)
Chatbot intégré contextuel (**RAG-lite**) :
- Interrogation des données en langage naturel
  - *"Quels sont les 3 clients les plus risqués ?"*
  - *"Quel est mon DSO moyen sur les 6 derniers mois ?"*
  - *"Compare mon taux de recouvrement à la moyenne du secteur"*
- Réponses argumentées et structurées en français
- Sécurisation des prompts via un système de garde-fous (Guardrails)
- Historique des conversations

**Technologies IA :**
- Groq API pour l'inférence rapide
- Llama 3 70B pour la compréhension contextuelle
- RAG (Retrieval Augmented Generation) sur les données métier

### 5. 📥 Reporting Automatisé
Génération de rapports exécutifs instantanés résumant la situation financière :
- Synthèse mensuelle/trimestrielle
- Export PDF/Excel
- Envoi automatique par email (configuration)
- Tableaux de bord personnalisables

---

## 🏗️ Architecture Technique

Ce projet suit strictement les principes de la **Clean Architecture** et du **Domain-Driven Design (DDD)** pour garantir robustesse, testabilité et évolutivité.

```mermaid
graph TD
    UI[Interface Utilisateur - Presentation Layer] --> Domain[Domaine Métier - Business Logic]
    UI --> Infra[Infrastructure - Data & APIs]
    Infra --> Domain
    
    Domain --> |Models| M[Client, KPI, Aging, Score]
    Domain --> |Services| S[ScoreService, SimulationService]
    
    Infra --> |Data| D[CSVLoader, DataCache]
    Infra --> |AI| AI[GroqClient, LLMService]
    
    UI --> |Pages| P[Dashboard, Score, Simulation, Chat]
    UI --> |Components| C[Metrics, Charts, Widgets]
```

### Principes appliqués :
1. **Séparation des préoccupations (SoC)** : L'UI ne contient aucune logique métier
2. **Indépendance du Framework** : Le cœur métier (`src/domain`) ne dépend pas de Streamlit
3. **Modèles de Domaine** : Utilisation de `dataclasses` typées pour garantir l'intégrité des données
4. **Services Purs** : La logique de calcul (Score, Simulation) est encapsulée dans des services dédiés
5. **Injection de Dépendances** : Facilite les tests et la maintenabilité
6. **Immutabilité** : Les modèles de données sont immutables pour éviter les effets de bord

### Avantages de cette architecture :
- ✅ **Testabilité** : Chaque couche peut être testée indépendamment
- ✅ **Maintenabilité** : Changement d'une couche sans impacter les autres
- ✅ **Scalabilité** : Ajout de nouvelles fonctionnalités facilité
- ✅ **Réutilisabilité** : Le domaine métier peut être utilisé dans d'autres interfaces

---

## 💻 Installation

### Prérequis
- Python **3.10** ou supérieur
- Git
- pip (gestionnaire de paquets Python)
- (Optionnel) virtualenv ou conda

### 1. Cloner le dépôt
```bash
git clone https://github.com/Mokh-07/paramedics-bi.git
cd paramedics-bi
```

### 2. Créer un environnement virtuel
Il est **fortement recommandé** d'utiliser un environnement virtuel pour isoler les dépendances.

**Windows :**
```powershell
python -m venv venv
.\venv\Scripts\activate
```

**Linux/Mac :**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Avec Conda :**
```bash
conda create -n paramedics python=3.10
conda activate paramedics
```

### 3. Installer les dépendances
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Vérifier l'installation
```bash
python -c "import streamlit; print(streamlit.__version__)"
```

---

## ⚙️ Configuration

### 🔐 Sécurité des Clés API

La sécurité est une priorité. **Aucune clé API n'est stockée dans le code.**

#### Option 1 : Fichier .env (Développement local)

1. Dupliquez le fichier d'exemple :
   ```bash
   cp .env.example .env
   ```

2. Éditez le fichier `.env` et ajoutez votre clé API Groq :
   ```ini
   # .env
   GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxxxxxxxxxxxx
   ```

3. Le fichier `.env` est automatiquement ignoré par Git (via `.gitignore`)

#### Option 2 : Streamlit Secrets (Production)

Pour un déploiement sur Streamlit Cloud ou en production :

1. Créez le fichier `.streamlit/secrets.toml` :
   ```toml
   # .streamlit/secrets.toml
   GROQ_API_KEY = "gsk_xxxxxxxxxxxxxxxxxxxxxxxxxxx"
   ```

2. Sur Streamlit Cloud, utilisez le gestionnaire de secrets intégré

### 🔑 Obtenir une clé API Groq

1. Créez un compte gratuit sur [console.groq.com](https://console.groq.com)
2. Générez une nouvelle API Key dans la section "API Keys"
3. Copiez la clé (format : `gsk_...`)

**Note** : Le plan gratuit offre 14,400 requêtes/jour, largement suffisant pour un usage normal.

---

## ▶️ Utilisation

### Lancement de l'application

```bash
streamlit run src/ui/main.py
```

L'interface sera accessible par défaut sur **http://localhost:8501**

### Mode Démo

Si les fichiers de données sources (CSVs) ne sont pas trouvés dans `data/outputs/sprint02`, l'application bascule automatiquement en **Mode Démo** avec des données simulées réalistes.

Cela permet de :
- ✅ Tester l'application sans données réelles
- ✅ Faire des démonstrations
- ✅ Développer de nouvelles fonctionnalités

### Navigation

L'application est organisée en **5 sections principales** :

1. **🏠 Dashboard** : Vue d'ensemble des KPIs
2. **🎯 Score Santé** : Analyse détaillée du score financier
3. **🔮 Simulation** : Modélisation de scénarios What-If
4. **💬 Chat IA** : Assistant conversationnel
5. **📊 Reporting** : Export et génération de rapports

### Raccourcis clavier

- `R` : Rafraîchir les données
- `Ctrl+K` : Accéder à la barre de recherche
- `Ctrl+/` : Afficher les raccourcis

---

## 📂 Structure du Projet

```text
paramedics-bi/
├── .streamlit/              # Configuration Streamlit
│   ├── config.toml          # Paramètres UI (thème, layout)
│   └── secrets.toml         # Clés API (non versionné)
│
├── data/                    # Données (non versionnées)
│   ├── raw/                 # Données brutes sources
│   ├── clean/               # Données nettoyées
│   └── outputs/             # Résultats et agrégations
│       └── sprint02/        # Données actuelles
│
├── src/                     # Code source principal
│   ├── config/              # ⚙️ Configuration
│   │   └── settings.py      # Gestion centralisée des env vars
│   │
│   ├── domain/              # 🧠 Cœur Métier (DDD)
│   │   ├── models.py        # Objets métier (Client, KPI, Aging, Score)
│   │   └── services.py      # Logique pure (Calculs, Simulations)
│   │
│   ├── infrastructure/      # 🔌 Accès aux données & APIs
│   │   ├── data_loader.py   # Chargement CSV / Mode Démo
│   │   ├── data_cache.py    # Cache en mémoire
│   │   └── llm_client.py    # Client API Groq sécurisé
│   │
│   └── ui/                  # 🖥️ Interface Utilisateur
│       ├── components/      # Composants réutilisables
│       │   ├── metrics.py   # Cartes KPI
│       │   ├── charts.py    # Graphiques Plotly
│       │   ├── widgets.py   # Éléments UI custom
│       │   └── styles.py    # CSS personnalisé
│       │
│       ├── pages/           # Vues de l'application
│       │   ├── dashboard.py # Page Dashboard
│       │   ├── score.py     # Page Score Santé
│       │   ├── simulation.py# Page Simulation
│       │   ├── chat.py      # Page Chat IA
│       │   └── reporting.py # Page Reporting
│       │
│       └── main.py          # 🏁 Point d'entrée
│
├── tests/                   # Tests unitaires et d'intégration
│   ├── domain/              # Tests du domaine métier
│   ├── infrastructure/      # Tests des adapters
│   └── ui/                  # Tests des composants UI
│
├── docs/                    # Documentation
│   ├── architecture.md      # Diagrammes d'architecture
│   ├── user_guide.md        # Guide utilisateur
│   └── screenshots/         # Captures d'écran
│
├── .env.example             # Modèle de configuration
├── .gitignore               # Fichiers exclus de Git
├── requirements.txt         # Dépendances Python
├── LICENSE                  # Licence MIT
└── README.md                # Ce fichier
```

### Conventions de nommage

- **Modules** : `snake_case` (ex: `data_loader.py`)
- **Classes** : `PascalCase` (ex: `ScoreService`)
- **Fonctions** : `snake_case` (ex: `calculate_dso()`)
- **Constantes** : `UPPER_SNAKE_CASE` (ex: `MAX_DSO_THRESHOLD`)

---

## 📸 Captures d'écran

### Dashboard Principal
![Dashboard](docs/screenshots/dashboard.png)
*Vue d'ensemble des KPIs financiers avec graphiques interactifs*

### Score de Santé Financière
![Score](docs/screenshots/score.png)
*Analyse radar du score sur 100 points avec recommandations*

### Moteur de Simulation
![Simulation](docs/screenshots/simulation.png)
*Outil What-If pour modéliser l'impact des actions de recouvrement*

### Assistant IA
![Chat](docs/screenshots/chat.png)
*Chatbot contextuel pour interroger les données en langage naturel*

### Reporting Automatisé
![Reporting](docs/screenshots/reporting.png)
*Génération de rapports exécutifs en un clic*

---

## 🗺️ Roadmap

### ✅ Version 1.0 (Actuelle)
- [x] Dashboard KPIs temps réel
- [x] Score de santé financière avec algorithme propriétaire
- [x] Moteur de simulation What-If
- [x] Assistant IA conversationnel (RAG)
- [x] Architecture Clean DDD
- [x] Mode démo avec données fictives

### 🚧 Version 1.1 (En cours)
- [ ] Export Excel/PDF automatisé avec templates
- [ ] Alertes email automatiques sur seuils
- [ ] Multi-utilisateurs avec gestion des rôles
- [ ] Historique des simulations

### 🔮 Version 2.0 (Q2 2026)
- [ ] Intégration API ERP (SAP, Oracle, Sage)
- [ ] Module de prédiction ML (régression, classification)
- [ ] Recommandations intelligentes par IA
- [ ] Dashboard mobile (PWA)

### 💡 Futures fonctionnalités
- [ ] Analyse de sentiment des emails clients
- [ ] Scoring prédictif de risque d'impayé
- [ ] Optimisation automatique des relances
- [ ] Intégration CRM (Salesforce, HubSpot)
- [ ] API REST pour intégrations tierces

---

## ❓ FAQ

### **Q : Quelles sont les données requises pour utiliser l'application ?**
**R :** L'application nécessite 5 fichiers CSV :
- `clients.csv` : Informations clients (ID, nom, secteur)
- `factures.csv` : Détail des factures émises
- `paiements.csv` : Historique des règlements
- `balance_agee.csv` : Créances par tranche d'ancienneté
- `kpis.csv` : Indicateurs calculés

Le format détaillé est documenté dans `docs/data_format.md`.

---

### **Q : Est-ce que je peux utiliser d'autres modèles LLM ?**
**R :** Oui ! Le client LLM est découplé. Pour intégrer OpenAI, Anthropic, ou un modèle local :
1. Modifiez `src/infrastructure/llm_client.py`
2. Implémentez l'interface `LLMClientInterface`
3. Mettez à jour la configuration dans `settings.py`

Exemple pour OpenAI :
```python
from openai import OpenAI

class OpenAIClient(LLMClientInterface):
    def __init__(self, api_key: str):
        self.client = OpenAI(api_key=api_key)
    
    def generate_response(self, prompt: str) -> str:
        response = self.client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content
```

---

### **Q : Comment importer mes propres données ?**
**R :** Deux options :

**Option 1 - CSV manuels :**
1. Placez vos fichiers dans `data/outputs/sprint02/`
2. Respectez le format documenté
3. Relancez l'application

**Option 2 - Script ETL :**
```bash
python scripts/import_data.py --source /path/to/erp/export --output data/outputs/sprint02/
```

---

### **Q : Le projet fonctionne-t-il hors ligne ?**
**R :** Partiellement :
- ✅ Dashboard, Score, Simulation → 100% offline
- ❌ Chat IA → Nécessite connexion à l'API Groq

Pour un mode 100% offline, vous pouvez :
- Utiliser Ollama avec Llama 3 en local
- Modifier `llm_client.py` pour pointer vers `http://localhost:11434`

---

### **Q : Comment déployer en production ?**
**R :** Plusieurs options :

**1. Streamlit Cloud (Recommandé) :**
```bash
streamlit deploy src/ui/main.py
```

**2. Docker :**
```bash
docker build -t paramedics-bi .
docker run -p 8501:8501 paramedics-bi
```

**3. Serveur dédié :**
```bash
# Installation sur Ubuntu/Debian
sudo apt install python3.10 python3-pip
pip install -r requirements.txt
streamlit run src/ui/main.py --server.port 80
```

---

### **Q : Le code est-il testé ?**
**R :** Oui ! Le projet inclut :
- Tests unitaires (`tests/domain/`)
- Tests d'intégration (`tests/infrastructure/`)
- Couverture cible : >80%

Lancer les tests :
```bash
pytest tests/ -v --cov=src
```

---

### **Q : Puis-je utiliser ce projet pour mon entreprise ?**
**R :** Oui ! Ce projet est sous licence MIT (voir [LICENSE](#-licence)).
Vous êtes libre de :
- ✅ Utiliser commercialement
- ✅ Modifier le code
- ✅ Distribuer
- ✅ Utiliser en privé

Seule obligation : conserver la notice de copyright.

---

## 🤝 Contribution

Les contributions sont les bienvenues ! Voici comment participer :

### 📋 Comment contribuer

1. **Forkez** le projet
2. Créez une **branche** pour votre fonctionnalité
   ```bash
   git checkout -b feature/AmazingFeature
   ```
3. **Committez** vos changements en suivant les [Conventional Commits](https://www.conventionalcommits.org/)
   ```bash
   git commit -m 'feat: Add some AmazingFeature'
   ```
4. **Pushez** vers la branche
   ```bash
   git push origin feature/AmazingFeature
   ```
5. Ouvrez une **Pull Request**

### 🎯 Lignes directrices

- Suivez les principes de Clean Architecture
- Ajoutez des tests pour les nouvelles fonctionnalités
- Documentez les fonctions complexes (docstrings Google style)
- Respectez PEP 8 (utilisez `black` pour le formatage)
- Mettez à jour le README si nécessaire

### 🐛 Signaler un bug

Ouvrez une [issue](https://github.com/Mokh-07/paramedics-bi/issues) en incluant :
- Description claire du problème
- Étapes pour reproduire
- Comportement attendu vs observé
- Logs d'erreur (si applicable)
- Environnement (OS, Python version)

### 💡 Proposer une fonctionnalité

Ouvrez une [discussion](https://github.com/Mokh-07/paramedics-bi/discussions) pour :
- Expliquer le besoin métier
- Proposer une solution technique
- Discuter de l'implémentation

---

## 📄 Licence

Ce projet est sous licence **MIT**.

```
MIT License

Copyright (c) 2026 Mokhtar Bouchekoua

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 📞 Contact & Support

### 👨💻 Auteur

**Mokhtar Bouchekoua**
- 💼 [LinkedIn](https://linkedin.com/in/mokhtar-bouchekoua-084267248)
- 📧 Email : mokhtarbouchekoua@gmail.com
- 🐙 GitHub : [@Mokh-07](https://github.com/Mokh-07)

### 🌟 Remerciements

- Merci à **MyPartner** pour le support durant le stage
- Merci à l'équipe **Groq** pour l'API LLM performante
- Merci à la communauté **Streamlit** pour l'excellent framework

---

<div align="center">

**Développé avec ❤️ pour l'excellence opérationnelle**

*Dernière mise à jour : Février 2026*

[![Made with Streamlit](https://img.shields.io/badge/Made%20with-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io)
[![Powered by Groq](https://img.shields.io/badge/Powered%20by-Groq-000000?style=for-the-badge)](https://groq.com)
[![Built with Python](https://img.shields.io/badge/Built%20with-Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)

[⭐ Star ce projet](https://github.com/Mokh-07/paramedics-bi) • [🐛 Signaler un bug](https://github.com/Mokh-07/paramedics-bi/issues) • [💡 Proposer une fonctionnalité](https://github.com/Mokh-07/paramedics-bi/discussions)

</div>
