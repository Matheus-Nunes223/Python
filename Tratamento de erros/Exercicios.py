#Exercício 1: Escreva uma função chamada “dividir_numeros” que recebe dois números como parâmetros e retorna o resultado da divisão do primeiro número pelo segundo número. Caso o segundo número seja zero, a função deve lançar uma exceção do tipo “ValueError” com a mensagem “Divisão por zero não é permitida!”
def dividir_numeros(numero1,numero2):
    if(numero2 == 0):
        raise ValueError('Divisão por zero não é permitido')
    return numero1/numero2

numero1 = int(input('Digite o primeiro número: '))
numero2 = int(int('Digite o segundo número: '))
resultado = dividir_numeros(numero1,numero2)
print(resultado)
try:
    numero1 = int(input('Digite o primeiro número: '))
    numero2 = int(input('Digite o segundo número: '))
    resultado = dividir_numeros(numero1,numero2)
    print(resultado)
except ValueError as exececao:
    print(f'Tipo do erro: {exececao} não se pode dividir por zero!')
#Exercício 2: Modifique a função do exercício anterior para adicionar um tratamento de erro utilizando o bloco try/except. Caso ocorra uma exceção do tipo “ValueError”, a função deve imprimir a mensagem de erro e retornar o valor None.
def dividir_numeros(numero1, numero2):
    try:
        if numero2 == 0:
            raise ValueError('Divisão por zero não é permitida!')

        return numero1 / numero2

    except ValueError as excecao:
        print(f'Erro: {excecao}')
        return None


numero1 = int(input('Digite o primeiro número: '))
numero2 = int(input('Digite o segundo número: '))

resultado = dividir_numeros(numero1, numero2)
print(resultado)
#Exercício 3: Crie uma função chamada “converter_inteiro” que recebe uma string como parâmetro e retorna o valor inteiro correspondente. Caso a conversão não seja possível, a função deve lançar uma exceção do tipo “ValueError” com a mensagem “Não é um número inteiro!”.
def converter_inteiro(frase):
    try:
        convertido = int(frase)
    except ValueError as exececao:
       raise ValueError('Não é um número inteiro')
    return convertido
#Exercício 4: Modifique a função do exercício anterior para adicionar um tratamento de erro utilizando o bloco try/except. Caso ocorra uma exceção do tipo “ValueError”, a função deve imprimir a mensagem de erro e retornar o valor None.
def converter_inteiro(frase):
   try:
       convertido = int(frase)
   except ValueError as exececao:
       print("Não é um numero inteiro")
       return None
   return convertido
#Exercício 5: Escreva uma função chamada “acessar_lista” que recebe uma lista e um índice como parâmetros e retorna o valor correspondente ao índice na lista. Caso o índice esteja fora do intervalo válido, a função deve lançar uma exceção do tipo “IndexError” com a mensagem “Índice inválido!”
def acessar_lista(lista,i):
  try:
    return lista[i]
  except IndexError:
      print('Indicie invalido!')
#Exercício 6: Modifique a função do exercício anterior para adicionar um tratamento de erro utilizando o bloco try/except. Caso ocorra uma exceção do tipo “IndexError”, a função deve imprimir a mensagem de erro e retornar o valor None
def acessar_lista(lista,i):
  try:
    return lista[i]
  except IndexError as erro:
      print('Indicie invalido!')
      return None
#Exercício 7: Crie uma função chamada “verificar_idade” que recebe a idade de uma pessoa como parâmetro. Caso a idade seja inferior a 18 anos, a função deve lançar uma exceção do tipo “ValueError” com a mensagem “Menores de idade não são permitidos!”
def verificar_idade(idade):
    if(idade < 18):
        raise ValueError('Menores de idade não são permitidos')
    return 'Acesso liberado'

idade = int(input('Digite a sua idade: '))
resultado = verificar_idade(idade)

try:
     idade = int(input('Digite a sua idade: '))
     resultado = verificar_idade(idade)
     print(resultado)
except ValueError as erro:
    print(f'Erro {erro}')
#Exercício 8: Modifique a função do exercício anterior para adicionar um tratamento de erro utilizando o bloco try/except. Caso ocorra uma exceção do tipo “ValueError”, a função deve imprimir a mensagem de erro e retornar o valor None
def verificar_idade(idade):
    try:
        if idade < 18:
            raise ValueError('Menores de idade não são permitidos')
        return 'Acesso liberado'
    except ValueError as erro:
        print(f'Erro: {erro}')
        return None

idade = int(input('Digite a sua idade: '))
resultado = verificar_idade(idade)
print(resultado)
#Exercício 9: Escreva uma função chamada “calcular_raiz” que recebe um número como parâmetro e retorna a raiz quadrada desse número. Caso o número seja negativo,  função deve lançar uma exceção do tipo “ValueError” com a mensagem “Não é possível calcular a raiz quadrada de um número negativo!”.
import math
def calcular_raiz(numero):
    try:
        if numero < 0:
            raise ValueError("Não é possível calcular a raiz quadrada de um número negativo!")
        return math.sqrt(numero)
    except ValueError as erro:
        print(f"Erro capturado: {erro}")
        return None
print(calcular_raiz(16))  
print(calcular_raiz(-9))  


   



    
