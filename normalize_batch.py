"""Normalizacao de scores para uso em um lote de inferencia."""


def normalize_batch(scores: list[float]) -> list[float]:
    """Aplica normalizacao min-max a um lote de scores."""
    minimum = min(scores)
    maximum = max(scores)
    span = maximum - minimum
    return [(score - minimum) / span for score in scores]
