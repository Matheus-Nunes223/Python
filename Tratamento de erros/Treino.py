#1
def verifica_temperatura(temperatura):
    try:
        if temperatura < 0:
            raise ValueError('Temperatura invalida')
    except ValueError as erro:
        print(f'{erro}')
        return None
    return 'Temperatura Valida'
#2
def validar_nota(nota):
    try:
        if(nota < 0 or nota > 10):
            raise ValueError('Nota invalida')
        else:
            return'Nota valida'
    except ValueError as erro:
        print(f'{erro}')
        return None