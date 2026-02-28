# RAG - UniHelp: Advanced Agentic RAG Architecture

Un système hybride surpuissant de **Retrieval-Augmented Generation (RAG)** pour automatiser les secrétariats universitaires, avec une précision et un benchmark exigeant. Conçu pour pallier aux problèmes des LLM qui inventent des règles ou répondent à côté, UniHelp garantit la transmission stricte des informations basées *uniquement* sur les 31 documents officiels générés.

---

## 🏗️ Architecture Schema (State of the Art)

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

## 🧠 Les Techniques Avancées Implémentées (Pour viser 100% de Précision)

La majorité des RAG basiques plafonnent autour de 60-70% sur des sujets complexes administratifs. Nous avons poussé le curseur :

1. **Semantic Chunking adaptatif (`MarkdownHeaderTextSplitter`)** : La phase d'ingestion coupe intelligemment le texte selon les `# Titres` Markdown. Un chunk n'est pas coupé en plein milieu d'une phrase.
2. **Multi-Query Expansion (Multi-Hop) :** Au lieu d'utiliser la requête naïve souvent mal écrite de l'étudiant, Llama 3 génère silencieusement 3 variantes expertes pour chercher dans la base (une sémantique, une pour les sigles, une catégorielle).
3. **Recherche Hybride (Sparse + Dense) par RRF** : Utilisation conjointe d'EnsembleRetriever entre BM25 (Parfait pour les identifiants comme *CROUS, PSTAGE, VAE*) et ChromaDB (Parfait pour capturer le sens global).
4. **Agentic Router & Guardrails** : Avant même de chercher, la requête est analysée. L'Agent refuse le hors-sujet. Ensuite, le système est contraint via un "Chain-of-Notes" en JSON de vérifier ses propres sources (Output Parser). Mieux encore, il détecte s'il doit proposer un Modèle d'e-mail standard.
5. **Privacy par Isolation :** L'étudiant ne discute jamais hors contexte, garantissant l'alignement strict avec l'administration.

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
