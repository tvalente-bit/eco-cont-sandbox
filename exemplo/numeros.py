"""Funções pequenas, só para dar aos testes algo a conferir."""


def somar(a, b):
    """Soma dois números."""
    return a + b


def media(valores):
    """Média aritmética de uma sequência não vazia."""
    valores = list(valores)
    if not valores:
        raise ValueError("media de sequencia vazia")
    return sum(valores) / len(valores)


def mediana(valores):
    """Mediana de uma sequência não vazia."""
    ordenados = sorted(valores)
    if not ordenados:
        raise ValueError("mediana de sequencia vazia")
    meio = len(ordenados) // 2
    if len(ordenados) % 2:
        return ordenados[meio]
    return (ordenados[meio - 1] + ordenados[meio]) / 2
