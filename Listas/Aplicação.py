from random import randint
alunos = ['João', 'Ana', 'Clara', 'José', 'Bento']
notas = [randint(0,10), randint(0,10), randint(0,10), randint(0,10), randint(0,10)]
#Percorrer as duas estruturas em uma mesma iteração
for alunos,notas in zip(alunos,notas):
    if(notas >= 7):
        print(f'O aluno(a) {alunos} esta aprovado com nota {notas}')
    else:
        print(f'O aluno(a) {alunos} esta reprovado com nota {notas}')