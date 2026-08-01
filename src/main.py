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


from minhastats import mediana, quartis
numeros = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
print("media:", (dados))
print("mediana:", (dados))
print("amplitude:", (dados))
print("variancia:", (dados))
print("desvio_padrao:",  (dados))
print("quartis:",  (dados))
print("coeficiente_variacao:", (dados))

x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]

print("covariancia:", (x, y))
print("correlacao_pearson:", (x, y))