#Exercício 1: Crie um arquivo de texto chamado “mensagem.txt” e escreva nele uma frase de sua escolha
with open('Mensagen.txt' , 'w') as arquivo:
    arquivo.write('Feliz natal')
    print(arquivo)
#Exercício 2: Abra o arquivo “mensagem.txt” criado anteriormente e leia o seu conteúdo.
with open('Mensagen.txt' , 'r') as arquivo_leitura:
    arquivo_leitura.read()
    print(arquivo_leitura)