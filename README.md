# 🌍 Assistant de Voyage Multi-Agents (Google ADK)

## Description

Système multi-agents de planification de voyages utilisant le framework Google ADK.
L'utilisateur décrit son voyage et le système orchestre automatiquement la recherche
de vols, d'hôtels, d'activités et le calcul du budget.

## Architecture
```mermaid
graph TD
    User([👤 Utilisateur]) --> TA[travel_assistant\nroot_agent]
    
    TA -->|AgentTool| TP[travel_pipeline\nSequentialAgent]
    TA -->|transfer_to_agent| FA[flight_agent]
    TA -->|transfer_to_agent| HA[hotel_agent]
    TA -->|transfer_to_agent| AA[activity_agent]
    
    TP --> RP[research_parallel\nParallelAgent]
    TP --> BA[budget_agent]
    
    RP --> FA[flight_agent\n🔧 search_flights]
    RP --> HA[hotel_agent\n🔧 search_hotels]
    RP --> AA[activity_agent\n🔧 get_activities]
    
    BA[budget_agent\n🔧 calculate_budget]
    
    FA -->|output_key: flight_results| State[(State partagé)]
    HA -->|output_key: hotel_results| State
    AA -->|output_key: activity_results| State
    BA -->|output_key: budget_summary| State
```

## Contraintes techniques satisfaites

| # | Contrainte | Implémentation |
|---|-----------|----------------|
| 1 | ≥ 3 LlmAgent | flight_agent, hotel_agent, activity_agent, budget_agent |
| 2 | ≥ 3 tools custom | search_flights, search_hotels, get_activities, calculate_budget |
| 3 | 2 Workflow Agents | SequentialAgent (travel_pipeline) + ParallelAgent (research_parallel) |
| 4 | State partagé | output_key sur chaque agent + {variables} dans les instructions |
| 5 | 2 mécanismes délégation | AgentTool(travel_pipeline) + transfer_to_agent vers agents spécialisés |
| 6 | ≥ 2 callbacks | before_agent_callback + after_agent_callback |
| 7 | Runner programmatique | main.py avec Runner + InMemorySessionService |
| 8 | Démo fonctionnelle | `adk web` + `python main.py` |

## Installation
```bash
# 1. Cloner / créer le dossier
mkdir tp-adk && cd tp-adk

# 2. Environnement virtuel
python -m venv .venv
source .venv/bin/activate  # Mac/Linux
# .venv\Scripts\activate.bat  # Windows

# 3. Installer ADK
pip install google-adk

# 4. Lancer Ollama (dans un autre terminal)
ollama run gemma2:2b

# 5. Lancer l'interface web
adk web

# 6. Ou lancer le script de démo
python main.py
```

## Requêtes de test
```
# Test complet
"Organise-moi un voyage à Barcelone du 20 au 25 août, budget 600€, j'aime la plage et l'architecture."

# Test délégation directe
"Trouve-moi juste des hôtels à Rome pour 4 nuits avec un budget de 80€ par nuit."

# Test budget
"J'ai vu un vol à 180€ et un hôtel à 90€/nuit pour 5 nuits. Calcule mon budget total avec 150€ d'activités."
```
```

---

## 🎓 Comment l'expliquer au prof (3-5 min)

### Structure de ta présentation orale :

**1. Introduction (30 sec)**
> "Mon projet est un assistant de voyage multi-agents. L'utilisateur décrit son voyage et 4 agents spécialisés travaillent ensemble pour trouver les vols, hôtels, activités et calculer le budget."

**2. Architecture (1 min) — montre le schéma Mermaid**
> "Le `root_agent` est l'orchestrateur. Quand une demande arrive, il appelle `travel_pipeline` via un **AgentTool** — c'est la première forme de délégation. À l'intérieur, un **SequentialAgent** lance d'abord un **ParallelAgent** qui fait tourner les 3 agents de recherche en même temps, puis l'agent budget synthétise."

**3. Contraintes (1 min) — montre le tableau du README**
> "J'ai coché toutes les contraintes. Par exemple le **state partagé** : chaque agent sauvegarde son résultat avec `output_key`, et les agents suivants y accèdent via `{flight_results}` dans leur prompt. Les **callbacks** loggent chaque démarrage et fin d'agent."

**4. Démo live (2 min)**
- Lance `adk web`
- Tape : *"Organise-moi un voyage à Paris du 15 au 18 juillet, budget 500€, j'adore les musées"*
- Montre les logs des callbacks dans le terminal
- Montre que les agents travaillent en parallèle

**5. Si le prof pose des questions :**

| Question | Réponse |
|----------|---------|
| *Différence AgentTool vs transfer_to_agent ?* | "AgentTool invoque un agent comme une fonction et **retourne le résultat** à l'appelant. `transfer_to_agent` **cède le contrôle** complètement à l'autre agent, sans retour." |
| *Pourquoi ParallelAgent ici ?* | "Les recherches de vols, hôtels et activités sont indépendantes. Les faire en parallèle réduit le temps de réponse." |
| *C'est quoi le state ?* | "Un dictionnaire partagé entre tous les agents de la session. Chaque agent peut y lire des variables `{destination}` et y écrire via `output_key`." |
| *Pourquoi des outils simulés ?* | "En conditions réelles, ces outils appelleraient de vraies APIs (Skyscanner, Booking). La structure est identique, seule la source de données change." |

---

## 📂 Structure finale des fichiers
```
tp-adk/
├── .venv/
├── .gitignore
├── main.py
├── README.md
└── my_agent/
    ├── __init__.py
    ├── .env
    └── tools/
        ├── __init__.py
        └── travel_tools.py
    └── agent.py