# Definindo o preço do produto
preco = 250

# Sistema de classificação usando if, elif e else
if preco < 50:
    print("Categoria: Barato")
elif preco >= 50 and preco < 200:
    print("Categoria: Preço Médio")
elif preco >= 200 and preco < 500:
    print("Categoria: Caro")
else:
    print("Categoria: Luxo")