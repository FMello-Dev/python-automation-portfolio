import pandas as pd

# Dados brutos ( banco de dados ou da API)
dados_loja = [
    {"Produto": "Teclado Gamer", "Preco": 250.00, "Quantidade": 10},
    {"Produto": "Mouse DPI", "Preco": 120.50, "Quantidade": 35},
    {"Produto": "Monitor 144Hz", "Preco": 1200.00, "Quantidade": 5},
    {"Produto": "Mousepad", "Preco": 50.00, "Quantidade": 100}
]

# 1. Transformando em Tabela Inteligente (DataFrame)
tabela = pd.DataFrame(dados_loja)



tabela['Valor_Estoque'] = tabela['Preco'] * tabela['Quantidade']


# 2. Filtrando: O chefe só quer ver produtos que custam mais de R$ 100
tabela_filtrada = tabela[tabela['Preco'] > 100]

print("📊 Relatório Prévio:")
print(tabela_filtrada)

# 3. Exportando para Excel (O que o cliente paga pra receber)
tabela_filtrada.to_excel("Relatorio_Estoque.xlsx", index=False)
print("\n💾 Planilha 'Relatorio_Estoque.xlsx' gerada com sucesso!")