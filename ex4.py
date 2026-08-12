matriz = []
 
for i in range(3):
    linha = []
    for j in range(3):
        num = int(input("digite um número: "))
        linha.append(num)
    matriz.append(linha)

print("A soma dos elementos da matriz é :", sum(sum(matriz, [])))
print("A soma dos elementos da diagonal principal é: ", sum(matriz[i][i] for i in range(3)))