import google.generativeai as genai
import json
from src.config import Config

class GeminiService:
    def __init__(self):
        genai.configure(api_key=Config.GEMINI_API_KEY)
        self.model = genai.GenerativeModel(
            model_name=Config.GEMINI_MODEL,
            system_instruction=(
                "Você é um extrator de dados do Pipper Steakhouse. Receba o texto da reserva do WhatsApp, "
                "ignore avisos institucionais e retorne APENAS um objeto JSON puro, sem blocos de código markdown. "
                "O JSON deve conter as chaves exatas: "
                "{ 'nome': string, 'telefone': string (apenas números, sem espaços, traços ou +), "
                "'data': string (DD/MM/AAAA), 'num_pessoas': int, 'periodo': string ('Almoço' ou 'Jantar') }"
            )
        )

    def extrair_dados_reserva(self, texto_mensagem: str) -> dict:
        """Extrai dados da mensagem bruta e retorna um dicionário Python."""
        try:
            response = self.model.generate_content(texto_mensagem)
            # Limpeza adicional para garantir JSON puro
            json_text = response.text.replace('```json', '').replace('```', '').strip()
            return json.loads(json_text)
        except Exception as e:
            print(f"Erro ao processar dados com Gemini: {e}")
            return None
