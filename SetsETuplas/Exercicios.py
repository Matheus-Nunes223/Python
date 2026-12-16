#Exercício 1: Crie um set vazio chamado frutas
frutas = set()
#Exercício 2: Adicione as frutas “banana”, “abacaxi” e “manga” ao set frutas
frutas.add('banana')
frutas.add('abacaxi')
frutas.add('manga')
#Exercício 3: Verifique se a fruta “abacaxi” pertence ao set frutas.
abacaxi_existe = 'abacaxi' in frutas
print(abacaxi_existe)
#Exercício 4: Remova a fruta “manga” do set frutas.
frutas.discard('manga')
#Exercício 5: Crie um set frutas2 contendo as frutas “laranja”, “uva” e “banana”.
frutas2 = set('laranja','uva','banana')
print(frutas2)
#Exercício 6: Verifique se o set frutas é subconjunto de frutas2.
print(frutas.issubset(frutas2))
#Exercício 7: Verifique se os sets frutas e frutas2 são disjuntos
print(frutas.isdisjoint(frutas2))
#Exercício 8: Crie um set frutas3 que seja a união dos sets frutas e frutas2.
frutas3 = frutas.union(frutas2)
print(frutas3)
#Exercício 9: Crie um set frutas4 que contenha apenas as frutas que são comuns aos sets frutas e frutas2.
frutas4 = frutas.intersection(frutas2)
print(frutas4)
#Exercício 10: Crie uma tupla chamada coordenadas com as coordenadas x, y e z de um ponto no espaço.
coordenadas = (10,20,30)
print(coordenadas)
#Exercício 11: Acesse o primeiro elemento da tupla coordenadas.
print(coordenadas[0])
#Exercício 12: Tente alterar o valor do segundo elemento da tupla coordenadas para um novo valor
coordenadas[1] = 40
#Exercício 13: Crie uma tupla chamada meses com os nomes dos meses do ano.
meses = ('Janeiro','Fevereiro','Março','Abril','Maio','Junho','Julho','Agosto','Setemrbro','Outubro','Novembro','Dezembro')
#Exercício 14: Conte quantas vezes a string “janeiro” aparece na tupla meses.
print(meses.count('Janeiro'))
#Exercício 15: Crie uma nova tupla meses2 que seja a concatenação da tupla meses com ela mesma.
meses = ('Janeiro','Fevereiro','Março','Abril','Maio','Junho','Julho','Agosto','Setemrbro','Outubro','Novembro','Dezembro')
meses2 = meses + meses
print(meses2)

