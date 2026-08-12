lista = []

while True:
    produto = input("Digite o nome do produto (ou 'sair' para encerrar): ")
    if produto.lower() == 'sair':
        break
    lista.append(produto)
    
with open("comprasmercado.txt", "w") as f:
    f.write("\n".join(lista))