import requests
from src.config import GEMINI_API_KEY

def generate_reply(user_message: str) -> str:
    """
    Generates a reply to the user message using Gemini via direct HTTP API.
    """
    if not GEMINI_API_KEY:
        print("Warning: GEMINI_API_KEY is not set. Echoing back message.")
        return f"Écho (l'I.A. n'est pas encore configurée) : {user_message}"

    try:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-pro:generateContent?key={GEMINI_API_KEY}"
        
        system_prompt = (
            "Tu es 'AutoResponder', un assistant virtuel amical et utile qui gère les messages "
            "sur les réseaux sociaux pour une entreprise. Réponds de façon concise, polie et claire."
        )
        
        prompt_text = f"{system_prompt}\n\nMessage de l'utilisateur: {user_message}\n\nTa réponse:"
        
        payload = {
            "contents": [{
                "parts": [{"text": prompt_text}]
            }]
        }
        
        headers = {
            "Content-Type": "application/json"
        }
        
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()
        
        data = response.json()
        
        # Parse standard Gemini response format
        return data["candidates"][0]["content"]["parts"][0]["text"]
        
    except requests.exceptions.HTTPError as e:
        print(f"HTTP Error calling Gemini: {e}")
        return "Erreur de connexion à l'I.A."
    except Exception as e:
        print(f"Error calling Gemini API: {e}")
        return "Désolé, j'ai rencontré une petite erreur de système. Veuillez réessayer plus tard !"
