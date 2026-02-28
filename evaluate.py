import sys
import json
from tqdm import tqdm
from retriever import UniHelpRetriever

BENCHMARK_QUERIES = [
    # Complex, Slang, Multi-Intent Evaluation Set (50 queries)
    ("c'est quoi le prix exact si je suis en l3 normale ?", "12_Frais_Scolarite_Modalites_Paiement.md"),
    ("est-ce que je dois payer la cvec meme si je viens d'algerie ?", "12_Frais_Scolarite_Modalites_Paiement.md"),
    ("je suis en master cb ca coute par an 2024 ?", "12_Frais_Scolarite_Modalites_Paiement.md"),
    ("comment payer ma scolarité en 3x sans me faire bloquer mon dossier ent ?", "12_Frais_Scolarite_Modalites_Paiement.md"),
    ("mon compte crous m'a sucré la bourse pcq y m'ont dit j'allais pas en cours...", "22_Reglement_Bourses_Sanctions.md"),
    ("combien de semaines je dois faire mon stage gratuit avant de reclamer mes 4 euros de tuteur ?", "10_Guide_Stages_Convention_Obligations.md"),
    ("comment envoyer mon ordonnance au prof pour mon arret d'hier au td ?", "06_Procedure_Justification_Medicale_Absence.md"),
    ("modele mail absence", "31_Modeles_Emails_Administratifs.md"),
    ("texte pour reclamation de copis svp prof s'est trompé ds ma somme", "31_Modeles_Emails_Administratifs.md"),
    ("demande certif modele etudiant deug", "31_Modeles_Emails_Administratifs.md"),
    ("quand est ce qu on a noel dans ce campus cette annee ?", "03_Calendrier_Academique_2024_2025.md"),
    ("les rattrapages se font en juin / juillet ou en septembre ici ?", "03_Calendrier_Academique_2024_2025.md"),
    ("le prof a cru j'avais copié, l ecran etait noir. je risque l'exclusion directe de tte la fac ?", "07_Organisation_Examens_Modalites_Controle.md"),
    ("au bout de 4 TD manqués sans mots du medecin c'est quoi le resultat ABI?", "05_Politique_Assiduite_Absences.md"),
    ("le reglement pour les vapoteuses ou iqos dans le batiment du secretariat", "04_Reglement_Interieur_Campus.md"),
    ("comment faire une césure ?", "27_Césure_Annee_De_Pause.md"),
    ("j'ai créé mon auto entreprise et le BVE valide ma pause d un an, je dois donner mes 100e de cvec ?", "27_Césure_Annee_De_Pause.md"),
    ("mon grand pere de plus de 60 ans peut il passer la VAE vu son experience pro chez peugeot ?", "24_VAE_Validation_Acquis_Experience.md"),
    ("quitte à faire un m2 je prefere qu'il soit par la VAE c qui le contact ?", "24_VAE_Validation_Acquis_Experience.md"),
    ("j ai perdu ma carte en L3 on me l'imprime gratos ? cb coute carte magnetique refaite", "19_FAQ_Generale.md"),
    ("je veux aller en L2 dans le groupe 4 car mon bus passe mais la secretaire a bloque, y a moyen si je lui prouve l'embauche ?", "19_FAQ_Generale.md"),
    ("est ce que le statut RSE me donne des points freebie ou c est juste une excuse des absences controle continu ?", "23_Guide_Etudiant_Salarie.md"),
    ("j'arrime un master l'année prochaine et mon patron rompt le doc da prentissage au 1er decembre", "21_FAQ_Stages_Alternance.md"),
    ("c où et avec qui je signe sur Pstage le document 3 parties ?", "10_Guide_Stages_Convention_Obligations.md"),
    ("erasmus annee pro en catalogne S5 date pour ielst DRI ?", "20_Erasmus_Mobilite_Etranger.md"),
    ("bourse de memoire m2 erasmus en espagne le fric du crous ca compte", "20_Erasmus_Mobilite_Etranger.md"),
    ("mon login eduroam et mot  de passe pour se connecter", "15_Charte_Informatique_WIFI_Campus.md"),
    ("telecharger naruto wifif de l'université hadopi loi ip", "15_Charte_Informatique_WIFI_Campus.md"),
    ("zone de silence absolu a la BU ?  a l etage ou en bas pres des livres ?", "16_Acces_Bibliotheques_Reglement.md"),
    ("comment m'inscri en escalade jeudi a cote de la BU avec les loisirs 20e ?", "26_Sport_Universitaire_SUAPS.md"),
    ("faut etre assidu en sport pour valider le UE et les 2 ECTS en L2 ?", "26_Sport_Universitaire_SUAPS.md"),
    ("les asssociations c est mon truc, l'UEE valorisation etudiant pompier mairie ?", "18_Vie_Asso_Clubs_Etudiant_Engagement.md"),
    ("syndicat elus CFVU si je manque epreuve ?", "18_Vie_Asso_Clubs_Etudiant_Engagement.md"),
    ("aide pour handicaptés chaise roulante ou pb dyxlesie y a le tiers temps rdv d avril ?", "17_Amenagements_Specific_Sante_Handicap.md"),
    ("SOS je dois prendre la pilule et voir le psy sumps gratuit", "17_Amenagements_Specific_Sante_Handicap.md"),
    ("je trouve pas l email de l assistance sociale du crous", "30_Annuaire_Contacts_Scolarite.md"),
    ("ou est ce guichet pour les trucs d orientations SOIO job pro ?", "30_Annuaire_Contacts_Scolarite.md"),
    ("urgence feu pompier sur le batiment securite pc 24 24", "30_Annuaire_Contacts_Scolarite.md"),
    ("je me suis pris un harceleur sur l'escalier, contact VSS email stop", "30_Annuaire_Contacts_Scolarite.md"),
    ("estce que les master 1 ont un cles c1 anglais gratuit a choper avant de sortir avec l attestation l3 ?", "28_Certifications_Langues_CLES_TOEIC.md"),
    ("c est remboursé par l ufr le TOEIC privee ?", "28_Certifications_Langues_CLES_TOEIC.md"),
    ("fresque  du climat et poubelles ou on tri en dd ?", "29_Engagement_Dev_Durable.md"),
    ("vendre d anciens livres a la recup et acheter de vtt ecolo solidaires ?", "29_Engagement_Dev_Durable.md"),
    ("caf apl boursiers welcome desk septembre d accueil visas des trangers ?", "14_Guide_Etudiants_Internationaux.md"),
    ("c ets une maladie super rare si mon doc signe son med c ets bon meme le lendemain 48h ? session  de rattrapge medical pour justifier ?", "06_Procedure_Justification_Medicale_Absence.md"),
    ("dites j'ai eu 9 , si j y vais et repasse le c c du semestre  on garde ma note d'avant ou juste la best of ?", "08_Modalites_Rattrapage.md"),
    ("j ai raté un UE compensé car l autre a eu 11, jsui obligée de le repasser y a  10 ???", "08_Modalites_Rattrapage.md"),
    ("Lien vers Mon Master j en e eu qu un je fais cv sur interne ?", "02_Procedure_Inscription_Master_2024_2025.md"),
    ("mon bac mention au lycee tres bien bourse aux merites !", "11_Aides_Financieres_Bourses.md"),
    ("chèque fnau argent immédiat du mois de janvier dossier avec la psy assistante , je galere ", "11_Aides_Financieres_Bourses.md")
]

