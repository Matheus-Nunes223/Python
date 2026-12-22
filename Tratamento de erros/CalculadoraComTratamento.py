def adição(numero1,numero2):
    return numero1 + numero2

def subtração(numero1, numero2):
    return numero1 - numero2

def multiplicação(numero1, numero2):
    return numero1 * numero2

def divisão(numero1, numero2):
    if(numero2 == 0):
       raise ZeroDivisionError('Não é possivel dividir por zero!')
    return numero1 / numero2
    

numero1 = float(input('Digite o primeiro número: '))
numero2 = float(input('Digite o segundo número: '))
operação = input('Digite a operação: ').strip().upper()
while(operação != 'FIM'):
 if(operação == 'SOMA'):
    resultado1 = adição(numero1,numero2)
    print(f'{numero1} + {numero2} = {resultado1}')
 elif(operação == 'SUBTRAÇÃO'):
     resultado2 = subtração(numero1,numero2)
     print(f'{numero1} - {numero2} = {resultado2}')
 elif(operação == 'MULTIPLICAÇÃO'):
    resultado3 = multiplicação(numero1,numero2) 
    print(f'{numero1} * {numero2} = {resultado3}')
 elif(operação == 'DIVISÃO'):
   if(numero2 != 0):
        resultado4 = divisão(numero1,numero2)
        print(f'{numero1} / {numero2} = {resultado4}')
   else:
       print('Não é possivel dividir por 0!')
 else:
    print('Opção invalida!')
 operação = input('Digite uma operação: ').strip().upper()
 if(operação != 'FIM'):
  numero1 = int(input('Digite um novo número: '))
  numero2 = int(input('Digite um novo número : '))