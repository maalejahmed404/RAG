import os

data_dir = os.path.join(os.path.dirname(__file__), 'data')
os.makedirs(data_dir, exist_ok=True)

documents = [
    {
        "filename": "01_Procedure_Inscription_Licence_2024_2025.md",
        "content": """# Procédure d'Inscription en Licence (Année 2024-2025)

## 1. Dates clés
- **Ouverture des inscriptions en ligne :** 1er juillet 2024.
- **Fermeture des inscriptions :** 15 septembre 2024.
- **Période d'inscription tardive (avec frais supplémentaires de 50€) :** 16 septembre - 30 septembre 2024.

## 2. Pièces à fournir (Format PDF obligatoire)
- Pièce d'identité (CNI ou Passeport) en cours de validité.
- Relevé de notes du Baccalauréat (pour les L1).
- Relevés de notes de l'année précédente (pour L2 et L3).
- Attestation de Contribution à la Vie Étudiante et de Campus (CVEC) acquittée.
- Photo d'identité récente.

## 3. Étapes de la démarche
1. Se connecter sur le portail étudiant `intranet.universite-demo.fr/inscriptions`.
2. Saisir le numéro INE (Identifiant National Étudiant).
3. Téléverser l'ensemble des pièces justificatives.
4. Procéder au paiement des frais de scolarité par carte bancaire (paiement en 3 fois sans frais possible).
5. Validation par le service de scolarité dans un délai de 48h à 72h ouvrées.

**Remarque :** La carte étudiante sera à retirer au secrétariat de votre UFR à partir du 1er septembre, munie de votre certificat de scolarité.
"""
    },
    {
        "filename": "02_Procedure_Inscription_Master_2024_2025.md",
        "content": """# Procédure d'Inscription en Master (Année 2024-2025)

## 1. Conditions d'admission
L'accès en première année de Master (M1) est subordonné à l'obtention d'un diplôme national de Licence et à l'examen du dossier de candidature via la plateforme "Mon Master".

## 2. Calendrier d'inscription
- **Validation des vœux et résultats "Mon Master" :** Jusqu'au 24 juin 2024.
- **Inscription administrative principale :** Du 8 juillet au 30 septembre 2024.
- **Date limite d'inscription pédagogique (choix des options) :** 15 octobre 2024.

## 3. Démarches d'inscription administrative
L'étudiant admis doit finaliser son inscription sur l'intranet (rubrique `Mondossier-Inscription`). Les documents suivants sont requis :
- Diplôme de Licence (ou attestation de réussite).
- CV et lettre de motivation (uniquement pour les M2 sur sélection interne).
- Justificatif de domicile de moins de 3 mois.
- Attestation CVEC de l'année en cours.

## 4. Inscription pédagogique
L'inscription pédagogique est obligatoire pour pouvoir se présenter aux examens. Elle consiste à choisir ses Unités d'Enseignement (UE) optionnelles et libres. Elle se réalise exclusivement en ligne entre le 1er septembre et le 15 octobre. En cas de problème technique, contactez `scolarite-master@universite-demo.fr`.
"""
    },
    {
        "filename": "03_Calendrier_Academique_2024_2025.md",
        "content": """# Calendrier Académique 2024-2025

Le calendrier suivant s'applique à l'ensemble des licences et masters de l'Université, hors formations en alternance qui disposent d'un calendrier spécifique.

## Semestre Automne (S1, S3, S5)
- **Réunions de rentrée pré-rentrée :** Du 2 au 6 septembre 2024.
- **Début des enseignements :** Lundi 9 septembre 2024.
- **Vacances de la Toussaint :** Du samedi 26 octobre au dimanche 3 novembre 2024.
- **Fin des enseignements :** Vendredi 13 décembre 2024.
- **Période d'examens (Session 1) :** Du lundi 16 décembre au vendredi 20 décembre 2024, et du lundi 6 janvier au samedi 11 janvier 2025.
- **Vacances de Noël :** Du samedi 21 décembre 2024 au dimanche 5 janvier 2025.

## Semestre Printemps (S2, S4, S6)
- **Début des enseignements :** Lundi 20 janvier 2025.
- **Vacances d'Hiver :** Du samedi 22 février au dimanche 2 mars 2025.
- **Vacances de Printemps :** Du samedi 19 avril au dimanche 4 mai 2025.
- **Fin des enseignements :** Vendredi 16 mai 2025.
- **Période d'examens (Session 1) :** Du lundi 19 mai au samedi 31 mai 2025.

## Session de Rattrapage (Session 2)
- **Rattrapages Semestre Automne et Printemps :** Du lundi 16 juin au vendredi 27 juin 2025.
- **Jurys d'année :** 10 juillet 2025 au plus tard.
"""
    },
    {
        "filename": "04_Reglement_Interieur_Campus.md",
        "content": """# Règlement Intérieur de l'Université

Ce règlement s'applique à tous les usagers de l'Université : étudiants, personnels, et visiteurs, dans l'enceinte des locaux (bâtiments, espaces extérieurs, bibliothèques).

## 1. Respect des Personnes et des Biens
Tout comportement portant atteinte à la dignité et à l'intégrité physique ou morale des personnes (insultes, harcèlement, violences, discriminations) est formellement interdit et passible de sanctions disciplinaires, sans préjudice de poursuites pénales.
Les usagers doivent respecter les locaux et le matériel (ordinateurs, mobilier, laboratoires). Toute dégradation volontaire sera facturée à l'auteur des faits.

## 2. Accès aux Locaux
Les locaux sont ouverts du lundi au vendredi de 7h30 à 20h00 et le samedi de 8h00 à 13h00. 
La présentation de la carte étudiante ou de la carte professionnelle peut être exigée à l'entrée par les agents de sécurité.

## 3. Interdictions Spécifiques
- **Tabac et Vapotage :** Il est strictement interdit de fumer et de vapoter à l'intérieur de tous les bâtiments.
- **Alcool et Drogues :** L'introduction, la consommation, ou la détention d'alcool (en dehors des événements autorisés par la Présidence) et de stupéfiants sont rigoureusement interdites sur le campus.
- **Alimentation :** Il est interdit de manger ou de boire (sauf de l'eau dans une bouteille fermée) dans les salles de cours, les laboratoires, les amphithéâtres, et les espaces de la bibliothèque (hors espaces détente réservés).

## 4. Sécurité et Évacuation
Les consignes d'évacuation sont affichées dans chaque salle. En cas d'alarme incendie, les locaux doivent être évacués calmement et immédiatement vers les points de rassemblement prévus à l'extérieur. Il est interdit d'utiliser les ascenseurs en cas d'incendie.
"""
    },
    {
        "filename": "05_Politique_Assiduite_Absences.md",
        "content": """# Politique d'Assiduité et de Gestion des Absences

La présence aux Travaux Dirigés (TD), Travaux Pratiques (TP), stages, et évaluations (Contrôles Continus et Examens Terminaux) est **strictement obligatoire** pour tous les étudiants. La présence en cours magistral (CM) est fortement recommandée.

## 1. Règle des Absences
- **Trois absences injustifiées** dans une même Unité d'Enseignement (UE) pour les séances de TD ou de TP entraînent l'exclusion de l'étudiant à l'examen de session 1 pour la matière concernée. La note "ABI" (Absence Injustifiée) sera attribuée, ce qui vaut 0/20.
- Il est impossible de compenser des absences (justifiées ou non) en participant au TD d'un autre groupe, sauf accord exceptionnel de l'enseignant responsable.

## 2. Justification des Absences
Toute absence à un enseignement obligatoire ou à un examen doit être justifiée dans les plus brefs délais, et au plus tard dans les **5 jours ouvrables** suivant le retour de l'étudiant. 
Le justificatif doit être déposé en ligne sur la plateforme d'Assiduité (`absences.universite-demo.fr`) et un exemplaire papier peut être demandé par le secrétariat.

## 3. Cas des Étudiants Boursiers
L'assiduité des étudiants bénéficiaires d'une bourse sur critères sociaux (CROUS) est contrôlée de manière stricte mensuellement. Des absences répétées et non justifiées aux cours, TD/TP ou examens entraîneront la suspension immédiate du paiement de la bourse et potentiellement le remboursement des sommes déjà perçues depuis le début de l'année.
"""
    },
    {
        "filename": "06_Procedure_Justification_Medicale_Absence.md",
        "content": """# Procédure de Justification Médicale d'Absence

Pour qu'une absence pour raison de santé soit considérée comme "Justifiée" (ABJ), l'étudiant doit impérativement fournir un **certificat médical**.

## 1. Conditions de validité du certificat médical
- Il doit être rédigé avec l'en-tête du médecin, tamponné, signé, et daté.
- Il doit préciser explicitement que l'état de santé de l'étudiant nécessite une indisponibilité à assister aux cours.
- Il doit couvrir les dates exactes pour lesquelles l'étudiant a été absent.
- **Attention :** Un certificat médical ne peut pas être antidaté (il doit être émis au moment où vous êtes malade). Les ordonnances ou factures de pharmacie ne sont pas acceptées comme justificatifs d'absence.

## 2. Cas des maladies de très courte durée (1 jour)
Même pour l'absence à un seul TD ou à un contrôle continu de 2 heures, le certificat médical reste obligatoire (ou tout autre justificatif officiel : convocation administrative, de justice, etc.).

## 3. Étudiant Malade le Jour d'un Examen
Si un étudiant est malade le jour d'un examen terminal, il doit prévenir le secrétariat pédagogique le jour même par e-mail et transmettre impérativement le certificat médical dans les **48 heures**. 
L'étudiant sera alors noté "ABJ" (Absence Justifiée) et devra passer cette épreuve lors de la **Session de Rattrapage (Session 2)**. Il n'y a pas d'épreuve de remplacement organisée en dehors des sessions prévues au calendrier.
"""
    },
    {
        "filename": "07_Organisation_Examens_Modalites_Controle.md",
        "content": """# Modalités de Contrôle des Connaissances (MCC) et Examens

## 1. Types d'évaluations
L'évaluation des étudiants repose sur deux principes. Selon les filières et les matières, elle s'effectue par :
- **Contrôle Continu (CC) :** Devoirs sur table, exposés, rendus de projets, interrogations orales réalisés en cours de semestre.
- **Contrôle Terminal (CT) :** Examen écrit ou oral organisé à la fin du semestre pendant la période officielle des examens.

La formule de calcul de la note finale de chaque matière (ratio CC/CT) est validée annuellement par le Conseil d'Administration et est affichée au sein de chaque UFR en début d'année (au plus tard fin septembre).

## 2. Déroulement des Examens Terminaux
- Les étudiants doivent se présenter 15 minutes avant l'heure de début de l'épreuve.
- L'accès à la salle d'examen est rigoureusement interdit à tout candidat qui se présenterait après la distribution des sujets, ou en cas d'autorisation exceptionnelle, au plus tard **30 minutes après le début de l'épreuve**.
- La sortie de la salle d'examen, même temporaire, n'est pas autorisée pendant la première heure de l'épreuve.
- Sur la table d'examen, seuls sont autorisés : le matériel d'écriture, une bouteille d'eau sans étiquette, la carte étudiante et le matériel explicitement autorisé par le sujet (calculatrice non programmable si précisé).
- Les téléphones portables, montres connectées, et tous les appareils électroniques ou de communication doivent être **éteints et rangés dans les sacs**, eux-mêmes déposés à l'avant ou à l'arrière de la salle.

## 3. Fraudes et Plagiat
La fraude aux examens (anti-sèches, communication avec un tiers, utilisation de smartphone, falsification de documents) et le plagiat (copie de textes sans citer les sources, utilisation d'IA non autorisée pour les devoirs maisons) constituent une faute grave.
En cas de flagrant délit, l'étudiant est autorisé à poursuivre son épreuve en cours, mais un procès-verbal est dressé. L'étudiant risque des sanctions allant de l'annulation de l'épreuve à une exclusion définitive de tous les établissements d'enseignement supérieur français.
"""
    },
    {
        "filename": "08_Modalites_Rattrapage.md",
        "content": """# Informations Pratiques sur la Session de Rattrapage (Session 2)

La Session 2, souvent appelée "rattrapage", est organisée systématiquement chaque année, généralement au mois de juin/juillet pour les deux semestres. 

## 1. Qui peut aller en rattrapage ?
- L'étudiant qui a une moyenne semestrielle ou annuelle strictement inférieure à 10/20 peut se présenter à la session de rattrapage.
- Il a l'obligation de repasser **toutes les Unités d'Enseignement (UE)** non validées (note de l'UE < 10/20).
- Il ne peut **pas repasser** une matière d'une UE qui est elle-même "Validée par Compensation". (Si l'UE est validée par moyenne des matières, l'étudiant garde toutes les notes composant l'UE, même celles inférieures à 10).

## 2. Conservation de la meilleure note
Lorsqu'un étudiant se présente au rattrapage pour une matière, la note retenue in fine pour cette matière de contrôle terminal sera **la meilleure des deux notes** obtenues entre la Session 1 et la Session 2. 
*À noter : Dans certains diplômes, la note de rattrapage remplace totalement l'ancienne moyenne (CC+CT) de la matière. Les étudiants doivent vérifier l'affichage des MCC de leur filière.*

## 3. Inscription aux rattrapages
L'étudiant ajourné à la Session 1 n'a aucune démarche administrative supplémentaire à faire pour être inscrit à la Session 2. Il doit simplement consulter l'affichage des plannings de rattrapages de son secrétariat.

## 4. Absences aux rattrapages
Si un étudiant ne se présente pas à son épreuve de rattrapage (Absence Justifiée ou Injustifiée), sa note finale (Session 1 ou Session 2 selon la meilleure) sera conservée, mais aucune Session 3 ne sera organisée, y compris pour cause médicale.
"""
    },
    {
        "filename": "09_Obtention_Certificat_Releves_Notes.md",
        "content": """# Demandes d'Attestations, de Certificats et de Relevés de Notes

L'Université a dématérialisé l'essentiel de ses procédures pour la délivrance des documents administratifs aux étudiants.

## 1. Certificat de Scolarité
Le certificat de scolarité est le document attestant votre inscription administrative pour l'année universitaire en cours. 
- Il peut être édité ou téléchargé à l'infini directement depuis votre Espace Numérique de Travail (ENT), dans la rubrique "Mon Dossier / Édition de documents".
- Ce téléchargement devient disponible dès la validation complète de l'inscription (paiement et pièces justificatives incluses).

## 2. Relevés de Notes
Les relevés de notes font suite à chaque délibération de jury.
- Ils sont consultables provisoirement en ligne sur l'ENT.
- Le **Relevé de notes officiel**, validé par la Présidence avec un QR code d'authentification, est généré par la scolarité dans les 15 jours suivant le jury de rattrapage ou de fin d'année. Il est adressé par mail et conservé sur le coffre-fort numérique de l'étudiant.
- En cas de perte, il est possible d'envoyer un email à `scolarite@universite-demo.fr` avec une copie de carte d'identité pour en obtenir une copie (délai de traitement : 5 jours ouvrés).

## 3. Attestation de Réussite et Diplôme
- Dès le jury de fin d'année validant un diplôme diplômant (L3, M2), une **Attestation de Réussite au Diplôme** est éditée. Elle est à valeur juridique identique au diplôme définitif pendant une durée d'un an, et permet la poursuite d'études ou l'entrée dans la vie active.
- **Le Diplôme final (parchemin)** est imprimé sur papier spécial par le Pôle Imprimerie Centrale. Il est en général disponible l'année suivant l'obtention (environ vers février/mars de l'année N+1). L'étudiant sera notifié par email. Il pourra être retiré personnellement à la scolarité sur présentation d'une pièce d'identité ou envoyé par courrier recommandé (à la charge de l'étudiant).
"""
    },
    {
        "filename": "10_Guide_Stages_Convention_Obligations.md",
        "content": """# Guide des Stages et Conventions

Les stages en milieu professionnel permettent l'acquisition d'une expérience concrète et sont souvent obligatoires pour la validation de certains diplômes (L3 pro, Master).

## 1. La Convention de Stage
### Aucune expérience étudiante en entreprise ne peut commencer avant la signature de la convention de stage !
La convention de stage est un document officiel signé par 3 parties clés : l'Étudiant, l'Entreprise d'accueil, et l'Université (le représentant légal de l'établissement et le tuteur enseignant).

**Procédure (PSTAGE) :**
1. L'étudiant doit trouver son stage et un "enseignant-tuteur".
2. Il saisit en ligne les informations de l'entreprise et la nature des missions sur l'ENT (PSTAGE).
3. Le responsable pédagogique valide l'aspect "pédagogique".
4. Le secrétariat de l'université valide et met la convention à la signature de toutes les parties.
5. L'étudiant téléverse la convention signée avant son tout premier jour de stage.

## 2. Gratification
En France, selon la loi, tout stage d'une durée supérieure à 44 jours ouvrés (ou 308 heures de présence au total dans la même entreprise sur la même année scolaire) fait obligatoirement l'objet d'une gratification (rémunération). 
Pour l'année universitaire 2024-2025, le taux horaire de la gratification minimale est basé sur 15% du plafond horaire de la sécurité sociale (soit environ 4,35€ par heure). L'Université n'intervient pas dans ce paiement, c'est l'entreprise qui doit le verser directement.

## 3. Rapport de Stage et Soutenance
Les dates limites de rendu de rapport et les plannings de soutenance sont spécifiques à chaque UFR. Ils sont communiqués par les responsables pédagogiques en mars. 
En règle générale :
- Le rapport (format PDF) doit être déposé sur la plateforme Moodle dans l'espace "Dépôt des Stages", avec contrôle de plagiat automatique.
- Un exemplaire papier est à remettre au secrétariat si le tuteur l'exige.
- La soutenance est organisée en juin ou début septembre, en présence du tuteur enseignant et de l'encadrant en entreprise (qui peut participer en visio).
"""
    },
    {
        "filename": "11_Aides_Financieres_Bourses.md",
        "content": """# Bourses au Mérite, Bourses Sociales et Aides d'Urgence

L'Université et l'État déploient différents dispositifs pour soutenir les étudiants dans leur parcours d'études.

## 1. Bourses des critères sociaux (BCS) du CROUS
C'est l'aide principale de l'État pour les étudiants de moins de 28 ans inscrits dans l'enseignement supérieur. Le montant est défini sur la base des revenus des parents de l'étudiant et de son éloignement géographique, selon un barème de 8 échelons (0bis à 7).
- L'Aide permet l'exonération des droits d'inscription universitaires et de la CVEC.
- L'étudiant doit créer son "Dossier Social Étudiant" (DSE) entre le 1er mars et le 31 mai de l'année précédente sur le site `messervices.etudiant.gouv.fr`.

## 2. Bourses au Mérite
Elles s'adressent aux étudiants ayant obtenu une mention Très Bien à leur Baccalauréat, qui touchent l'aide au Mérite (en complément de la BCS) pouvant aller jusqu'à 900€ par an, pendant 3 ans sous réserve d'un bon d'assiduité dans les cours et de l'absence de redoublement.

## 3. Fond National d'Aide d'Urgence (FNAU)
Si vous êtes un étudiant confronté de manière durable ou ponctuelle (suite un vol, crise familiale, perte d'emploi des parents, accident) à une urgence financière menaçant la poursuite de vos études, vous pouvez solliciter une Aide Spécifique Allocation Ponctuelle ou Annuelle de l'université.
Il faut prendre un rendez-vous (urgent) avec l'assistante sociale du Crous pour constituer un dossier (contact: `social@crous-demo.fr`). L'université organise une commission tous les mois pour l'étude et l'attribution éventuelle d'un chèque ou d'un virement de financement immédiat d'urgence (allant de 200€ à plus de 2000€).
"""
    },
    {
        "filename": "12_Frais_Scolarite_Modalites_Paiement.md",
        "content": """# Frais de Scolarité 2024-2025 et Paiement

Droits d'inscriptions annuels (Fixés chaque année par le Ministère de l'Enseignement Supérieur).

## 1. Montant des droits (Universités publiques)
- **Licence, BUT :** 175 €
- **Master :** 250 €
- **Doctorat :** 391 €
- **Diplôme d'ingénieur (Rattaché au Ministère de la recherche) :** 618 €
- **Contribution Vie Étudiante et de Campus (CVEC) obligatoire pour tous :** 103 € (À payer sur la plateforme du CROUS avant même l'inscription universitaire, ce montant est destiné aux actions de la vie étudiante, sport, culture, prévention).

## 2. Étudiants Internationaux Extra-Communautaires
Conformément au cadre de « Bienvenue en France », les étudiants non originaires de l'Espace Économique Européen s'inscrivant pour la première fois en Licence ou Master devront payer des frais d'inscription différenciés :
- Licence : 2 770 €
- Master : 3 770 €
Des commissions d'exonération partielles de l'université ont lieu sur l'analyse de dossiers des meilleurs élèves pour les ramener au taux pour européens (175/250€).

## 3. Modalités de paiement
Plusieurs modes de règlement des droits (hors CVEC) s'offrent aux étudiants lors de l'inscription en ligne :
- **Carte bancaire en 1 fois :** Immédiat en ligne et très sécurisé.
- **Carte bancaire en 3 fois sans frais :** Ce n'est possible qu'avant le 10 octobre de l'année universitaire. Le 1er tiers est payé au jour de l'inscription. Le 2ème mois M+1, le 3ème mois M+2. (Attention, si une Carte Bleue vient à expirer avant la fin des échéances, l'Université bloquera votre ENT jusqu'à régularisation).
- **Virement bancaire professionnel :** En cas d'impossibilité de carte bleue. Le RIB universitaire est à réclamer auprès de la gestion comptable (`agent-comptable@universite-demo.fr`). L'inscription n'est effective qu'à la réception des fonds sur nos comptes, ce qui allonge les délais.
- En espèces : Non autorisé pour des raisons de normes comptables et sécurités sauf accord spécial de la régie comptable (pour tous montants ne dépassant pas 300€).
"""
    },
    {
        "filename": "13_Procedure_Reclamation_Note.md",
        "content": """# Procédure de Réclamation de Note et Consultation des Copies

Il est dans le droit de tout étudiant inscrit à l'Université de demander à consulter sa copie d'examen telle qu'elle a été corrigée, à la fin des semestres après la proclamation du Jury semestriel ou Jury annuel.

## 1. Consultation des copies
- Suite à la publication des résultats, chaque département d'enseignement universitaire organise des sessions de présentation formelles ou individuelles ou collectives en salle, dans les jours suivants la délibération.
- L'étudiant pourra consulter les annotations laissées par l'enseignant, pointer la source de ses erreurs et confronter son travail au corrigé du sujet de l'examen s'il a été mis à disposition.
- Aucune copie papier ou scan n'est retournée aux étudiants à la maison, ces documents restent légalement archivés et disponibles auprès du service central de scolarité pour le contrôle de l'État. L'étudiant ne peut pas photocopier l'examen lui-même, mais il peut prendre en note pour ses usages.

## 2. La Réclamation "Erreur Matérielle" (Note erronée)
L'erreur "matérielle" relève : 
- d'une erreur de compte de points par le correcteur lors de l'addition du barème (ou d'une question non corrigée / sautée).
- d'une erreur de saisie ou retranscription d'une note sur l'ENT/sur le relevé final par rapport à ce qui est indiqué sur la copie écrite manuscrite originale.

Dans ce domaine, un étudiant envoie rapidement un email (avec toutes les précisions de son numéro étudiant, l'UE, le chargé de cours concerné de l'examen et du constat formulé) au coordinateur et secrétariat de parcours, **dans un délai de garantie légale courant souvent jusqu'à 3 jours post affichage des résultats définitifs**. Le chargé modifiera rapidement.

## 3. Contestation Pédagogique (Souveraineté des jurys)
Le jury et l'enseignant évaluateur sont "souverains" sur leurs choix de notes et leurs critères de qualités intellectuelles ou de démonstration d'acquis de compétence, aucune contestation pédagogique ne sera reçue et traitée (dire "je mérite plus de point pour cette réponse"). Aucune nouvelle correction ne pourra être autorisée sauf décision directe du Président de l'Université pour de graves vices de procédures en matière de respect des règlements sur les méthodes de calcul.
"""
    },
    {
        "filename": "14_Guide_Etudiants_Internationaux.md",
        "content": """# Bienvenue : Guide d'accompagnement des Étudiants Internationaux

Le pôle "International" et notre Direction des Relations Internationales (DRI) de notre Université accompagnent et guident tous les nouveaux arrivants d'origines extra-communautaires et communautaires pour que leur transition à la vie française soit la meilleure.

## 1. Semaine de Guichet Unique ("Welcome Desk")
La dernière semaine d'Août et la première semaine de Septembre, nous ouvrons un forum unique (au bâtiment de la bibliothèque centrale) avec de très nombreux de nos partenaires locaux extérieurs :
- La Caisse d'Allocations Familiales (CAF – pour les aides aux logements APL)
- L'Assurance Maladie (CPAM - pour s'affilier gratuitement à la sécurité sociale via le site etudiant-etranger.ameli.fr).
- La Préfecture pour la gestion rapide de la Titres de Séjour et VLS-TS
- Une banque permettant des ouvertures gratuites de RIB.
- Action Logement (Visale – garantie étatique locative quand on n'a pas de garant en France). 
Il est obligatoire de passer lors du premier jour à ce guichet "Welcome Desk" afin de récupérer de très nombreuses plaquettes, et de demander de vous accompagner avec l'un de nos tuteurs étudiants-étudiants (le programme « Buddy-System » pour aider à prendre ses repères).

## 2. Logement Universitaire Crous
Nous réservons quelques chambres aux boursiers internationaux. Pour tout le reste, la demande s'établit en mai/juin sur la plateforme « trouverunlogement.lescrous.fr ». Un des premiers réflexes depuis votre pays d'origine : faites toutes ces requêtes longtemps en avance.

## 3. Accompagnement DELF (Diplôme d'Études en Langue Française) linguistique et culturel (Le Centre des langues)
Il est organisé pendant l'été une Summer-School "Cultures Francophones et FLE" de perfectionnement en Français (coût attractif de 300€) étalé sur 3 à 4 semaines en août pour avoir le B2 ou le C1. Les étudiants y travaillent autant la grammaire, la conversation française que la connaissance sur le comportement académique "à la Française".
"""
    },
    {
        "filename": "15_Charte_Informatique_WIFI_Campus.md",
        "content": """# Charte Informatique Universitaire et Accès au Réseau Wifi (EDUROAM)

L'Université fournit gracieusement aux étudiants des ressources informatiques étendues en vue de promouvoir un bon espace de suivi numérique pour le bon progrès de la poursuite de leurs formations de Licence-Master-Doctorat. L'utilisation et les usages de tous ces ressources et systèmes l'imposent dans le cadre d'un suivi très strict d'une "Charte du de Bon Usage Informatique" à signer chaque année numérique.

## 1. Respect des Droits Informatiques (Législation HADOPI)
Au moyen de la connexion Wi-fi universitaire, la direction du DSI garde la faculté juridique (en tant que fournisseur/hébergeur temporaire des flux de ses domaines internes / IP de l'université) de traçabilité pendant 1 an en coopération des services judiciaires de l'État :
- Il est purement ILLÉGAL d'utiliser un Torrent / Peer-2-peer pour le téléchargement d'œuvres cinématographiques ou privées contrefaites soumis aux Copyrigt ou des œuvres de la propriété de de la culture. 
- La navigation et la promotion en matière politique d'attaques terroristes, des images inappropriées de violences graves est illégal.

## 2. Fonctionnement du Réseau Wi-Fi "EDUROAM"
Le Wi-Fi (réseau sans fil sur chaque amphithéâtre et BU du site de ce lieu) s'appelle « Eduroam ». C'est est un service global européen, et par ce nom il garantit la couverture internet partouz mondialement en partenariat sur chaque bâtiment de recherche affiliée ! Si un jour en voyage Erasmus chez des collèges en université d'Écosse ou Pologne vous vous connectez à Eduroam, cela va fonctionner avec votre simple mail étudiant de chez nous.

**Comment se connecter dans l'Université la première fois? :**
- Réseau SSID à choisir depuis les configurations : `eduroam`
- C'est votre E-Mail Numérique Complet et complet de l'université : Prenom.Nom@etudiant.universite-demo.fr qu’il faut mettre en nom de l’identité (utilisateur). 
- Sécurité en protocoles EAP TTLS + PAP et pour l'authentification avec le même mot de passe que l'ENT habituelle pour "Mon Dossier / Ma messagerie de mail Zimbra".

## 3. E-Mail Universitaire Zimbra
Chaque étudiant membre se dote alors obligatoirement de son mail "étudiant" géré en Zimbra dès le tout 1er enregistrement de la fiche administrative du 1e Août à la scolarité en cours. **Cette unique adresse universitaire EST l'unique, la SEULE boîte légitime.** Toutes les correspondances des tuteurs profs ou annulation d'examens passeront ICI. Tous étudiants devront régulièrement y veiller. Vous ne pouvez plus dire "je ne savais pas" si c'est communiqué sur votre zimbra par info.
"""
    },
    {
        "filename": "16_Acces_Bibliotheques_Reglement.md",
        "content": """# Guide de la Bibliothèque Universitaire (BU) et de Ses Espaces

La BU regroupe sur plusieurs milliers de mètre carrés et sur 3 trois grands étages des fonds et des ressources considérables et numérisés de l'ensemble d'enseignements, y compris l'usage de salles de lectures avec ou sans isolation sonore, d'ordinateurs en liberté et des salles de travail à travaux groupes isolés phoniquement.

## 1. Heure d'Ouverture et Inscription et Modalités

Horaires : 
Lundi à Jeudi de 8h am à 21H30 pm.
Vendredi: 8h00 - 19h00 
Samedi en période courantes : 9H00 à 17H00
Ouvertures Nocturnes pendant les "Grosse Quinzaine des Examens d'hiver Toussaint": Rallonges garanties chaque jour jusqu'à 22H00 les soirs. 

L'accès s'utilise automatiquement sur le scan simple physique de la carte Étudiante de de cette année pour rentrer (Tourniquet devant l'accueil) où le prélèvement d'un emprunt passe aussi grâce au code Barre.

## 2. Service "Affluence" ou application portable
Pour connaitre le statut du flux en pourcentage ou réserve ses chaises sur salles "Bulleur de Groupes" de travail pour faire son oral (4-5 étudiants devant un TBI ou mur blanc de projection pour faire présentation groupe sans stress), il faut obligatoirement télécharger sur la PlayStore "L'App de L'Université / Affluences".  Rien de très dur et toutes disponibilités sera connues pour 30 jours à très l'avance de prévoir sur place ou chez soi !

## 3. Comportement des Bruits (Zonier Couleurs de de La BU)
Respects strictes de concentration: 
- Zone Vertes (au RDC ou Rez de Chaussée) : Murmures modérées ou bruits d'échanges au bas niveaux. C'est l'espace "Décontraction / Échanges " à la BU de près l'Espace des magazines en actualité et revues du Press-Reader (cafeteria avec fontaines eau toléré). 
- Zone Jaune (Étage 1): Calme très Requis. Travaux en Solo, avec cliquetis d'ordinateurs/claviers discrets acceptés et de quelques pages et crayons.
- Zone Rouges ou Salle "Silence Strict" (Étage 2 Total): Tout y est fait de pure concentration silencieuse monacale de concours. On y marche avec petits feutres. Chuchoter et clavier bruyants punis ou expulsion immédiate sur refus pour d'autres étudiants (casque avec micro sans sons audibles extérieur accepté ou boucles oreilles pour étudier).
"""
    },
    {
        "filename": "17_Amenagements_Specific_Sante_Handicap.md",
        "content": """# Service Santé et Accompagnement Etudiant / Accueil des Étudiants en Situation du Handicap

Le « SSE » (Service de la Santé des Étudiants) ainsi de même que « la Mission du Handicap Universitaire » gère ces actions principales. Tout le temps, gratuits et de toute confiance (secret du profil médical, de diagnostic d'invalidité et droit du Patient de Santé garanti strict à 100%), aucun des autres formateurs/employés n'auront accès ces éléments. 

## 1. Dispositifs du Handicap des Examens et Parcours d'enseignements ou Maladie longue durée ou Trouble Dys. (Tiers - Temps) :
Un parcours des études peut s'aménager pour une condition provisoire (bras cassé empêchant écriture des copies terminales sur un mois) ou longues persistantes (Trouble Autistes, troubles Dyslexique / Dysgraphique, surdité et handicaps des fonctions motrices majeurs, Dépression...). 
Pour valider et garantir le droit le à son aménagement obligatoire dans ses TD ou les copies d'amphi :
Il faut formuler depuis septembre une demande pour avoir sa fiche ("Fiche Amenagement Exam RASE" : pour valider son Tiers-Temps des temps de rallonge de 33% supplémentaire à des épreuves normales d'exam), ceci pour des outils ou ordinateur spécifiques / présence d’un autre pour vous écrire sur copie en secrétariat sous dictée). Tout est vu avec un docteur agréée du pôle dans une réunion physique en privé en consultation à prendre (Rendez-vous Doctolib interne via l'ENT) avant le premier Novembre pour être applicable sur sa session d'hiver n°1. Les directeurs n'ont que obligation d'appliquer. 

## 2. Le suivi Médicale, Psychos, Soin sexuels ou Dentiste et Consultation pour un rien. 
Sur le village central universitaire en rdv gratuit et public (Service médecine, Infirmier, psychologie...), il vous est disponible toutes la journée 5/7 j d'accès vers un accueil écoute médicale (Pilules urgence lendemain gratuite en rdv urgent à obtenir ou en test des Maladies de transmissible IST/MST et Dépistages à un Labo-mobile le jeudi...). Du soulagement sur conseils psy d’une petite dizaine d'écoutes de burnouts/duels familiales de jeunes d'étudiants d'un cursus compliqué aux stress / à des vaccinations gratuits contre le DT.Polio aux dentistes et les ophtalmologues en RDVS... Ce site est tout gratuit par l'action de son Assurance sécu du CPAM et par la contribution CVEC que de vous payez lors de l'enregistrement de l'inscription ! 
Ne restez " JAMAIS avec et pour des maux non soignés", on est pour ça sur place : Contact Numéro Urgences : 01 02 03 04 05 ou par email `sumpss-sante@universite-demo.fr`
"""
    },
    {
        "filename": "18_Vie_Asso_Clubs_Etudiant_Engagement.md",
        "content": """# Vie Étudiante - Les BVE et Associations, Valorisation d'engagements. 

Le service/Département de BVE (Bureaux Vida Etudiante), gère avec son fonds de millions FSDIE des allocations en moyens d'aider à toute demande du monde associative universitaire (+ 51 associations étudiantes actifs qui dynamiques de façon créateurs vos quotidiens d'année: Radio locale, Clubs Théâtres/Jonglage ou Association Informatique E-sport de l’étudiant et sans mentionner pour ses très nombreux BDE étudiants ou Bureau des Étudiants des disciplines du Droit/Psycos). 

## 1. Rejoindre la vie Association : de A à Z.
On compte aujourd'hui très souvent le recrutement au travers les "Villages et Festivals Des Associations" : Chaque début sept le mercredi/Jeudi d'une vaste et immense tente ouverte/Forums aux centres en pleines herbes où de tous vos collègues présenteront sur leurs stand de petits affiches pourquoi il est sympa leur projet/actions (Cinéma club, humanitaire des paniers d’épicerie étudiante ou le club Oeno de géographie...). Tout pour briser à très vite cette "Glacée première fois seule pour se faire amis » et sortir de vos murets !

## 2. La Valorisation "ENGAGEMENT ETUDIANT" ou UEE optionnelle : Obtenez son Bonus par une note / l’Acquis des compétences (Crédits ECTS).
L'Université est la loi (Code d'Education) favorise grandement dans ses règlements de faire profiter à un bénéfice formel : Tous ou d'aucune l'étudiants s'engageants très sérieuses au bénévolats dans sa Mairie , aux pompiers (sapeur et jeune de la caserne), au Réservistes de notre armée ou à ceux en de Service Civique, Ou même Président d’Association Campus, Vous avez Droit un crédit "Valorisation De Option L'engagement":
Ceci signifie, de ce faire reconnaitre tout de les acquis (Leadership.. / Responsabilités gestion... communication…) sous la base du dépôt en début D'année Janvier de constitution un "Dossiers Projet", qui permet du coup - sous la preuve et rapport écris ou et validation par tuteur de votre expérience à avoir un note ! (souvent 18/20 voir +). Une note bonus Option ou valide vos UEs Libres / voir dispense pour la "mineurs Transversales" par dispense ! Renseignés sur "Mon Dossier/UE Option / BVE". 

## 3. Dispositif de "Rattrapages Spécifique Engagements Représentants Elues (Étudiants CA/CEVU)"
Des Conseils du CA ou CFVU de direction à l’Université demandent d'avoir tous du jeunes étudiants en de la liste Syndicale votants aux réunions avec tout président. Ceci requiert bcp temps d'investissement politique aux horaires scolaires... Leurs Absences est d'offices "Excuses de Pleins Droits d’office" sur de simples lettre de Convocation Président, ils ont garanties du dispositif MCC (aménagements session fin d’année sur de nouvelles épreuves si absent d’exam).
"""
    },
    {
        "filename": "19_FAQ_Generale.md",
        "content": """# FAQ de la Scolarité
Voici les questions les plus fréquentes posées au secrétariat.

**Q: J'ai perdu ma carte étudiante, comment faire ?**
R: Vous devez déclarer la perte sur votre ENT rubrique mon profil. Vous pourrez obtenir gratuitement une attestation papier. Le remplacement par une nouvelle carte plastique est facturé 15€ payables via le formulaire de réédition sur votre ENT. Le délai est de 1 semaine.

**Q: Quand et comment recevrai-je mes codes d'accès Wi-Fi et ENT ?**
R: Sous 24h après le paiement complet de votre inscription (ou de la validation par la scolarité pour les boursiers), un mail est envoyé sur votre adresse email personnelle renseignée sur Parcoursup/MonMaster. Ce mail vous permet de configurer votre mot de passe et d'activer votre adresse `prenom.nom@etudiant.universite-demo.fr`.

**Q: Je souhaite changer de groupe de TD, est-ce possible ?**
R: Le changement de groupe de TD est fortement limité pour des raisons de normes de sécurité en salle et d'équité. Il n'est possible que s'il est justifié par : un contrat de travail de plus de 10h/semaine avec justificatif horaire (fiche de paie + contrat), un engagement de sportif de haut niveau, le statut d'étudiant salarié, des raisons médicales graves avec rdv récurrents justifiés, ou encore de temps de trajet très démesuré attesté. Si accordé, vous faites un mail au secrétariat ou faites un échange de place en bilatéralité de signature de transfert accordées du nom de l'enseignant de responsable avant les fins septembre. 

**Q: Mon attestation CVEC est erronée ou je me suis trompé dessus, puis-je la modifier ?**
R: L'université ne peut rien modifier sur la CVEC, qui dépend du réseau CROUS / CNOUS, rattaché sous un autre établissement d'état distinctes ! Contactez les via leur Formulaire du meservices.etudiant.gouv.fr pour toute rectification des sommes sur ça !
"""
    },
    {
        "filename": "20_Erasmus_Mobilite_Etranger.md",
        "content": """# La Mobilité Internationale (Service DRI - Étudier à l'Étranger)

Si un jeune a une simple curiosité d'aller d'ouvrir ses ailes à l'autre d'au-delà les limites d'océans et de de frontières, il en va pour sa scolarisation via de nombreuses opportunités (dont la major : Le Programme de la Bourse/Financement Européens de ERASMUS + ). 

## 1. La Période des Demandes d'Affectations Erasmus (au 1e Semestre de l'Année N-1)
Vous êtes de niveaux L2 ou en un M1, donc d'organiser tous vos dossier candidatures pour sa 3eme ou M2 de départ de l'année d'après sur votre site portail : 
- Toutes choses se joue à une année complète très en avances ! Explication: pour un étudiant partent en L3 en Semestre 5 d'hivers 2025 vers de l’Irlande, le dossier et le Test Niveau d'anglophone du langues IELTS /TOEIC, le recueil de lettre de bonnes motivation et les "Choix 3 Vœux en Destination", se commence et sera clôturées fin Novembre ou début de la Février 2024 (l'année d'avant) !
- Ne vous y penchez ni intéresser dessus trop de jours juste le mois précédent le départ, sous la certitude d'être d'avance purement un refusés sec du secrétariat DRI par les closes dates des closes. !  

## 2. Financement Erasmus Bourses Aide
Tous d'une subvention seront possibles et géré sous la DRI aux mobilités. Le forfait de Bourse ou subventions Régions et les Aide d'État. Ce barème et sa montant donne accès de près des :
-  Moyennes variables selon les critères coût de vie du zone de du les Pays (Group de Pays très Chère 1 : Danemark et de Pays-Bas, de 450 à +600 Euro /  Groupe 2 & 3 des Pays d'Eu de vies économiques moins haute de : Grèces, au De Portugal, ou l'Europe d'Est ... 300 par Euros / par Mois de départ en tout plus ou et cumulatifs sur si des Criteres BCS de boursier sont avérées du jeune!). 

## 3. Le Processus du retour "Contrat et Contrats études (Learning-Adgreements)"
Toutes les études passés sous et avec notre l'accord pédagogiques "Erasmus" et sous ces notes passées de votre faculté Partenariats Hôtes en étranger vous feront d'obtenions en validations sur ce Diplômes National et Français équivalents (Le système De Transfères par de Crédit Européens :  "ECTS").  30 crédit en Espagne du premier semestre en S5 vont faire validation ici dans un jury final pour valider tes vos acquis diplômes de licence 3. 
Si le Learning-Adgreements ne fut signé du coordinateur prof principal français, aucune des crédits et de Bourses ne vous seront reversés et ou octroyer pour vous passer années. 
"""
    }
]

for doc in documents:
    with open(os.path.join(data_dir, doc['filename']), 'w', encoding='utf-8') as f:
        f.write(doc['content'])

print(f"Generated {len(documents)} markdown documents in {data_dir}")
