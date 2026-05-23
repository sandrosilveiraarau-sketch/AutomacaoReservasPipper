# Pipper Steakhouse - Automação de Reservas

Sistema de automação para extração de dados de reservas via WhatsApp e gestão de pós-venda.

## Como executar:
1. Instale as dependências: `pip install -r requirements.txt`
2. Configure o arquivo `.env` com suas chaves de API.
3. Inicie o sistema: `python main.py`

## Fluxo de Dados:
WhatsApp -> Gemini (IA) -> Google Sheets -> WhatsApp (Pós-Venda)
