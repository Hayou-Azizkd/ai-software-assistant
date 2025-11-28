# AI-Agent Software Engineering Assistant

> Un système d'IA multi-agents qui assiste de manière autonome dans le cycle de vie complet du génie logiciel—de la collecte des exigences jusqu'au déploiement en production.

---

## 👥 Équipe / Team Members

| Nom                      | GitHub                                           |
| ------------------------ | ------------------------------------------------ |
| **Abdoulaye Balde**      | [@abdoulayegk](https://github.com/abdoulayegk)   |
| **Abdoul Hayou A. Aziz** | [@Hayou-Azizkd](https://github.com/Hayou-Azizkd) |
| **Thierno DIOP**         | [@Thierno28](https://github.com/Thierno28)       |
| **Aly Mourtada Diallo**  | [@Mourtada1214](https://github.com/Mourtada1214) |

> **MGL7320 - Ingénierie logicielle des systèmes d'IA**  
> UQÀM - Automne 2025

---

## 🎯 Aperçu du projet

---

### Objectif

Concevoir et démontrer la faisabilité d'une application **à base d'agents IA** pour l'**aide à la conception et réalisation de projets informatiques**, mettant en œuvre les bonnes pratiques de génie logiciel incluant le déploiement en production.

### Architecture du système multi-agents

```mermaid
graph TD
    A["👤 User Input<br/>Project Brief"] --> B["🎯 Orchestrator Agent<br/><i>Coordinator</i>"]

    B --> C["📋 Requirements Engineer<br/>"]
    B --> D["🏗️ Architecture Designer<br/>"]
    B --> E["💻 Code Engineer<br/>"]
    B --> F["🚀 DevOps Agent<br/>"]

    C --> G["📚 Knowledge Base<br/><i>Domain & Best Practices</i>"]
    D --> G
    E --> G
    F --> G

    C --> H["📄 requirements.md"]
    D --> I["📐 architecture.md<br/><i>"]
    E --> J["⚙️ Source Code + Tests<br/><i>Python/Node/Java</i>"]
    F --> K["🐳 Docker + CI/CD<br/><i>Deployment Configs</i>"]

    style A fill:#e3f2fd,stroke:#1976d2,stroke-width:3px,color:#000
    style B fill:#fff9c4,stroke:#f57f17,stroke-width:4px,color:#000
    style C fill:#f3e5f5,stroke:#7b1fa2,stroke-width:2px,color:#000
    style D fill:#f3e5f5,stroke:#7b1fa2,stroke-width:2px,color:#000
    style E fill:#f3e5f5,stroke:#7b1fa2,stroke-width:2px,color:#000
    style F fill:#f3e5f5,stroke:#7b1fa2,stroke-width:2px,color:#000
    style G fill:#e8f5e9,stroke:#388e3c,stroke-width:3px,color:#000
    style H fill:#fff3e0,stroke:#f57c00,stroke-width:2px,color:#000
    style I fill:#fff3e0,stroke:#f57c00,stroke-width:2px,color:#000
    style J fill:#fff3e0,stroke:#f57c00,stroke-width:2px,color:#000
    style K fill:#fff3e0,stroke:#f57c00,stroke-width:2px,color:#000
```

### Agents spécialisés

| Agent                     | Rôle                                     | Sortie                      |
| ------------------------- | ---------------------------------------- | --------------------------- |
| **Orchestrator**          | Coordination centrale du workflow        | État du pipeline            |
| **Requirements Engineer** | Analyse du brief → exigences structurées | `requirements.md`           |
| **Architecture Designer** | Exigences → conception technique         | `architecture.md` + Mermaid |
| **Code Engineer**         | Architecture → code exécutable           | `src/`, `tests/`            |
| **DevOps Agent**          | Configuration déploiement                | `Dockerfile`, CI/CD         |

### Pourquoi cette architecture ?

1. **Séparation des responsabilités** — Chaque agent a un domaine d'expertise spécifique
2. **Modularité** — Agents interchangeables et améliorables indépendamment
3. **Scalabilité** — Ajout facile de nouveaux agents (testing, monitoring, etc.)
4. **Parallélisation** — Développement simultané par plusieurs membres de l'équipe

---

## 🚀 Installation rapide

### Prérequis

- Python 3.10+
- Clé API OpenAI ([obtenir ici](https://platform.openai.com/api-keys))

### Étape 1 : Cloner et accéder au projet

```bash
git clone git@github.com:uqam-lomagnin/mgl7320-20253-proj-equipe-ai-software-assistant_e4.git
cd mgl7320-20253-proj-equipe-ai-software-assistant_e4
```

### Étape 2 : Configurer la clé API OpenAI

```bash
echo 'OPENAI_API_KEY=sk-proj-VOTRE-CLE-ICI' > .env
```

> ⚠️ Remplacez `sk-proj-VOTRE-CLE-ICI` par votre vraie clé API

### Étape 3 : Créer l'environnement virtuel et installer les dépendances

```bash
# Installer uv (gestionnaire de packages rapide)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Créer l'environnement virtuel et installer
uv venv
source .venv/bin/activate       # Bash/Zsh
# OU
source .venv/bin/activate.fish  # Fish shell

uv pip install -e .
```

### Étape 4 : Vérifier l'installation

```bash
bash verify_setup.sh
```

> Tous les ✓ doivent être verts

### Étape 5 : Exécuter le PoC #5 (End-to-End)

```bash
cd pocs/poc5_end_to_end

# Choisir un domaine et un langage :
bash run.sh hospital python --skip-tests    # ~2-3 min
# OU
bash run.sh school python --skip-tests
# OU
bash run.sh ecommerce python --skip-tests
```

### Résultat attendu

```
=========================================
PoC #5 Complete!
=========================================
✓ Complete! Generated at: pocs/poc5_end_to_end/output/hospital

Generated artifacts:
  - requirements.md      # Exigences structurées
  - architecture.md      # Architecture + diagrammes Mermaid
  - src/                 # Code Python (models, services, tests)
  - deployment/          # Dockerfile, docker-compose, CI/CD
```

### Commandes Résumées (Copier-Coller)

```bash
# Setup complet (une seule fois)
git clone git@github.com:uqam-lomagnin/mgl7320-20253-proj-equipe-ai-software-assistant_e4.git
cd mgl7320-20253-proj-equipe-ai-software-assistant_e4
echo 'OPENAI_API_KEY=sk-proj-VOTRE-CLE' > .env
curl -LsSf https://astral.sh/uv/install.sh | sh
uv venv && source .venv/bin/activate && uv pip install -e .

# Exécution de la démo
cd pocs/poc5_end_to_end
bash run.sh hospital python --skip-tests
```

---

## 🧪 Preuves de concept (PoC)

Le projet inclut **5 PoCs fonctionnels** démontrant la faisabilité technique :

### PoC 1: Workflow complet (End-to-End)

```bash
cd pocs/poc5_end_to_end

# Python
bash run.sh school python --skip-tests
# Sortie: requirements.md, architecture.md, src/, deployment/

# Node.js/TypeScript
bash run.sh school node --skip-tests
# Sortie: package.json, tsconfig.json, src/*.ts, tests/*.test.ts

# Java
bash run.sh hospital java --skip-tests
# Sortie: build.gradle, src/main/java/, src/test/java/
```

**Démontre :** Collaboration autonome de tous les agents pour générer un projet complet.

### PoC 2: Génération des exigences

```bash
cd pocs/poc1_requirements
bash run.sh hospital
# Sortie: output/hospital/requirements.md
```

**Démontre :** Transformation d'un brief textuel en document d'exigences structuré.

### PoC 3: Génération de l'architecture

```bash
cd pocs/poc2_architecture
bash run.sh hospital
# Sortie: output/hospital/architecture.md (avec diagrammes Mermaid)
```

**Démontre :** Création d'une architecture technique avec diagrammes à partir des exigences.

### PoC 4: Génération de code (Multi-langage)

```bash
cd pocs/poc3_code_generation
bash run.sh hospital python   # ou: node, java
# Sortie: output/hospital/src/, tests/
```

**Démontre :** Génération de code **réel et exécutable** en Python, Node.js/TypeScript, ou Java.

| Langage | Structure générée                                            |
| ------- | ------------------------------------------------------------ |
| Python  | `src/models/`, `src/services/`, `tests/`, `requirements.txt` |
| Node.js | `src/`, `tests/`, `package.json`, `tsconfig.json`            |
| Java    | `src/main/java/`, `src/test/java/`, `build.gradle`           |

### PoC 5: Génération DevOps

```bash
cd pocs/poc4_deployment
bash run.sh hospital python
# Sortie: Dockerfile, docker-compose.yml, .github/workflows/ci.yml
```

**Démontre :** Création de fichiers de déploiement **réels** (pas juste documentation).

#### Options d'exécution

Le flag `--skip-tests` permet de générer les fichiers de test sans les exécuter (utile si Node.js/JDK ne sont pas installés localement) :

```bash
# Java sans exécution de tests
./run.sh hospital java --skip-tests

# Python avec skip-tests
./run.sh library python --skip-tests
```

**Note :** Les fichiers de tests sont quand même générés, seule l'exécution est sautée.

---

### Tester tous les domaines

```bash
# Teste les 7 domaines avec Python (~35-70 min)
./test_all_domains.sh python
```

---

## 🛠 Technologies utilisées

| Catégorie            | Technologie            | Justification                              |
| -------------------- | ---------------------- | ------------------------------------------ |
| **Orchestration**    | LangGraph + LangChain  | Framework mature, gestion d'état intégrée  |
| **LLM**              | OpenAI GPT-4           | Qualité supérieure pour génération de code |
| **Backend**          | Python 3.11            | Écosystème riche pour l'IA                 |
| **Conteneurisation** | Docker, docker-compose | Standard de l'industrie                    |
| **CI/CD**            | GitHub Actions         | Intégration native GitHub                  |
| **Tests**            | pytest                 | Framework de test Python standard          |

---

## 💡 Décisions de conception

### Pourquoi LangGraph plutôt que Deep Agents ou CrewAI ?

- **Maturité en production** — Testé dans des applications réelles
- **Écosystème LangChain** — Intégrations riches avec outils et LLMs
- **Gestion d'état** — Support natif pour workflows complexes
- **Documentation** — Guides complets et communauté active

### Comment gérer le non-déterminisme des LLMs ?

1. **Temperature basse** (0.0-0.4) pour minimiser la variabilité
2. **Prompts structurés** avec exemples spécifiques
3. **Validation** des sorties avant passage à l'étape suivante
4. **Retry logic** avec contexte additionnel en cas d'échec

### Pourquoi GPT-4 plutôt qu'un modèle open-source ?

- Qualité supérieure pour la génération d'architecture et de code
- Contexte large (128K tokens) pour traiter des documents volumineux
- Système conçu pour être LLM-agnostic (configurable via `.env`)

---

## ⚠️ Limitations connues

| Limitation                 | Description                                             |
| -------------------------- | ------------------------------------------------------- |
| **Code généré**            | Scaffolding fonctionnel, pas code de production complet |
| **Knowledge Base**         | Intégration ChromaDB basique                            |
| **Coût API**               | ~$2-5 par workflow complet (PoC 5)                      |
| **Récupération d'erreurs** | Retry manuel en cas d'échec API                         |

### Ce qui fonctionne bien ✅

- Génération domain-agnostic (7 domaines testés)
- Fichiers réels exécutables (pas juste markdown)
- Validation syntaxique avant création des fichiers
- Support multi-langage (Python, Node.js, Java)
- Coordination inter-agents

---

## 📁 Structure du projet

```
MGL7320_AI_Assistant/
├── src/
│   ├── orchestrator/          # Coordination des agents
│   │   └── coordinator.py
│   ├── agents/                # Agents spécialisés
│   │   ├── requirements_engineer.py
│   │   ├── architecture_designer.py
│   │   ├── code_engineer.py
│   │   └── devops_agent.py
│   ├── tools/                 # Utilitaires (parsers, writers)
│   └── utils/                 # Configuration, logging
├── pocs/                      # 5 Preuves de concept
│   ├── poc1_requirements/
│   ├── poc2_architecture/
│   ├── poc3_code_generation/
│   ├── poc4_deployment/
│   └── poc5_end_to_end/
├── data/examples/briefs/      # Briefs de projet (7 domaines)
├── docker/                    # Configuration Docker
├── requirements.txt
└── README.md
```

---

## 📖 Documentation additionnelle

- [`pocs/*/README.md`](./pocs/) — Documentation détaillée de chaque PoC
- [`SETUP_GUIDE.md`](./SETUP_GUIDE.md) — Guide d'installation détaillé

---

## 📄 Licence

Projet académique — MGL7320, UQÀM, Automne 2025.

---

## 🙏 Remerciements

- **LangChain/LangGraph** — Framework d'orchestration d'agents
- **OpenAI** — API GPT-4
- **Prof. Laurent Magnin** — Encadrement et spécifications du projet

---

<div align="center">

**Dernière mise à jour :** Novembre 2025

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://python.org)
[![LangChain](https://img.shields.io/badge/LangChain-0.1+-green.svg)](https://langchain.com)
[![Docker](https://img.shields.io/badge/Docker-24+-blue.svg)](https://docker.com)

</div>
