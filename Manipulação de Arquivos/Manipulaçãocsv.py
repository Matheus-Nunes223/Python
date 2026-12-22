# 1) Ler o arquivo de entrada CSV
# 2) Processamento(retirada de campo ID e junção de campo NOME e SOBRENOME)
# 3) GRavação do arquivo CSV na saída
resultados = []
with open("./Manipulação De Arquivos/cadastro.csv", "r") as arquivo_entrada:
    linhas = arquivo_entrada.readlines()[1:]#Isso aqui remove o cabeçalho do arquivo csv

    for linha in linhas:
        dados = linha.split(',')
        email = dados[3].replace("\n","")
        resultados.append(f'{dados[1]} {dados[2]}, {email} \n')

with open("./Manipulação de Arquivos/cadastro_saida.csv", "w") as arquivo_saida:
    for resultado in resultados:
        arquivo_saida.write(resultado)