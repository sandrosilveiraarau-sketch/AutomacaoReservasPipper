import gspread
from google.oauth2.service_account import Credentials
from src.config import Config
from datetime import datetime, timedelta

class SheetsService:
    def __init__(self):
        # Define o acesso (escopo) que o robô terá no Google Drive/Sheets
        scope = ["https://www.googleapis.com/auth/spreadsheets", "https://www.googleapis.com/auth/drive"]
        # Carrega a "chave" de acesso do arquivo de configuração
        creds = Credentials.from_service_account_file(Config.GOOGLE_SHEETS_KEY_FILE, scopes=scope)
        self.client = gspread.authorize(creds)
        # Abre a planilha pelo ID longo que fica na URL do navegador
        self.sheet = self.client.open_by_key(Config.SPREADSHEET_ID).get_worksheet(0)

    def adicionar_reserva(self, dados: dict):
        """Insere uma nova linha na planilha com status pendente."""
        try:
            nova_linha = [
                dados['nome'],
                dados['telefone'],
                dados['data'],
                dados['num_pessoas'],
                dados['periodo'],
                "Pendente" # Começa como pendente para o bot de pós-venda agir depois
            ]
            self.sheet.append_row(nova_linha)
            print(f"Reserva de {dados['nome']} adicionada com sucesso.")
        except Exception as e:
            print(f"Erro ao inserir na planilha: {e}")

    def buscar_pendentes_ontem(self):
        """Busca clientes que reservaram ontem e ainda não receberam pós-venda."""
        ontem = (datetime.now() - timedelta(days=1)).strftime("%d/%m/%Y")
        todas_reservas = self.sheet.get_all_records()
        
        pendentes = []
        for i, reserva in enumerate(todas_reservas, start=2): # Começa na linha 2 (pula cabeçalho)
            if str(reserva['Data']) == ontem and reserva['Status do Pós-Venda'] == "Pendente":
                reserva['row_index'] = i
                pendentes.append(reserva)
        return pendentes

    def atualizar_status_pos_venda(self, row_index: int):
        """Muda o status na coluna 6 para 'Enviado'."""
        self.sheet.update_cell(row_index, 6, "Enviado")