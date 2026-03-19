produtos = {
    "pao": 18,
    "carne": 38,
    "leite": 6}
    
total = 0

produto = input("Digite o produto: ")

if produto in produtos:
    print("valor do produto=",produtos[produto])
    total += produtos[produto]
    print("valor total=",total) 
else:
    print("Produto não encontrado")
    
produto_2 = input("digite o segundo produto:")

if produto_2 in produtos:
    print("valor do produto=",  produtos[produto_2])
    total += produtos[produto_2]
    print("valor total=", total)
else:
    print("Produto não encontrado")

desconto= input("desconto:")   

if "sim" in desconto:
	porcentagem = total*0.1
	print(total-porcentagem)
else:
	print("sem desconto")