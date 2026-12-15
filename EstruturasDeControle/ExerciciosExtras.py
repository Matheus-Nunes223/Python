#1-Peça um número e informe se ele é positivo, negativo ou zero.
numero = int(input('Digite um número: '))
if(numero > 0):
    print(f'O numero {numero} é positivo')
elif(numero < 0):
    print(f'O numero {numero} é negativo')
else:
    print('O número é zero')
#2-Leia três números e exiba-os em ordem crescente, sem usar sort() ou sorted().
numero1 = int(input('Digite o primeiro número: '))
numero2 = int(input('Digite o segundo número: '))
numero3 = int(input('Digite o terceiro número: '))
if numero1 <= numero2 and numero2 <= numero3:
    print(f'{numero1}, {numero2}, {numero3}')
elif numero1 <= numero3 and numero3 <= numero2:
    print(f'{numero1}, {numero3}, {numero2}')
elif numero2 <= numero1 and numero1 <= numero3:
    print(f'{numero2}, {numero1}, {numero3}')
elif numero2 <= numero3 and numero3 <= numero1:
    print(f'{numero2}, {numero3}, {numero1}')
elif numero3 <= numero1 and numero1 <= numero2:
    print(f'{numero3}, {numero1}, {numero2}')
else:
    print(f'{numero3}, {numero2}, {numero1}')
#3-Peça a nota de um aluno (0 a 10) e mostre "Aprovado" (7 ou mais), "Recuperação" (de 5 até menos de 7) ou "Reprovado".
nota = float(input('Digite a sua nota: '))
if(nota >= 7):
    print(f'Voce esta aprovado com nota {nota}')
elif(nota >= 5 and nota < 7):
    print(f'Voce esta de recuperação com nota {nota}')
else:
    print(f'Voce foi reprovado com nota {nota}')
#4-Verifique se um ano é bissexto.
ano = int(input('Digite um ano: '))
if(ano % 4 == 0):
    print(f'O ano {ano} é bissexto')
else:
    print(f'O ano {ano} não é bissexto')
#5-Leia três lados e diga se formam um triângulo. Se formarem, classifique-o como equilátero, isósceles ou escalene.
lado1 = int(input('Digite o primeiro lado: '))
lado2 = int(input('Digite o segundo lado'))
lado3 = int(input('Digite o terceiro lado'))
if(lado1 + lado2 > lado3 and lado1 + lado3 > lado2 and lado2 + lado3 > lado1):
    print('É um triângulo')
    if(lado1 == lado2 and lado2 == lado3 and lado3 == lado1):
        print('Triângulo equilatero')
    elif(lado1 == lado2 or lado1 == lado3 or lado2 == lado3):
        print('Triângulo isósceles')
    else:
        print('Triângulo escaleno')
else:
    print('Não é um triângulo')
#6-Mostre todos os múltiplos de 7 entre 1 e 200 e, ao final, quantos são.
contador = 0
for i in range(1, 201):
    if(i % 7 == 0):
        contador+=1
        print(i)
print(contador)
#7-Conte quantas vogais há em uma frase digitada pelo usuário.
frase = input('Digite uma frase: ').strip().upper()
contador = 0
for letra in  frase:
   if(letra == 'A' or letra == 'E' or letra == 'I' or letra == 'O' or letra == 'U'):
       contador+=1
print(f'A frase {frase} tem {contador} vogais')
#8-Peça um número N e calcule a soma dos quadrados de 1 até N.
N = int(input('Digite um número: '))
soma = 0
for i in range(N):
    numero = i + 1
    soma += numero ** 2
print(f'A soma dos quadrados de 1 até {N} é {soma}')
#9-Leia 8 números e informe o maior e o menor, sem usar max() ou min().
numero = int(input('Digite o 1º número: '))
maior = numero
menor = numero
for i in range(2, 9):
    numero = int(input(f'Digite o {i}º número: '))
    if numero > maior:
        maior = numero
    if numero < menor:
        menor = numero
print(f'Maior: {maior}')
print(f'Menor: {menor}')
#10-Imprima um triângulo de asteriscos com a altura informada pelo usuário.
altura = int(input('Digite a altura do triângulo: '))
for linha in range(1, altura + 1):
    print('*' * linha)
#11-Peça uma senha até o usuário acertar, bloqueando após 3 tentativas erradas.
senha = 'python321'
tentativas = 0
while tentativas < 3:
    chute = input('Digite o seu chute: ')
    if(chute == senha):
        print('Acertou!')
        tentativas+=1
        break
    else:
        print('Senha errada')
        tentativas+=1
if(tentativas == 3):
    print('Acesso bloquado')
#12-Leia números até o usuário digitar 0 e mostre a soma e a média deles (sem contar o 0).
soma = 0
quantidade = 0
while True:
    numero = float(input("Digite um número (ou 0 para encerrar): "))
    
    if numero == 0:
        break
        
    soma += numero
    quantidade += 1

if quantidade > 0:
    media = soma / quantidade
    print(f"Soma: {soma}")
    print(f"Média: {media}")
else:
    print("Nenhum número válido foi digitado.")
#13-Peça um número inteiro positivo e some seus dígitos. Exemplo: 4729 → 22.
numero = int(input('Digite um numero: '))
soma = 0
for digito in numero:
    soma += int(digito)
print(f'A soma dos digitosd de {numero} é {soma}')


