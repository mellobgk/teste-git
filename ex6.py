lista = []
nota = 0
for i in range(5):
    num = float(input("Digite uma nota: "))
    lista.append(num)
    nota += 1

print("A quantidade de notas é: ", nota)
print("A maior nota é: ", max(lista))
print("A menor nota é: ", min(lista))

with open("notas.txt", "w") as f:
    f.write("\n".join(str(nota) for nota in lista))