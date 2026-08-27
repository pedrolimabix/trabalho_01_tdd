from hypothesis import given, strategies as st


def normalize_batch_buggy(scores: list[float]) -> list[float]:
    """Mutante: usa o maximo como denominador."""
    minimum = min(scores)
    maximum = max(scores)
    return [(score - minimum) / maximum for score in scores]


@given(
    st.lists(
        st.floats(allow_nan=False, allow_infinity=False, width=32),
        min_size=1,
    )
)
def test_buggy_version_output_is_always_within_bounds(scores):
    result = normalize_batch_buggy(scores)
    assert all(0.0 <= value <= 1.0 for value in result)
