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


def mediana(numeros):
    numeros = sorted(numeros)
    n = len(numeros)

    if n == 0:
        raise ValueError("A lista não pode estar vazia")

    meio = n // 2
    if n % 2 == 0:
        return (numeros[meio - 1] + numeros[meio]) / 2
    return numeros[meio]


def quartis(numeros):
    numeros = sorted(numeros)
    n = len(numeros)

    if n == 0:
        raise ValueError("A lista não pode estar vazia")

    q2 = mediana(numeros)

    if n % 2 == 0:
        q1 = mediana(numeros[: n // 2])
        q3 = mediana(numeros[n // 2 :])
    else:
        q1 = mediana(numeros[: n // 2])
        q3 = mediana(numeros[n // 2 + 1 :])

    return q1, q2, q3

def coeficiente_variacao(numeros):
    media_valor = media(numeros)
    desvio_padrao_valor = desvio_padrao(numeros)
    return (desvio_padrao_valor / media_valor) * 100

def covariancia(x, y):
    if len(x) != len(y):
        raise ValueError("As listas devem ter o mesmo tamanho")
    media_x = media(x)
    media_y = media(y)
    soma = sum((x[i] - media_x) * (y[i] - media_y) for i in range(len(x)))
    return soma / len(x)

def correlacao_pearson(x, y):
    cov = covariancia(x, y)
    desvio_x = desvio_padrao(x)
    desvio_y = desvio_padrao(y)
    return cov / (desvio_x * desvio_y)