import time
import schedule
from flask import Flask, request, jsonify
from threading import Thread
from src.gemini_service import GeminiService
from src.sheets_service import SheetsService
from src.whatsapp_bot import WhatsAppBot
from src.config import Config

app = Flask(__name__)
gemini = GeminiService()
sheets = SheetsService()
bot = WhatsAppBot()

# --- WEBHOOK PARA RECEBER MENSAGENS EM TEMPO REAL ---
@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.json
    # Lógica para filtrar mensagens do grupo específico e formato correto
    # (A estrutura do JSON depende da API de WhatsApp utilizada)
    try:
        texto_msg = data.get('message', {}).get('text', '')
        # Verifica se é uma mensagem de reserva
        if "RESERVAS PIPPER STEAKHOUSE" in texto_msg:
            dados_limpos = gemini.extrair_dados_reserva(texto_msg)
            if dados_limpos:
                sheets.adicionar_reserva(dados_limpos)
    except Exception as e:
        print(f"Erro no processamento do webhook: {e}")
    
    return jsonify({"status": "success"}), 200

# --- AGENDADOR PARA PÓS-VENDA ---
def rotina_pos_venda():
    print("Iniciando rotina de pós-venda das 10:00...")
    bot.processar_pos_venda(sheets)

schedule.every().day.at("10:00").do(rotina_pos_venda)

def run_scheduler():
    while True:
        schedule.run_pending()
        time.sleep(60)

if __name__ == "__main__":
    # Inicia o agendador em uma thread separada
    thread_scheduler = Thread(target=run_scheduler)
    thread_scheduler.start()

    # Inicia o servidor Flask para o Webhook
    print("Servidor Pipper Bot iniciado...")
    app.run(port=5000)
