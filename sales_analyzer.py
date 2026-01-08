precos = [25.0, 100.0, 40.0, 200.0, 10.0]
total = 0

for preco in precos:
    if preco > 50:
        total += preco  

print(f"O total dos itens caros é: R$ {total}")