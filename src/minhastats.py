def media(lista):
    soma = sum(lista)
    quantidade = len(lista)
    resultado = soma / quantidade
    return resultado 

def minimo(lista):
    return min(lista)

def maximo(lista):
    return max(lista)

def amplitude(lista):
    return maximo(lista) - minimo(lista)


def variancia(numeros):
    media = sum(numeros) / len(numeros)
    soma = sum((x - media) ** 2 for x in numeros)
    return soma / len(numeros)

import math
def desvio_padrao(numeros):
    var = variancia(numeros)
    return math.sqrt(var)


