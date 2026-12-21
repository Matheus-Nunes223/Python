def calcular_media_mediana(notas):
    media = sum(notas) / len(notas)

    if len(notas) % 2 == 1:
        mediana = notas[len(notas) // 2]
    else:
        mediana = (notas[len(notas) // 2 - 1] + notas[len(notas) // 2]) / 2
    return media,mediana


notas = []

tamanho_notas = int(input('Digite quantas notas serão digitadas: '))

for i in range(tamanho_notas):
    nota = float(input('Digite a nota: '))
    notas.append(nota)

notas.sort()
media, mediana= calcular_media_mediana(notas)
print(f'A média de {notas} é {media}')
print(f'A mediana de {notas} é {mediana}')
