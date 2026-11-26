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
