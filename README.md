# RAG - UniHelp: Advanced Agentic RAG Architecture

Un système hybride surpuissant de **Retrieval-Augmented Generation (RAG)** pour automatiser les secrétariats universitaires, avec une précision et un benchmark exigeant. Conçu pour pallier aux problèmes des LLM qui inventent des règles ou répondent à côté, UniHelp garantit la transmission stricte des informations basées *uniquement* sur les 31 documents officiels générés.

---

## 🏗️ Architecture Schema 

```mermaid
graph TD;
    A[Étudiant: Requête Informelle & Familière] --> B[Llama 3.3 : Router & Multi-Query Expansion]
    B -->|Hors Sujet| X[Arrêt: 'Je ne peux pas répondre']
    B -->|Intent Email / Info| C[Génération de 3 Sous-Requêtes Formelles]
    
    C --> D[ChromaDB Vector Store<br>Sémantique : HuggingFace E5]
    C --> E[BM25 Sparse Index<br>Mots-Clés Exacts : Sigles/Noms]
    
    D --> F[Reciprocal Rank Fusion - RRF]
    E --> F
    
    F -->|Top 5 Chunks Filtrés| G[Llama 3.3 : Generator]
    G -->|Prompt Expert + Guardrails anti-hallucination| H[📝 Réponse Officielle + Modèle d'Email généré si besoin]
```

---

## 🚀 Setup & Installation (3 Étapes simples)

1. Mettez vos variables d'API dans le fichier caché `.env` (déjà initialisé).
2. Installez les packages :
   ```bash
   pip install -r requirements.txt
   ```
3. Exécutez l'indexation (création des BD vectorielles et BM25, environ 1 minute) :
   ```bash
   python ingest.py
   ```

---

## 🖥️ Utilisation

### 1) Chat Interactif avec l'IA
Posez vos questions librement à l'Agent administratif.
```bash
python app.py
```

### 2) Lancer le Benchmark "Crash-Test"
Nous avons implémenté uń script massif (`evaluate.py`) avec **50 questions torturées et complexes**, utilisant du jargon très informel d'étudiant pour juger de la robustesse du système Multi-Query.
```bash
python evaluate.py
```
> Les résultats seront exportés automatiquement sous format texte dans : `retrieval_metrics.txt` !

---

## 📂 Architecture des Fichiers

- `data/` : Contient 31 documents Markdown riches et complexes générés.
- `.env` et `config.py` : Stockage sécurisé et transparent des clés API via dotenv.
- `ingest.py` : Script ETL pour le Chunking et l'Embedding avec HuggingFace.
- `retriever.py` : Logique de la Recherche Hybride RRF et du LLM Multi-Query Expansion.
- `generation.py` : Agent LLM final (Routing, Prompts stricts, Format JSON anti-hallucination).
- `evaluate.py` : Outil de Benchmark avec 50 exemples "Corner Case".
- `app.py` : L'interface Console (CLI) interactive. 
- `.gitignore` : Pré-configuré pour protéger l'architecture.
