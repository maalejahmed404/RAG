from generation import UniHelpGenerator
import sys

def main():
    print("🎓 Bienvenue sur UniHelp - Votre Assistant Administratif Avancé")
    print("Tapez 'quitter' ou 'exit' pour sortir.\n")
    
    try:
        generator = UniHelpGenerator()
    except Exception as e:
        print(f"Erreur d'initialisation (Avez-vous lancé ingest.py ?) : {e}")
        sys.exit(1)
        
    while True:
        query = input("\n📝 Votre question étudiant: ")
        if query.lower() in ['quitter', 'exit', 'q']:
            break
            
        print("\n⏳ Traitement en cours (Agentic RAG)...")
        response, docs = generator.generate_response(query)
        
        print("\n-------------- RÉPONSE OFFICIELLE --------------")
        print(response)
        
        print("\n[ Sources consultées ]")
        for idx, doc in enumerate(docs):
            source = doc.metadata.get('source', 'Inconnu')
            print(f"   ► {source}")

if __name__ == "__main__":
    main()
