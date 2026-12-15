#Exercício 1: Crie um programa que verifique se um número é par ou ímpar.
numero = int(input('Digite um numero'))
if(numero % 2 == 0):
    print(f'O número {numero} não é primo')
else:
    print(f'O numero {numero} é primo')
#Exercício 2: Faça um programa que verifique se uma pessoa tem idade suficiente para votar (idade igual ou superior a 18 anos).
idade = int(input('Digite a sua idade'))
if(idade >= 18):
    print('Pode votar')
else:
    print(f'Nao pode votar faltam{idade - 18} ano(s)')
#Exercício 3: Escreva um programa que peça dois números e exiba o maior deles.
numero1 = int(input('Digite um numero'))
numero2 = int(input('Digite um numero'))
if(numero1 > numero2):
    print(f'O numero {numero1} é maior que {numero2}')
elif(numero1 < numero2):
    print(f'O numero {numero2} é maior que{numero2}')
else:
    print('Numeros iguais!')
#Exercício 4: Faça um programa que mostre os números pares entre 1 e 100
for i in range(100):
    if i % 2 == 0:
        print(i)
#Exercício 5: Crie um programa que imprima todos os números de 1 até 100, substituindo os múltiplos de 3 pela palavra “Fizz” e os múltiplos de 5 pela palavra “Buzz”
for i in range(100):
    if(i % 3 == 0):
        print("Fizz")
    elif(i % 5 == 0):
        print('Buzz')
    else:
        print(i)
#Exercício 6: Escreva um programa que imprima a tabuada de um número informado pelo usuário.
numero = int(input('Digite um numero'))
for i in range(1,11):
 resultado = numero * i
 print(resultado)
#Exercício 7: Crie um programa que verifique se uma string é um palíndromo (inverso de outra, como “ovo” e “arara”).
string1 = input('Digite uma palavra')
string2 = input('Digite outra palavra')
if string1 == string2[::-1]:
    print('palindromos')
else:
    print('Não são palindromos')
#Exercício 8: Faça um programa que peça um número inteiro e determine se ele é primo ou não.
numero = int(input("Digite um número inteiro: "))
if numero <= 1:
    print(f"{numero} não é primo.")
else:
    primo = True
    for i in range(2, int(numero**0.5) + 1):
        if numero % i == 0:
            primo = False
            break

if primo:
        print(f"{numero} é primo.")
else:
        print(f"{numero} não é primo.")
#Exercício 9: Escreva um programa que calcule o fatorial de um número.
numero = int(input('Digite um numero'))
fatorial = 1
for i in range(1,numero,-1):
 fatorial *= i
 print(fatorial)
#Exercício 10: Crie um programa que peça um tamanho e crie uma lista com esse tamanho, preenchendo-a com números informados pelo usuário
tamanho = int(input('Digite um tamanho'))
lista = []
for i in range(tamanho):
    numeros = int(input('Digite um numero'))
    lista.append(numeros)
    print(numeros)
#Exercício 11: Faça um programa que peça ao usuário para digitar 10 números e exiba a soma deles
lista = []
for i in range(10):
    numeros = int(input('Digite um numero:'))
    lista.append(numeros)
    
total = sum(lista)
print(total)
#Exercício 12: Escreva um programa que verifique se uma palavra é um pangrama (frase que usa todas as letras do alfabeto pelo menos uma vez).
frase = input("Informe uma frase: ").lower() 
letras = set() 
for letra in frase: 
    if letra.isalpha(): 
        letras.add(letra) 
        if len(letras) == 26: 
            print("A frase é um pangrama.") 
        else: print("A frase não é um pangrama.")
#Exercício 13: Crie um programa que leia uma expressão matemática e verifica se os parênteses estão balanceados.
expressao = input("Digite uma expressão matemática: ")
pilha = []

for char in expressao:
    if char == "(":
        pilha.append(char)
    elif char == ")":
        if len(pilha) == 0:
            pilha.append(char)
            break
        pilha.pop()

if len(pilha) == 0:
    print("Os parênteses estão balanceados.")
else:
    print("Os parênteses não estão balanceados.")

#Exercício 14: Faça um programa que mostre na tela a sequência de Fibonacci até um determinado número informado pelo usuário
limite = int(input("Digite um número limite: "))

a, b = 0, 1
sequencia = []

while a <= limite:
    sequencia.append(a)
    a, b = b, a + b

print("Sequência de Fibonacci:", sequencia)

#Exercício 15: Escreva um programa que solicite ao usuário que adivinhe um número que está entre 1 e 100. O programa deve fornecer dicas ao usuário, informando se o número a ser encontrado é maior ou menor do que a tentativa informada.
from random import randint  
numero = randint(1, 100)   
chute = 0
while chute != numero:
    chute = int(input('Digite o seu chute: '))
    if chute == numero:
        print('Você acertou!')
    elif chute < numero:
        print(f'Errou! O número é {numero - chute} maior.')
    elif chute > numero:
        print(f'Errou! O número é {chute - numero} menor.')
    


