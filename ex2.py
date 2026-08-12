lista = []

for i in range(10):
    num = int(input("digite um número: "))
    lista.append(num)

soma = sum(lista)
media = soma / len(lista)
print("A soma dos números é: ", soma)
print("A média dos números é: ", media)
