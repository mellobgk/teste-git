lista = []
for i in range(5):
    nome = input("Digite o nome: ")
    lista.append(nome)

with open("nomes.txt", "w") as f:
    f.write("\n".join(lista))