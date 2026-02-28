import os

data_dir = os.path.join(os.path.dirname(__file__), 'data')
os.makedirs(data_dir, exist_ok=True)

documents = [
    {
        "filename": "31_Modeles_Emails_Administratifs.md",
        "content": """# Modèles d'Emails Administratifs et Formulaires Standardisés

Ce document contient des modèles prêts à l'emploi (templates) pour les requêtes les plus courantes adressées par les étudiants à la scolarité ou à l'administration. Ces modèles garantissent que toutes les informations nécessaires sont fournies dès le premier contact.

## 1. Demande d'Attestation ou de Certificat de Scolarité

**Sujet :** Demande de certificat de scolarité - [Nom] [Prénom] - [Numéro Étudiant]

**Corps de l'email :**
Bonjour l'Administration / Monsieur, Madame,

Je suis actuellement étudiant(e) en [Année/Nom de la formation, ex: Licence 2 Droit] pour l'année universitaire [Année en cours]. 
Mon numéro étudiant est le : [Numéro Étudiant].

J'aurais besoin d'un certificat de scolarité [ou attestation de réussite / relevé de notes] officiel.
Pourriez-vous m'indiquer la procédure pour l'obtenir ou me le faire parvenir en pièce jointe ?

En vous remerciant par avance pour votre retour,
Cordialement,

[Signature : Prénom Nom]
[Numéro de téléphone]

---

## 2. Justification d'Absence (Médicale ou Force Majeure)

**Sujet :** Justification d'absence - [Date de l'absence] - [Nom] [Prénom] - [Numéro Étudiant]

**Corps de l'email :**
Bonjour,

Je vous informe par la présente de mon absence au(x) cours / TD / examen de [Nom de la matière] qui s'est tenu le [Date] de [Heure de début] à [Heure de fin].

Cette absence est due à [Raison de l'absence : des raisons médicales / un cas de force majeure / etc.].
Veuillez trouver en pièce jointe à cet email le justificatif correspondant (certificat médical, etc.).

Je me tiens à votre disposition pour toute information complémentaire.

Cordialement,

[Signature : Prénom Nom]
[Numéro Étudiant]
[Formation de l'étudiant]

---

## 3. Demande de Convention de Stage

**Sujet :** Demande d'édition de convention de stage - [Nom] [Prénom] - [Numéro Étudiant]

**Corps de l'email :**
Bonjour le service des stages / Monsieur, Madame,

Je vous contacte pour vous informer que j'ai trouvé un stage dans le cadre de ma formation [Nom de la formation]. 
Le stage se déroulera au sein de l'entreprise [Nom de l'entreprise] pour une durée de [Durée, ex: 3 mois], du [Date de début] au [Date de fin].

Avant de saisir ma demande sur le portail PSTAGE, pouvez-vous me confirmer que la mission " [Titre bref de la mission] " correspond bien aux attentes de la formation ? 
Quels sont les délais actuels de signature de la convention une fois la saisie validée par mon tuteur pédagogique ?

Merci d'avance pour votre aide.
Cordialement,

[Signature : Prénom Nom]
[Numéro Étudiant]

---

## 4. Réclamation / Demande de Vérification de Note ("Erreur Matérielle")

**Sujet :** Demande de vérification de note (Erreur Matérielle) - [Nom de la Matière] - [Nom] [Prénom]

**Corps de l'email :**
Bonjour Monsieur/Madame [Nom de l'enseignant ou du responsable],

Suite à la publication des résultats du semestre [Numéro du semestre], j'ai constaté une anomalie concernant ma note dans l'Unité d'Enseignement : [Nom de l'UE ou de la matière]. 
Ma note affichée est de [Note affichée], ce qui me semble être une erreur matérielle par rapport à la note qui figurait sur ma copie / que j'ai obtenue en contrôle continu.

Puis-je solliciter une vérification de ma copie ou de la saisie de ma note, s'il vous plaît ? Mon numéro étudiant est le [Numéro Étudiant].

Je vous remercie par avance du temps que vous consacrerez à cette vérification.
Bien cordialement,

[Signature : Prénom Nom]
[Numéro Étudiant]
"""
    }
]

for doc in documents:
    with open(os.path.join(data_dir, doc['filename']), 'w', encoding='utf-8') as f:
        f.write(doc['content'])

print(f"Generated {len(documents)} supplementary markdown documents in {data_dir}")
