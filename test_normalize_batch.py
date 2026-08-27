import math

import pytest
from hypothesis import given, strategies as st

from normalize_batch import normalize_batch


def test_normalize_batch_maps_min_to_zero_and_max_to_one():
    assert normalize_batch([0.0, 5.0, 10.0]) == [0.0, 0.5, 1.0]


def test_normalize_batch_handles_constant_list_with_zeros():
    assert normalize_batch([3.0, 3.0, 3.0]) == [0.0, 0.0, 0.0]


def test_normalize_batch_rejects_empty_batch():
    with pytest.raises(ValueError, match="nao pode ser vazio"):
        normalize_batch([])


@pytest.mark.parametrize("invalid", [[math.nan], [math.inf], [-math.inf]])
def test_normalize_batch_rejects_non_finite_values(invalid):
    with pytest.raises(ValueError, match="valores finitos"):
        normalize_batch(invalid)


finite_scores = st.floats(
    allow_nan=False,
    allow_infinity=False,
    width=32,
)


@given(st.lists(finite_scores, min_size=1))
def test_normalize_batch_output_always_within_bounds(scores):
    result = normalize_batch(scores)
    assert all(0.0 <= value <= 1.0 for value in result)


@given(st.lists(finite_scores, min_size=2))
def test_normalize_batch_preserves_relative_order(scores):
    result = normalize_batch(scores)
    for index, left in enumerate(scores):
        for right_index in range(index + 1, len(scores)):
            if left <= scores[right_index]:
                assert result[index] <= result[right_index]


@given(st.lists(finite_scores, min_size=1))
def test_normalize_batch_does_not_mutate_input(scores):
    original = scores.copy()

    normalize_batch(scores)

    assert scores == original
