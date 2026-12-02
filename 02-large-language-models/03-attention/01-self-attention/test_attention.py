import numpy as np

from main import (
    MultiHeadSelfAttention,
    SelfAttention,
    causal_mask,
    scaled_dot_product_attention,
    softmax,
)


def test_softmax_rows_sum_to_one():
    scores = np.array([[1.0, 2.0, 3.0], [1000.0, 1001.0, 1002.0]])
    probabilities = softmax(scores, axis=-1)
    np.testing.assert_allclose(probabilities.sum(axis=-1), np.ones(2))
    assert np.all(probabilities >= 0.0)


def test_scaled_dot_product_attention_shapes():
    rng = np.random.default_rng(0)
    query = rng.normal(size=(3, 4))
    key = rng.normal(size=(3, 4))
    value = rng.normal(size=(3, 5))

    output, weights = scaled_dot_product_attention(query, key, value)

    assert output.shape == (3, 5)
    assert weights.shape == (3, 3)
    np.testing.assert_allclose(weights.sum(axis=-1), np.ones(3))


def test_causal_mask_blocks_future_positions():
    mask = causal_mask(4)
    assert mask.shape == (4, 4)
    assert np.array_equal(mask, np.tril(np.ones((4, 4), dtype=bool)))

    rng = np.random.default_rng(1)
    x = rng.normal(size=(4, 6))
    attention = SelfAttention(d_model=6, rng=rng)
    _, weights = attention.forward(x, mask=mask)

    for query_position in range(4):
        assert np.all(weights[query_position, query_position + 1 :] == 0.0)


def test_future_token_does_not_change_earlier_causal_outputs():
    rng = np.random.default_rng(2)
    x1 = rng.normal(size=(3, 4))
    x2 = x1.copy()
    x2[2] = np.array([100.0, -100.0, 50.0, -50.0])

    attention = SelfAttention(d_model=4, rng=rng)
    mask = causal_mask(3)

    output1, _ = attention.forward(x1, mask=mask)
    output2, _ = attention.forward(x2, mask=mask)

    np.testing.assert_allclose(output1[:2], output2[:2], atol=1e-10)


def test_multi_head_attention_shapes():
    rng = np.random.default_rng(3)
    x = rng.normal(size=(5, 8))
    attention = MultiHeadSelfAttention(d_model=8, num_heads=2, rng=rng)

    output, weights = attention.forward(x, mask=causal_mask(5))

    assert output.shape == (5, 8)
    assert weights.shape == (2, 5, 5)
    np.testing.assert_allclose(weights.sum(axis=-1), np.ones((2, 5)))


def test_multi_head_requires_divisible_dimensions():
    rng = np.random.default_rng(4)
    try:
        MultiHeadSelfAttention(d_model=7, num_heads=2, rng=rng)
    except ValueError as error:
        assert "divisible" in str(error)
    else:
        raise AssertionError("Expected ValueError for incompatible dimensions.")
