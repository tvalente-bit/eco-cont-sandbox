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
    valores = sorted(valores)
    if not valores:
        raise ValueError("mediana de sequencia vazia")
    meio = len(valores) // 2
    if len(valores) % 2:
        return valores[meio]
    return (valores[meio - 1] + valores[meio]) / 2
