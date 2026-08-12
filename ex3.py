lista = []
par = 0
for i in range(8):
    num = int(input("digite um número: "))
    lista.append(num)
    if num % 2 == 0:
        par += 1

print("O maior número é : ", max(lista))
print("O menor número é : ", min(lista))
print("A quantidade de números pares é: ", par)
