numero1 = int(input('Digite o primeiro número: '))
numero2 = int(input('Digite o segundo número: '))
operacao = input('Digite a operação: ')
if operacao == 'Soma':
    soma = numero1 + numero2
    print(soma)

elif operacao == 'Subtração':
    subtracao = numero1 - numero2
    print(subtracao)

elif operacao == 'Multiplicação':
    multiplicacao = numero1 * numero2
    print(multiplicacao)

else:
    divisao = numero1 / numero2
    print(divisao)