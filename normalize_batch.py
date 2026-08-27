"""Normalizacao de scores para uso em um lote de inferencia."""

import math


def normalize_batch(scores: list[float]) -> list[float]:
    """Aplica normalizacao min-max e retorna valores no intervalo [0, 1]."""
    if not scores:
        raise ValueError("scores nao pode ser vazio")

    values = [float(score) for score in scores]
    if not all(math.isfinite(score) for score in values):
        raise ValueError("scores deve conter apenas valores finitos")

    minimum = min(values)
    maximum = max(values)
    span = maximum - minimum

    if span == 0.0:
        return [0.0] * len(values)

    return [(score - minimum) / span for score in values]
