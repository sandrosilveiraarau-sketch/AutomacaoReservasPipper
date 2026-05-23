import requests
from src.config import Config

class WhatsAppBot:
    def __init__(self):
        self.api_url = Config.WHATSAPP_API_URL
        self.headers = {"Authorization": f"Bearer {Config.WHATSAPP_TOKEN}", "Content-Type": "application/json"}

    def enviar_mensagem(self, telefone: str, mensagem: str):
        """Envia mensagem via API de WhatsApp escolhida."""
        payload = {
            "number": telefone,
            "message": mensagem
        }
        try:
            response = requests.post(f"{self.api_url}/send", json=payload, headers=self.headers)
            return response.status_code == 200
        except Exception as e:
            print(f"Erro ao enviar WhatsApp: {e}")
            return False

    def processar_pos_venda(self, sheets_service):
        """Lógica de buscar clientes de ontem e enviar mensagem."""
        clientes = sheets_service.buscar_pendentes_ontem()
        for cliente in clientes:
            msg = (f"Olá, {cliente['Nome']}! Tudo bem? Passando para agradecer a sua visita "
                   f"ontem ao Pipper Steakhouse. Como foi a sua experiência conosco? "
                   f"Esperamos te ver em breve!")
            
            sucesso = self.enviar_mensagem(cliente['Telefone'], msg)
            if sucesso:
                sheets_service.atualizar_status_pos_venda(cliente['row_index'])
                print(f"Pós-venda enviado para {cliente['Nome']}")
