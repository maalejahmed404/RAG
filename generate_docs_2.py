import os

data_dir = os.path.join(os.path.dirname(__file__), 'data')
os.makedirs(data_dir, exist_ok=True)

documents = [
    {
        "filename": "21_FAQ_Stages_Alternance.md",
        "content": """# FAQ - Stages et Alternance (Contrats de Professionnalisation ou Apprentissage)

Voici les réponses aux questions fréquentes sur la professionnalisation.

**Q: Puis-je faire mon stage avant le début officiel de mon année universitaire ou pendant l'été de ma L2 ?**
R: Juridiquement non. Une convention de stage ne peut être éditée et couvrir que la période se situant strictement dans le calendrier universitaire de l'année en cours (soit du 1er septembre de l'année N, au 31 août maximum de l'année N+1). Une exception est tolérée pour les Césures (voir réglementation de la Césure).

**Q: Mon tuteur entreprise veut rompre mon contrat d'alternance après 3 mois, que se passe-t-il pour mes études ?**
R: La rupture de contrat d'apprentissage ou de professionnalisation n'entraîne pas l'exclusion de la formation. Vous disposez légalement d'un délai (jusqu'à 6 mois selon décision du CFA) pour retrouver un employeur ou bien basculer sous le statut initial d'étudiant classique en formation initiale (sous réserve de payer les frais de scolarité dus). Contactez immédiatement votre responsable pédagogique de formation alternée.

**Q: J'ai un job étudiant l'été de 2 mois, puis-je le faire un passer pour un "Stage Obligatoire" ?**
R: Non. Sauf s'il donne exceptionnellement lieu à un réel contrat spécifique (ou avenant) pour la mission validée pédagogiquement par le professeur titulaire de ce projet et à qu'une convention de stage aura pu être validée préalablement aux premières journées avec un véritable rapport de missions, comme tous les élèves.

**Q: Mon stage donne lieu à une gratification de chaussette ou ticket restaurant de l'entreprise, mais pas d'indemnité d'argent fixée de 4,35€/h , est ce légal ?**
R: Non, jamais au-delà de deux mois (44 jours consécutifs de de présence dans les locaux). La rémunération ou indemnisation numéraire reste obligatoire de la part même d'une association. 
"""
    },
    {
        "filename": "22_Reglement_Bourses_Sanctions.md",
        "content": """# Règlement des Sanctions et Retraits des Bourses d'État

En acceptant le versement de la bourse sur des critères sociaux (BCS) du CROUS, l'étudiant s'engage à être assidu pour l'intégralité de son parcours académique : cours magistraux, aux TD, ou TP, et tout autant aux contrôles continus de examens et finaux.

## 1. Obligation de présence et de notation
Un boursier n'a pas le droit à l'absence répétée injustice par un certificat pour une raison de confort ou "d'oubli". Il n'a pas non plus le droit de rendre des \"copies blanches\" sciemment ou d'obtenir la note "ABI" (Absents injustifiés) en toute délibération d'examen majeur, et s'y faire défaillant sans se rendre à la session 2 de ces mêmes examens.

## 2. Processus de Signalement et Retrait de la Bourse
La Direction de Scolarité transmet automatiquement et tous les deux mois au Ministère de tutelles / CROUS la listes numériques précise des "Étudiants Défaillants Boursiers (EDB)". 
- À la première notification d'une absence persistante et aux contrôles finaux manquées, ou suspension "immédiate", suivi du de gel préventif du compte virement sur l'année. 
- Au terme d'un processus définitif de vérification (S2), le CROUS émet un de Titre de de perception légal "d’Exigence de Remboursement" adressés (Trésor Public État) de tout ou l'entièreté des bourses ou frais déversés (jusqu'à 6000 Euros réclamés par lettres de huissier fiscal à sur les parents pour recouvrer l'argent public et volées de sa destination ou à vous). 

Seules les raisons médicales très grave au hôpital justifie une vraie demande d’interruption volontaire d'études !
"""
    },
    {
        "filename": "23_Guide_Etudiant_Salarie.md",
        "content": """# Le Régime d'Enseignement et de Statuts "Étudiant Salarié"

Afin de pouvoir articuler de financer vos de l'études de son quotidien sans s'empêcher purement pouvoir réussir sa réussite étudiante/et un l'intégration, l'Université propose de reconnaitre l'acquis un statut particulier et administratif dit « RSE Étudiant Salariées ».

## 1. Conditions d'égibilité (Les Preuves et Dossiers)
Il faut obligatoirement cumuler un travail régulier sur contrats avec l’accomplissement ou d'horaires fixes (ou de de nuit) :
- Être détenteurs sur preuve d'un contrat salarié "CDI /  CDD de à minima à 15H de de moyenne minimale au travail par les Semaines" et ou de + plus de 120 heures sur les périodes du semestre courant par l'Université. 
- À fournir à des scolarité UFR avant les 1e ou et mi-octobre maximum à la Direction Scolarité de sa faculté ses l'ensemble fiches et avenants de de contrats signés et valides d'horaires.  

## 2. Avantages accordées aux Étudiant avec de Salariats
Dès de votre "Carte d'Étudiant mise et à de jour RSE et tamponnées de d'un macaron : "Dispense ASSIDUITE"": 
- Dispenses strict des de de pénalités d'absence des TD et TP sur justification incompatibilité aux heures. (La note CC - Contrôle Continus ne s’applique plus et n’est pas au zéro "0". L'étudiants n'est jugé que lors de au jour d’examen final à hauteur la de "100%" CT ! Parfois il lui est de proposés des TD soirées avec le SUED de l"Education par les distances ! )
- Les Étudiants de du statuts sont autorisées de ne passer aux épreuves que l'optionnel de Rattrapages - SESSION 2 d'office pour sans passer au semestre s'ils de l’ont justifiés en amont. !
"""
    },
    {
        "filename": "24_VAE_Validation_Acquis_Experience.md",
        "content": """# Validation des Acquis de l'Expérience (VAE) et des Études Professionnelles. 

La toute VAE permet un toute personnes de, un n'importe âge de ou situations salariales, d'avoir de l'obtentions officiel ou partielles des Titres/Diplôme National sur Université : (Licences/ Master), aux l'unique simple et la vues pour de d'avoir des "acquis", ou les fruits d’une solide et forte vraie "l'Expérience professionnelle terrain" .

## 1. Les Principes Légales d'un de de de ses Processus de 
Il de de faire de requérir d'au de d'au de tout moins un de Un 1 au années pleins, en dans un poste en rapport du niveau à les connaissances de du du aux domaine des disciplines visées. (Exemple, on ne peux VAE et pour au une et Licence  des "Lettres Classics de" si l'on fut simplement en  les employés au commerce / logistiques ). 
Le du Parcours demande la la à préparation dans livret très de conséquents des compétences - d’environ et + 100 de de et preuves très écrites et page aux de (Livrets / 2 VAE) 

## 2. L'Examen ou Les et Évaluations devant sur du et de Juris!
Le Le Les candidats final de passe son en lors et "soutenance très oral devant et" avec les professeurs directeur la universitaires et à professionnels ! Le Le du "Jury la du VAE" du peux alors en "valider Totalité un des sur master au du VAE entier ! (Et donc delivrance de ce du Diplome gratuit et comme sans la suivi très cours ! ), Soit " en les Valider De De partiels / Partielles " (Un ou le De 2 bloc d'UE sont aux donnés "et de / un restes des les et l'étudiants viendra à se faire en inscrire" pour la à réussir les en examens de manquants des sur l'années !).
Contact au Cellules de REPRISE AUX ÉTUDES  : `fc-vae@universite-demo.fr`
"""
    },
    {
        "filename": "25_Reorientation_Transfert_Dossier.md",
        "content": """# Se Réorienter - Transferts "Les de et Dossiers vers des Autres Universités Universitaires "  de 

Les parcours étudiantes ne vont de pas au ou aux parfois sont au jamais toutes tout toujours tout droit - de l’Ligne un droite! . IL est très commun un  l'étudiants se questionnent en Janviers pour et  l'ou "Si j’me Trompé au la filières ou des De à la de des Études" 
L'université a de en et des la solutions en à tout "la au réorientation". 

## 1. Le Changements et/ou La de de la au "Réorientations de les Interne et " au Semestre (Dès à S2!)
Pour a pour les du des élèves ou des inscrits  aux (en en sur des L1) ne au ayant de d'ou aux l'pas et du fait tout le bon un un ou sur choix la De dès de "septembre" de de l’on et de l'. Une passerelle à est dites ""Le de DU un la du sur Rebonds et des " s'est de organise les de Novembre ! Un un l'Étudiants des (en psycho L1  par la exemple ou et) de peux et faire l" "au les la son De changements en de sur Licence en 1 de la Histoire-géo au dès sur l'Janvier et pour à passer au Semestre 2 de  du 2 dans au l’autre sa sa faculté de internes de . Voir le au SOIO (Service et de d'orientations Universitaire ) !. 

## 2. Transferts "au La De Départ et vers  " vers à d'autres une autres au l "les Université / Établissements l'".
Si au de le jeune va se l'ou et s'inscrires ! à Un Une autre autres d'un de ses Université l'en France aux ! l" l’ de la à "Le de la Transferts la de et Des les et La Scolarité " un est au de Obligatoires - à de à l" : Il la le et faut l au "QuitTus un de à" ou et de la Bibliothèque de qui (la de de preuvent à l'qu’aucun un ou livre au de et empruntes à l’un un nes ne à et soit un à au plus en la dus en ! au ), L" "La et demande Des de Dépôts et Transfert la de sur à l’Outils la en e-candidatures de l’la des université de accueil en. ! " . l 'L'université de et originelle " envoie la à numériquement un l' de Le la l'Entièreté du aux Des et Du Les La de du à la Les notes au / le au "Dossier au National sur ".  
"""
    },
    {
        "filename": "26_Sport_Universitaire_SUAPS.md",
        "content": """# Maintien de la Forme - SUAPS (Service Universitaire des Activités Physiques et Sportives)

L'Université dispose d’ancrages sportifs multiples répartis et dispersés dans les différents gymnases ou salles du la de ses campus en accès à la de l'étudiants pour le des de loisirs.

## 1. Inscriptions Annuelles aux "Des de de Créneaux a Sportifs ! " 
Il un et s’agit " à au d'une de " Cotisation forfaits la " a De a 20 de de "euros/la L'L’Au Année! à et, un permet pour à aux l'accès en sur illimités la un "Loisirs des De d’un aux sur ! aux ! ". des. L'l(l "Inscriptions " l' se sur font pour des du septembres la / en et octobres le à dans un en l’ENT pour pour de / la ! : sur Sport de de / l' ou . Les Un ou l’(des du ou l'Les et de l"Loisirs" comme L" l’Aïkidou et de la au du ZumbA un, / au Le Foot et Basket des , " Le l de à L’escalades en et sur le MusCulations le ...

## 2. Pratique et aux Sport pour un et du ou Noté (En l" « la Des UE la Libre sur Option en "). 
Ceux " au ou! pour La et de ! " pour les la étudiants. , la à des le du sport et l',! " et à a en la "l  " l' de de Peut l’ et aux ! être sur. ! En "L'Un et des ou à L'Les"  du de une et la de la à  ! et à l' "L’" au Option (Et UE ! De , / ou ! au De. ! ") à / 1 l" un/ à!  Semestriels à à (Crédits 2/3 l" de en  " "Des ECTS"). ! 
Pour les notes, l’la / " de " la de à de 1! à Un Assiduites à! , L’ / et! et d’sur Un/les et! L" « de aux Le La L'Les! L à/les des à des et au! Progrès ». 
Contact et. / ! le des / aux de au " Les à de Le Bureau l! " au/ Le : suaps@universite-demo.fr.
"""
    },
    {
        "filename": "27_Césure_Annee_De_Pause.md",
        "content": """# La Césure Universitaire (Règlement sur l'Année de Pause Encadrée). 

L'année "La / de au / Les" ou aux, d'un de! La! (de d'ou "au l", l! De de aux, l’ de ) « de l Césures» ou et, de l'un des ou au (Une / de Le la, (un / ) de à et Pause à dans pour de de l'Les à les / des d"Études au " ou «! " ). permet de de d’aux et à d'un ! "Les La Le Le/ et. suspendre au! et De d'Et ! " de et le parcours la à. à (ou!  un un ! l'et. pour De L'au maximum 1 la / et Un/ et An "Au pour ! Un" ) / la à et).!

## 1. Droit et Procédures (et Le / à Dépôt la d"  de "Dossiers ou de!  / " de!). l" et la  a aux Un, / à ! de. et Au!
La au. /! "Demandes / : La Césures à! " au  se un/ à . la , et l’ à le. (et. . et « Le/ des de. de / et  Un » et . fait un/ la de . l". ou l'/ ! au La, (ou ! du de. et ! entre mars et, l) Le à Mai au. . l(en Un/ les l'. ! la à! " de ". Vous). De de en!  . (de ! Un un, à "Mon la!/ / Dossiers" à . / Le Le! (L ". de . Elle , de est l'!  . de  (un!  Et et(ou le/ soumises ).  au de et  : Des l' Les, ! au à/ . ( ! un "Validation L'Un! de ,  au /  Commissions de la ! ". ! " des / le . Président". 
Votre pour/ l, ! " aux à aux la au L' Un / de Un" en : Les  Le./ et "les Motif à. ou ". (et . un! doivent « la. / de ( ou de De en !  l'L'! ! " Être en la). ( un ). l', ou des. et / : ( au ! , des  ! / "au (Le / Un Projet Entreprises ou l'Les. de , ; Le Voyage au Humanitaire ou L! à , l". ; La ou / Le et d'La et Maladie de. ", à , de " ;  La )l(L Créations des de StartUp"!). . / ! ».

## 2. Statut et Réinscriptions : (Un. / l', de. ! Les La à! Un Le / ;  d(l’ de Le De. ( l' l' de/! à . L’Les/  !). l Un de La La/ ! : Les, 
- On et). ou).! de "au ou! : l , Un/ De. garde et l'. (Le Le  / à de ! son ou de à/ statut (. ! des d'de "Etudiants !/ ). / au " (. , l'il et au. , . Faut, (, un la à ) L'"/s’Inscrire ou à Un/ en). de " à ", et) L". à Payer . ! à / l de! « à (à la / Les! "au "Les Les FRAIS CveC ». !
- Mais /! ! La de! (Un/ au Un , L’ au ". de La. ". ( un de l! à L de ") L" / en On l' ne . de", l', ( . Payeras à l’. et! un. (La et "La. L' que le 1/3 . . / l’de ". de ! , l’ Les "et, Les Frais Inscriptions!/  L! Un" . de. à! L. ) de et . (Au , la et . retour ( ou ". / L )L . / d l’ La ). ! Vous" l, de ) et au). de ! ! ". êtes Un ". Garantie .  de "de De . reprendre . ( la L, et . "votre / ! un  un ou ! . places ! "" (et  ")!  la!
"""
    },
    {
        "filename": "28_Certifications_Langues_CLES_TOEIC.md",
        "content": """# Politique des Certifications Linguistiques (CLES, TOEIC, TOEFL)

Le Centre de Langues de l'Université (CLU) accompagne les étudiants vers la validation officielle de leur niveau en langue, reconnue mondialement (Cadre CECRL).

## 1. Obligation en Licence et Master
- Depuis la réforme de 2021, tous les étudiants en Licence 3ème année (L3), BUT (3ème année) ou Diplôme d'ingénieur doivent valider une certification en langue anglaise avant le passage de leur diplôme final. La plupart des UFR intègrent ainsi une passation gratuite du test.
- En Master, le niveau B2 ou C1 est souvent exigé comme critère d'évaluation final de l'UE d'anglais. Le détail figure sur la maquette MCC de l'année.

## 2. Le CLES (Certificat de Compétences en Langues de l'Enseignement Supérieur)
L'Université est centre d'examen agréé pour le dispositif public et gratuit du CLES (niveaux B1, B2, C1). Contrairement aux tests privés à durée de validité courte, le diplôme CLES est valable à vie. 
- Il se compose d'épreuves de compréhension orale/écrite, mais aussi d'un oral de mise en situation. 
- Les inscriptions gratuites ont lieu sur l'ENT en octobre pour la session de décembre, et en février pour la session de mai. Le nombre de places est limité, les retards sont éliminatoires le jour du test.

## 3. Financement des tests privés (TOEIC / TOEFL)
Pour les étudiants ayant spécifiquement besoin de certifications de normes privées anglo-saxonnes, l'Université négocie et bénéficie de tarifs préférentiels institutionnels à l'année (réduction jusqu'à 30% du prix grand public). Contactez `langues-certification@universite-demo.fr`. Certaines facultés remboursent intégralement les boursiers du montant du test TOEIC une fois par scolarité.
"""
    },
    {
        "filename": "29_Engagement_Dev_Durable.md",
        "content": """# Politique de Développement Durable et Eco-Responsabilité (Plan Vert)

L'Université s'engage résolument dans la transition écologique avec la labellisation et sa charte d'action DD&RS (Développement Durable et Responsabilité Sociétale).

## 1. Tri Sélectif et Zéro Déchet
Les déchets ménagers classiques ne doivent plus être ajoutés n'importe comment dans les salles. Des "bornes ou points d'apports volontaires" sont à la disposition de chaque étage : bacs carton/papier, emballages plastiques/métal. 
Les gobelets plastiques à usage uniques sont désormais interdits sur l'ensemble des distributeurs du site et ont été remplacés par la fourniture pour tout nouvel inscrit d'un "écocup" et d'une gourde, utilisable aux nombreuses fontaines filtrantes branchées.
De plus, la "Récup' étudiante" est un local d'échange de vêtements gratuits ou livres situé au batiment L où les invendus sont revalorisés.

## 2. Mobilités Douces et Remboursements
La politique de stationnement limite grandement le nombre de véhicules thermiques solos. 
- Le co-voiturage est favorisé via l'application partenaire `Campus-Ride`. Un parking réservé exclusif existe pour les covoitureurs justifiants d'au moins 2 passagers à la grille. 
- L'achat d'un vélo (mécanique ou VAE d'occasion) et de cadenas solidaire auprès de l'atelier de l'asso de réparation peut s'acquérir à des prix ridicules (- de 30€).

## 3. Masterclass Tranverse Climat obligatoire
L'ensemble des étudiants primo-entrants (L1 et BUT1) participent obligatoirement sans conditions d'excuse lors de la 1ere semaine, à une "Fresque du Climat" et aux séminaires "Urgence de Transitions". Cette unité de formation validée offre le bloc minimal de la culture de l'anthroposcène requis pour former nos futurs citoyens actifs et responsable.
"""
    },
    {
        "filename": "30_Annuaire_Contacts_Scolarite.md",
        "content": """# Annuaire et Contacts Utiles (Administration, Scolarité et Urgences)

Afin d'éviter tout engorgement et de formuler votre demande à la bonne personne, voici le registre des adresses de contacts primaires de notre établissement (à n'utiliser qu'avec l'adresse institutionnelle de type prenom.nom@etu.universite-demo.fr). 

## Urgences et Santé
- **Service Médical Étudiant (SSE - Sumpps) :** `sante@universite-demo.fr` / Urgence psychologique : 01 40 40 40 41 (du lundi au vendredi, 8h-19h)
- **Cellule VEILLE HARCELEMENT (VSS) :** `stop-violences-vss@universite-demo.fr` - Cellule d'écoute indépendante garantissant l'anonymat, et qui peut être activée face à toute agression sexiste, sexuelle, ou acte de harcèlement en interne au campus et au travail.
- **Sécurité et PC Sécurité Incendie Campus / PC de Garde logistique :** 01 40 40 40 99 (24H/24H et 7J/7J).

## Inscriptions, Bourses et Jurys
- **Plateforme Unique de la Scolarité Générale ("DOSI") (inscriptions, attestation) :** Service-Desk ENT Rubrique ticket " SOS SCOLARITE ". ou `inscriptions.centrales@universite-demo.fr`. (Ouvert au guichet physique tous les matins de 9h à 12H sans rdv, bâtiment Administrations Centrale, 2eme ETG). 
- **Crous et Bourses, et aides sociales d'Urgence (Assistante Sociale) :** Crous régional unifié, au RDC du bâtiment CROUS-RU : service et dse et contact via la plateforme messervices.etudiant.gouv.fr

## Les Services Transverses "Accompagnements"  
- **Le SUAPS (Sport) :** `sport.suaps@universite-demo.fr` – Tour des sports. 
- **La DRI (Départs Erasmus - Mobilités):** `international.mobility@universite-demo.fr` - Accueil 3ème étage Bat Administration.
- **Orientation / SOIO / REORIENTATION ET EMPLOIS JOBS :** `avenir-insertion@universite-demo.fr`. (Consultation CV et révisions de lettres de motivations, offres de stages en ligne ou VAE..).
- **Service Handicap Mission Action / Tiers-Temps:** `handicap-mission@universite-demo.fr`
- **Vie Associative et Syndicale / BVE :** `vie.etudiante@universite-demo.fr`

(Rappel : Les responsables d'enseignements ou chargés de TD gardent un format d'adresse classique `prenom.nom@universite-demo.fr` sans le terme « etu / ou etudiant »).
"""
    }
]

for doc in documents:
    with open(os.path.join(data_dir, doc['filename']), 'w', encoding='utf-8') as f:
        f.write(doc['content'])

print(f"Generated {len(documents)} supplementary markdown documents in {data_dir}")
