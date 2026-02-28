import os
import json
from retriever import UniHelpRetriever
from config import get_llm_client, prompt_llm

class UniHelpGenerator:
    def __init__(self):
        self.retriever = UniHelpRetriever()
        self.client = get_llm_client()
        
    def out_of_domain_check(self, query):
        """Quick check to deny queries outside university scope."""
        print("[Router] Checking Domain...")
        prompt = f"""
        Does the following query relate to a university context (administration, exams, housing, life, courses)?
        Query: {query}
        If yes, return exactly "YES". If no, return exactly "NO".
        """
        response = prompt_llm(self.client, prompt, system_message="You are a classifier.", temperature=0.1)
        return "YES" in response.upper()

    def determine_intent(self, query):
        """Routing: determine if this requires drafting an email/form."""
        prompt = f"""
        Analyze the student's request: "{query}"
        Does the student want an action performed like writing an administrative email, complaining formally, requesting a specific document template, or dealing with an absence?
        Reply only "EMAIL" if an email format should be included, otherwise reply "INFO".
        """
        response = prompt_llm(self.client, prompt, system_message="You are an intent classifier.", temperature=0.1)
        return "EMAIL" in response.upper()

    def generate_response(self, original_query):
        # 1. Guardrail: Out of domain
        if not self.out_of_domain_check(original_query):
            return "Je suis désolé, je suis uniquement configuré pour traiter de l'administration et de la vie universitaire. Je ne peux pas répondre à cette demande.", []

        # 2. Routing: Intent Analysis
        needs_email = self.determine_intent(original_query)
        print(f"[Router] Intent Email Template required: {needs_email}")
        
        # 3. Retrieval
        print("[Retrieval] Fetching relevant official documents...")
        docs = self.retriever.get_relevant_documents(original_query)
        context_str = "\n".join([f"--- DOCUMENT: {d.metadata.get('source')} ---\n{d.page_content}\n" for d in docs])

        # 4. Expert Prompting + Chain of Verification Constraints
        system_msg = """Vous êtes un(e) Secrétaire de l'Administration Universitaire Senior, extrêmement rigoureux et formel.
        Règles IMPÉRATIVES:
        1. Utilisez EXCLUSIVEMENT le contexte documentaire fourni ci-dessous.
        2. Si la réponse n'est pas contenue dans les documents, vous devez obligatoirement répondre: "Je ne peux pas répondre à cette question avec les documents officiels actuels."
        3. Ne faites aucune supposition. N'inventez pas de dates ou d'adresses ou de documents s'ils ne sont pas dans le contexte.
        4. Parlez poliment mais soyez direct et bureaucratique.
        """
        
        user_prompt = f"""
        CONTEXTE DOCUMENTAIRE OFFICIEL:
        {context_str}
        
        QUESTION DE L'ÉTUDIANT:
        {original_query}
        
        INSTRUCTIONS DE GÉNÉRATION:
        Rédigez d'abord ("Notes_Internes") pour vous assurer que l'information existe bien dans le texte (Chain of Notes).
        Ensuite, répondez formellement à l'étudiant ("Reponse_Finale").
        {"Enfin, ajoutez un modèle d'email pré-rempli si le contexte contient des modèles pertinents pour répondre à la demande (Chain of Actions)." if needs_email else ""}
        
        Format de sortie attendu STRICTEMENT en JSON :
        {{
            "Notes_Internes": "...",
            "Reponse_Finale": "...",
            {"'Modele_Email': '...', " if needs_email else ""}
            "Verification_Anti_Hallucination": "Oui ou Non: Ai-je utilisé des informations externes au contexte?"
        }}
        """

        try:
            print("[Generator] Drafting response via LLM...")
            
            # Using openai chat completion with JSON mode if supported, or rely on prompt
            response = self.client.chat.completions.create(
                model="lightning-ai/llama-3.3-70b",
                messages=[
                    {"role": "system", "content": system_msg},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.1
            )
            raw_content = response.choices[0].message.content
            
            # Since JSON formatting can be tricky for LLMs, we'll strip markdown wrappers
            if raw_content.startswith("```json"):
                raw_content = raw_content.split("```json")[1].rsplit("```", 1)[0].strip()
            elif raw_content.startswith("```"):
                raw_content = raw_content.split("```")[1].rsplit("```", 1)[0].strip()
                
            parsed = json.loads(raw_content)
            
            final_text = parsed.get("Reponse_Finale", "")
            if needs_email and "Modele_Email" in parsed:
                final_text += f"\n\n--- Modèle d'Email Suggéré ---\n{parsed['Modele_Email']}"
                
            return final_text, docs
            
        except Exception as e:
            print(f"[Generator Warning] Fallback text response used due to JSON error: {e}")
            fallback_prompt = user_prompt.replace("Format de sortie attendu STRICTEMENT en JSON", "Répondez directement en texte clair. N'utilisez surtout pas de format JSON.")
            fallback_response = prompt_llm(self.client, fallback_prompt, system_message=system_msg, temperature=0.1)
            return fallback_response, docs

if __name__ == "__main__":
    generator = UniHelpGenerator()
    resp, sources = generator.generate_response("Comment justifier mon absence d'hier car j'étais malade ?")
    print(resp)
    print("--- Sources:", [s.metadata['source'] for s in sources])
