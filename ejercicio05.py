"""  5 Ejercicio  """

numeros = [5,10,15,20,25]

""" Debes cerar funciones para:
        calcular primedio
        encontrar máximo
        encontrar mínimo
"""
def calcular_promedio(lista):
    return sum(lista) / len(lista) if lista else 0
def encontrar_maximo(lista):
    return max(lista) if lista else None
def encontrar_minimo(lista):
    return min(lista) if lista else None

print(f"Promedio: {calcular_promedio(numeros)}")
print(f"Maximo: {encontrar_maximo(numeros)}")
print(f"Minimo: {encontrar_minimo(numeros)}")

""" Requisitos """
    # código limpio
    # funciones reutilizables
    # evitar duplicación
