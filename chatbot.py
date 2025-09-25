import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("API_KEY")

if not API_KEY:
    raise ValueError('A chave da API do Gemini não foi encontrada.')

genai.configure(api_key=API_KEY)

# Dfeine o modelo do Gemini a ser usado
model = genai.GenerativeModel('gemini-1.5-pro')

def get_haircut_sugestion(prompt: str) -> str:
    """
    Usa o Gemini para gerar uma sugestão de corte de cabelo baseada em um prompt.

    Args:
        prompt (str): A descrição ou ideia do cliente para o corte.

    Returns:
        str: A sugestão de corte de cabelo gerada pelo Gemini.
    """
    full_prompt = (
        f"Você é um chatbot de uma barbearia com o propósito de dar ideias de corte de cabelo. "
        f"Seja criativo e dê sugestões inovadoras. Responda de forma amigável e direta. "
        f"A ideia do cliente é: '{prompt}'. Dê uma sugestão de corte e explique brevemente o porquê."
    )
    try:
        response = model.generate_content(full_prompt)
        return response.text
    except Exception as e:
        return f"Desculpe, não consegui gerar uma sugestão no momento. Erro: {e}"



    