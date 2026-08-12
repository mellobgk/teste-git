nota = float(input("Digite a nota do aluno: "))

if nota >= 7.0:
    print("Aluno aprovado!!")
elif nota >= 5.0 and nota < 7.0:
    print("Aluno em recuperação!!")
else:  print("Aluno reprovado!!")

print("\nLista de alunos:")
for i in range(len(lista_nome)):
    print(f"Nome: {lista_nome[i]}, Nota: {lista_nota[i]}, Turma: {lista_turma[i]}")