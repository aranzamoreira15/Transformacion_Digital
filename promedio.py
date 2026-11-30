
def calcular_promedio(numeros):
    """
    Calcula el promedio de una lista de números.

    Args:
        numeros (list): Lista de números.

    Returns:
        float: Promedio de los números.
    """
    if not numeros:
        return 0

    return sum(numeros) / len(numeros)


# Ejemplo de uso
valores = [8, 9, 10, 7, 6]
promedio = calcular_promedio(valores)

print("El promedio es:", promedio)
