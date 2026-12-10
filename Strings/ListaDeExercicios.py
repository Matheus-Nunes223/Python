#Exercício 1: Crie uma variável chamada frase e atribua a ela uma frase qualquer. Em seguida, imprima a frase na tela.
frase = 'Olá,bom dia'
print(frase)
#Exercício 2: Crie uma variável chamada nome e atribua a ela o seu nome completo. Em seguida, exiba a quantidade de caracteres (incluindo espaços) presentes no seu nome.
nome = 'Matheus Nunes Reis Diniz'
print(len(nome))
#Exercício 3: Crie uma variável chamada email e atribua a ela um endereço de e-mail válido. Em seguida, verifique se o e-mail contém o caractere ‘@’ usando o operador de pertencimento in. Imprima True se o caractere ‘@’ está presente e False caso
email = 'matheus.nunesbsb1@gmail.com'
print('@' in email)
#Exercício 4: Crie uma variável chamada frase_1 e atribua a ela uma frase qualquer. Em seguida, crie uma variável chamada frase_2 e atribua a ela outra frase qualquer. Concatene as duas frases utilizando o operador de adição + e imprima o resultado.
frase1 = 'If you wanna buy half its all there'
frase2= 'Its all there'
print(frase1 + frase2)
#Exercício 5: Crie uma variável chamada texto e atribua a ela um texto qualquer contendo várias palavras. Utilize uma função de string para contar quantas vezes a palavra “python” aparece no texto e imprima o resultado.
texto='Aprender python é mo massa'
print(texto.count('python'))
#Exercício 6: Crie uma variável chamada frase e atribua a ela uma frase qualquer. Utilize uma função de string para converter todos os caracteres da frase para letras maiúsculas e imprima o resultado.
frase = 'frase qualquer'
print(frase.upper())
#Exercício 7: Crie uma variável chamada nome e atribua a ela um nome qualquer. Utilize uma função de string para inverter o nome e imprima o resultado.
nome = 'Matheus Nunes Reis Diniz'
nome_invertido = nome[::-1]
#Exercício 8: Crie uma variável chamada frase e atribua a ela uma frase qualquer contendo pelo menos duas palavras. Utilize uma função de string para dividir a frase em uma lista de palavras e imprima o resultado
frase = 'frase qualquer que contem duas palavras'
print(frase.split())
#Exercício 9: Crie uma variável chamada frase e atribua a ela uma frase qualquer. Utilize uma função de string para contar quantas vezes a letra ‘a’ aparece na frase e imprima o resultado
frase = 'I told her bounce back, I tolde her ouces back'
print(frase.count('a'))
#Exercício 10: Crie uma variável chamada frase e atribua a ela uma frase qualquer. Utilize uma função de string para substituir todas as ocorrências do caractere ‘a’ pelo caractere ‘e’ e imprima o resultado.
frase = 'Froid foi o pai da Psicanálise'
print(frase.replace('a' , 'e'))
#Exercício 11: Crie uma variável chamada nome e atribua a ela o seu nome completo. Utilize uma função de string para encontrar a posição (índice) da primeira ocorrência do sobrenome no nome completo e imprima o resultado.
nome = 'Matheus Nunes Reis Diniz'
print(nome.index('Nunes'))
#Exercício 12: Crie uma variável chamada frase e atribua a ela uma frase qualquer. Utilize a técnica de indexação para imprimir somente a primeira palavra da frase.
frase = 'Primeira palavra da frase é'
print(frase.split()[0])
#Exercício 13: Crie uma variável chamada frase e atribua a ela uma frase qualquer. Utilize a técnica de indexação para imprimir somente a última letra da frase.
frase = 'Última palavra'
print(frase[-1])
#Exercício 14: Crie uma variável chamada frase e atribua a ela uma frase qualquer. Utilize a técnica de indexação para imprimir a segunda palavra da frase.
frase='Sapatos engraçados de mais'
print(frase.split()[1])
#Exercício 15: Crie uma variável chamada frase e atribua a ela uma frase qualquer. Utilize a técnica de indexação para imprimir a frase invertida
frase = "Aprender programação é muito legal"
print(frase[::-1])
