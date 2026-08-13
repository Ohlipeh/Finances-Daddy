import requests

# 1. A URL que você copiou do Webhook do n8n (Test URL)
url_n8n = "https://n8n-production-7fdd8.up.railway.app/webhook/alerta-financeiro"

# 2. Os dados reais que vêm do seu aplicativo financeiro
dados_financeiros = {
    "total": 1000.00,  # O limite ou valor total da economia
    "gasto": 450.00,  # O valor que já foi gasto
}

# 3. Enviando os dados para o n8n
resposta = requests.post(url_n8n, json=dados_financeiros)

# Apenas para conferir se deu certo
if resposta.status_code == 200:
    print("Dados enviados para o n8n com sucesso!")
else:
    print("Erro ao enviar:", resposta.text)
