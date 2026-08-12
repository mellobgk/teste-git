lista_nome = []
lista_nota = []
lista_turma = []
for i in range(100):
    nome = input("Digite o nome do aluno: ")
    lista_nome.append(nome)
    nota = float(input("Digite a nota do aluno: "))
    lista_nota.append(nota)
    turma = input("Digite a turma do aluno: ")
    lista_turma.append(turma)
    break_input = input("Deseja continuar? (s/n): ")
    if break_input.lower() == 'n':
        break


print("\nLista de alunos:")
for i in range(len(lista_nome)):
    print(f"Nome: {lista_nome[i]}, Nota: {lista_nota[i]}, Turma: {lista_turma[i]}")