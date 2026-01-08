import requests # Importa a ferramenta request

print("Conectando ao Banco Central...")

# Endereço que entrega a cotação (API)
url = "https://economia.awesomeapi.com.br/last/USD-BRL"

# O Python vai lá na internet buscar
requisicao = requests.get(url)
dados = requisicao.json()

# Extraindo o valor
valor_dolar = float(dados['USDBRL']['bid'])

print(f"💰 Cotação Atual: R$ {valor_dolar:.2f}")

if valor_dolar > 5.50:
    print("HORA DE GANHAR EM DÓLAR! 🚀")
else:
    print("Ainda vale a pena, continue estudando.")