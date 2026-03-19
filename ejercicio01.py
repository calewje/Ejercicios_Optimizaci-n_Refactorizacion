""" 1 -Análisis de código """
numeros = [1,2,3,4,5]
total=0
for i in range(len(numeros)):
    total=total+numeros[i]
print(total)

# Qué hace el codigo?
    # suma todos los numeros que contiene la lista
    # recoriendo con for las posiciones para poder sumar el contenido de estas
    # para  ir guardando en "total" e imorimirlo
# Qué problemas de estilo tiene?
    # que utilizamos "range(len(numeros))" 

# Cómo podría mejorarse 
    # se puede iterar directamente sobre el objetos
    # utilizar la funcion sum()