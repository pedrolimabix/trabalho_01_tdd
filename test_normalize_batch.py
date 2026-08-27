from normalize_batch import normalize_batch


def test_normalize_batch_maps_min_to_zero_and_max_to_one():
    assert normalize_batch([0.0, 5.0, 10.0]) == [0.0, 0.5, 1.0]
