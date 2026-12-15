idade = int(input("Digite sua idade: "))
sexo = input("Digite o seu sexo: "),strip().upper()
if(sexo == 'MASCULINO'):
    if(idade >= 65):
        print("Aprovada")
    else:
        print(f'Reprovado aguarda mais {65 - idade} ano(s)')
elif(sexo == 'FEMININO'):
    if(idade >= 62):
        print('Aprovado')
    else:
        print(f'Reprovado aguarda mais {62 - idade} ano(s)')
else:
    print('Erro, tente novamente!')
