from minhastats import media, minimo, maximo
dados = [10,20,30]
resultado = media(dados)
print ("A média é:", media(dados))
print("o menor valor é:", minimo(dados))
print("o maior valor é:", maximo(dados))
print("A amplitude é:", maximo(dados) - minimo(dados))
soma = 0
import minhastats
numeros = [10, 20, 30, 15] # type: ignore
resultado_variancia = minhastats.variancia(numeros)
print("A variância é:", resultado_variancia)

resultado_desvio_padrao = minhastats.desvio_padrao(numeros)
print("O desvio padrão é:", resultado)
