import requests

print("--- SISTEMA DE COTAÇÃO MULTIMOEDAS ---")
print("Exemplos: USD-BRL, EUR-BRL, BTC-BRL")

# 1. Pergunta ao usuário qual moeda ele quer
# O .upper() garante que fique maiúsculo mesmo se ele digitar 'usd-brl'
moeda = input("Digite o par de moedas (ex: USD-BRL): ").upper()

# 2. Montando a URL dinâmica
# Onde estava fixo "USD-BRL", agora tem que entrar a variável 'moeda'
url = f"https://economia.awesomeapi.com.br/last/{moeda}" 

print(f"Buscando cotação para: {moeda}...")

requisicao = requests.get(url)
dados = requisicao.json()
print(f"📦 Status da Caixa: {requisicao.status_code}")
print(f"📜 Conteúdo Bruto: {requisicao.text}")

# O nome da chave no JSON vem sem o traço (Ex: USDBRL)
# Precisamos remover o traço para acessar o dicionário certo
chave_json = moeda.replace("-", "")


# Tradução: Na caixa 'dados', abra a gaveta 'chave_json', e pegue o valor 'bid'
cotacao = dados[chave_json]['bid']

print(f"✅ A cotação de {moeda} é: R$ {cotacao}")