def run_evaluation():
    print("🚀 Démarrage de l'Évaluation du Advanced Retriever (Multi-Query Hybrid RRF)...")
    try:
        retriever = UniHelpRetriever(top_k=5, pool_size=10)
    except Exception as e:
        print(f"Erreur d'initialisation du Retriever : {e}")
        sys.exit(1)
        
    metrics = {
        "total_queries" : len(BENCHMARK_QUERIES),
        "hit_at_1": 0,
        "hit_at_3": 0,
        "hit_at_5": 0,
        "failed_queries": []
    }
    
    print(f"Évaluation sur {metrics['total_queries']} questions complexes en cours...")
    
    with open("retrieval_metrics.txt", "w", encoding='utf-8') as f_out:
        f_out.write("====== UNIHELP: ADVANCED RETRIEVAL EVALUATION REPORT ======\n")
        f_out.write(f"Total Queries: {metrics['total_queries']}\n")
        f_out.write("Technique: Multi-Query LLM Expansion (3 routes) -> Hybrid Search RRF Fusion (BM25+Chroma) -> Top 5\n")
        f_out.write("===========================================================\n\n")

        for idx, (query, expected_doc) in enumerate(tqdm(BENCHMARK_QUERIES)):
            retrieved_docs = retriever.get_relevant_documents(query)
            retrieved_sources = [d.metadata.get('source', '') for d in retrieved_docs]
            
            f_out.write(f"--- Query {idx+1}/{metrics['total_queries']} ---\n")
            f_out.write(f"Query: {query}\n")
            f_out.write(f"Expected: {expected_doc}\n")
            f_out.write(f"Hits: {retrieved_sources}\n")
            
            if expected_doc in retrieved_sources:
                metrics["hit_at_5"] += 1
                if expected_doc in retrieved_sources[:3]:
                    metrics["hit_at_3"] += 1
                if retrieved_sources and expected_doc == retrieved_sources[0]:
                    metrics["hit_at_1"] += 1
                f_out.write("Status: ✅ PASS\n\n")
            else:
                metrics["failed_queries"].append((query, retrieved_sources, expected_doc))
                f_out.write("Status: ❌ FAIL\n\n")

        # Calculate Percentages
        t_queries = metrics["total_queries"]
        h1 = (metrics["hit_at_1"] / t_queries) * 100
        h3 = (metrics["hit_at_3"] / t_queries) * 100
        h5 = (metrics["hit_at_5"] / t_queries) * 100
        
        summary = (
            "================ SUMMARY METRICS ================\n"
            f"Hit@1 (First guess is correct)   : {h1:.2f}%\n"
            f"Hit@3 (Correct doc inside Top 3) : {h3:.2f}%\n"
            f"Hit@5 (Correct doc inside Top 5) : {h5:.2f}%\n"
            "=================================================\n\n"
        )
        print(summary)
        f_out.write(summary)
        
        if metrics["failed_queries"]:
            f_out.write("⚠️ FAILED QUERIES LOG:\n")
            for q, sources, expected in metrics["failed_queries"]:
                f_out.write(f"- Query: {q}\n   Expected: {expected}\n   Found: {sources}\n")

if __name__ == "__main__":
    run_evaluation()
