#Exercício 1: Crie uma lista chamada frutas com 3 elementos do tipo string que representem nomes de frutas. Não se esqueça de imprimir a lista
frutas = ['Maça', 'Banana', 'Melancia']
for fruta in frutas:
    print(fruta)
#Exercício 2: Crie uma lista chamada numeros com 5 elementos do tipo inteiro. Em seguida, imprima apenas o terceiro elemento da lista
numeros = [1,2,3,4,5]
print(numeros[2])
#Exercício 3: Crie uma lista chamada nomes com 4 nomes de pessoas. Em seguida, substitua o segundo nome da lista pelo seu próprio nome. Por fim, imprima a lista atualizada.
nomes = ['José', 'Kanye West', 'João', 'Lucas']
nomes.insert(1,'Matheus')
for nome in nomes:
    print(nome)
#Exercício 4: Crie uma lista chamada notas com 5 notas (float) de um aluno. Calcule e imprima a média das notas.
notas = [5.5, 6.5, 7.0, 8.5, 10.0]
soma = 0
quantidade = 0
for nota in notas: 
   soma += nota
   quantidade+= 1
media = float(soma/quantidade)
print(media)
#Outra maneira de se fazer o problema:
notas = [7.5, 8.0, 6.5, 9.0, 10.0]
media = sum(notas) / len(notas)
print(f"A média das notas é: {media:.2f}")
#Exercício 5: Crie uma lista chamada numeros com os números de 1 a 10. Em seguida, imprima apenas os números pares
numeros = [1,2,3,4,5,6,7,8,9,10]
for numero in numeros:
    if(numero % 2 == 0):
        print(numero)
#Exercício 6: Considere a seguinte lista: frutas = ['banana', 'maçã', 'uva', 'abacaxi', 'morango']. Imprima o primeiro e o último elemento da lista.
frutas = ['banana', 'maçã', 'uva', 'abacaxi', 'morango']
print(frutas[0])
print(frutas[4])#Aqui pode-se usar o indicie -1 também
#Exercício 7: Crie uma lista chamada numeros com os números de 1 a 5. Utilize um loop for para imprimir cada número da lista.
numeros = [1,2,3,4,5]
for numero in numeros:
    print(numero)
#Exercício 8: Considere a seguinte lista: idades = [18, 25, 32, 47, 53, 60]. Utilize um loop for para imprimir apenas as idades maiores que 30.
idades = [18, 25, 32, 47, 53, 60]
for idade in idades:
    if(idade > 30):
        print(idade)
#Exercício 9: Considere a seguinte lista: numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]. Utilize o slicing para imprimir os números de 3 a 8.
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
lista_2 = numeros[2:8:1]
print(lista_2)
#Exercício 10: Crie uma lista chamada letras com as letras de A a J. Utilize o slicing para imprimir as letras de C a G.
letras = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J']
lista_2 = letras[2:7:1]
print(lista_2)
#Exercício 11: Crie uma lista chamada cores com 5 cores diferentes. Utilize o método sort() para ordenar a lista em ordem alfabética. Imprima a lista ordenada.
cores = ['Azul', 'Vermelho', 'Amarelo', 'Roxo', 'Marrom']
cores.sort()
print(cores)
#Exercício 12: Crie uma lista chamada numeros com 3 números repetidos. Utilize o método count() para contar quantas vezes o número 3 aparece na lista. Imprima o resultado.
numeros = [3,1,3,2,3,5,3]
print(numeros.count(3))
#Exercício 13: Crie uma lista chamada frutas com 3 elementos. Utilize o método append() para adicionar mais uma fruta à lista. Imprima a lista atualizada.
frutas = ['Maça', 'Banana', 'Manga']
frutas.append('Mexerica')
print(frutas)
#Exercício 14: Crie uma lista chamada numeros com os números de 1 a 3. Utilize o método reverse() para inverter a ordem dos números na lista. Imprima a lista invertida.
numeros = [1,2,3]
numeros.reverse()
print(numeros)
#xercício 15: Crie uma lista chamada animais com 5 elementos. Utilize o método pop() para remover o terceiro elemento da lista. Imprima a lista após a remoção.
animais = ['Macaco','Leão', 'Peixe', 'Cachorro', 'Elefante']
animais.pop(2)
print(animais)