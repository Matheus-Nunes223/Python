#Exercício 1: Crie uma função chamada saudacao que recebe o nome de uma pessoa como parâmetro e imprime a seguinte mensagem: “Olá, [nome]!”
def saudação(nome):
    print(f'Olá {nome}')

nome = input('Digite o seu nome')
saudação(nome)
#Exercício 2: Crie uma função chamada soma que recebe dois números como parâmetros e retorna a soma deles.
def soma(numero1,numero2):
    return numero1 + numero2

numero1 = int(input('Digite o primeiro número: '))
numero2 = int(input('Digite o segundo número: '))
resultado = soma(numero1,numero2)
print(f'A soma entre {numero1} e {numero2} é igual a {resultado}')
#Exercício 3: Crie uma função chamada multiplicacao que recebe dois números como parâmetros e retorna o resultado da multiplicação deles.
def multiplicação(numero1,numero2):
    return numero1 * numero2

numero1 = int(input('Digite o primeiro número: '))
numero2 = int(input('Digite o segundo número: '))
resultado = multiplicação(numero1,numero2)
print(f'O resultado da multiplicação entre {numero1} e {numero2} é {resultado}')
#Exercício 4: Crie uma função chamada media que recebe uma lista de números como parâmetro e retorna a média aritmética desses números.
def media(numeros):
    return sum(numeros)/len(numeros)

numeros = []
tamanho = int(input('Digite o tamanho da lista: '))
for i in range(tamanho):
    numero = int(input('Digite um numero: '))
    numeros.append(numero)

resultado = media(numeros)
print(f'A média de {numeros} é {resultado}')
#Exercício 5: Crie uma função chamada maior que recebe uma lista de números como parâmetro e retorna o maior número presente nessa lista
def maior(numeros):
    return max(numeros)

numeros = []
tamanho = int(input('Digite o tamanho da lista: '))
for i in range(tamanho):
    numero = int(input('Digite um numero: '))
    numeros.append(numero)

resultado = maior(numeros)
print(f'O maior número de {numeros} é {resultado}')
#Exercício 6: Crie uma função chamada verifica_par que recebe um número como parâmetro e retorna True se o número for par e False caso contrário.
def verifica_par(numero):
    return numero % 2 == 0

numero = int(input('Digite um número: '))
resultado = verifica_par(numero)
print(f'{resultado}')
#Exercício 7: Crie uma função chamada conta_vogais que recebe uma string como parâmetro e retorna a quantidade de vogais presentes nessa string.
def conta_vogais(frase):
    vogais = 'aeiou'
    contagem = 0
    for letra in frase:
        if letra.lower() in vogais:
            contagem +=1
    return contagem

frase = input('Digite uma frase: ')
conta = conta_vogais(frase)
print(f'A frase {fase} tem {conta} vogais')
#Exercício 8: Crie uma função chamada e_primo que recebe um número como parâmetro e retorna True se o número for primo e False caso contrário. Um número primo é aquele que só é divisível por 1 e por ele mesmo (por exemplo, 2, 3, 5, 7, 11…).
def e_primo(numero):
    if(numero < 2):
        return False
    for i in range(2, int(numero ** 0.5) + 1):
        if(numero % i == 0):
           return False
    return True

numero = int(input('Digite um número: '))
primo = e_primo(numero)
print(numero)
#Exercício 9: Crie uma função chamada conta_caracteres que recebe uma string como parâmetro e retorna um dicionário com a contagem de cada caractere presente na string. Por exemplo, para a string “banana”, o dicionário retornado seria {'b': 1, 'a': 3, 'n': 2}.
def conta_caracteres(frase):
    contagem = {}
    for caractere in frase:
        if caractere in contagem:
            contagem[caractere] += 1
        else:
            contagem[caractere] = 1
    return contagem

frase = input('Digite uma frase: ')
conta = conta_caracteres(frase)
print(conta)
#Exercício 10: Crie uma função chamada remove_caracteres que recebe uma string e uma lista de caracteres como parâmetros e retorna a string sem os caracteres presentes na lista. Por exemplo, para a string “python” e a lista de caracteres [‘p’, ‘y’], o resultado seria “thon”.
def remove_caracteres(texto, lista_caracteres):
  resultado = ""
  for letra in texto:
    if letra not in lista_caracteres:
      resultado += letra
  return resultado


palavra = "python"
caracteres_remover = ["p", "y"]

print(remove_caracteres(palavra, caracteres_remover))  
#Exercício 11: Crie uma função chamada calcula_idade que recebe o ano atual e o ano de nascimento de uma pessoa como parâmetros e retorna a idade dessa pessoa.
def calcula_idade(ano_atual,ano_nascimento):
    return ano_atual - ano_nascimento

ano_atual = int(input('Digite o ano atual: '))
ano_nascimento = int(input('Digite o seu ano de nascimento: '))

idade = calcula_idade(ano_atual,ano_nascimento)
print(f'Voce tem {idade} anos')
#Exercício 12: Crie uma função chamada imprime_quadrado que recebe um número como parâmetro e imprime um quadrado de asteriscos com o tamanho correspondente
def imprime_quadrado(numero):
    for i in range(numero):
        print('*' * numero)

numero = int(input('Digite um numero'))
quadrado = imprime_quadrado(numero)
print(quadrado)
#Exercício 13: Crie uma função chamada calcula_dobro_metade que recebe um número como parâmetro e retorna uma tupla contendo o dobro e a metade desse número, nessa ordem.
def calcula_dobro_metade(numero):
   dobro = numero * 2
   metade = numero / 2
   return(dobro,metedade)

numero = int(input('Digite um numero: '))
resultado = calcula_dobro_metade(numero)
print(resultado)
#Exercício 14: Crie uma função chamada inverter_palavra que recebe uma palavra como parâmetro e retorna a mesma palavra, porém invertida. Por exemplo, para a palavra “python”, a função deve retornar “nohtyp”
def inverter_palavra(frase):
    return frase[::-1]

frase = input('Digite um frase: ')
frase_invertida = inverter_palavra(frase)
print(f'A frase {frase} invertida fica {frase_invertida}')
#Exercício 15: Crie uma função chamada calcular_parcela que recebe o valor total da compra, a quantidade de parcelas e a taxa de juros como parâmetros e retorna o valor de cada parcela, considerando o juros. A fórmula para o cálculo do valor de cada parcela é: (valor_total / quantidade_parcelas) * (1 + taxa_juros).
def calcular_parcela(valor_total,qtd_parcelas,taxa):
    return (valor_total / qtd_parcelas) * (1 + taxa)

valor_total = float(input('Digite o valor total de sua compra : '))
qtd_parcelas = int(input('Digite a quantidade de parcelas : '))
taxa = float(input('Digite a taxa: '))
valor_parcela = calcular_parcela(valor_total, qtd_parcelas, taxa)
print(f'O valor de cada parcela é {valor_parcela}')
     