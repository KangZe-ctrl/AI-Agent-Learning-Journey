import numpy as np
from main import LayerNorm, TransformerBlock, position_encoding, softmax


def test_layer_norm():
    x = np.array([[2., 4., 6.], [1., 3., 9.]])
    y = LayerNorm(3)(x)
    np.testing.assert_allclose(y.mean(-1), 0, atol=1e-10)
    np.testing.assert_allclose(y.var(-1), 1, atol=1e-5)
    assert np.isfinite(LayerNorm(3)(np.ones((2, 3)))).all()


def test_shapes_and_mask():
    rng = np.random.default_rng(42)
    x = rng.normal(size=(4, 8))
    for pre in (True, False):
        block = TransformerBlock(8, 2, 32, rng, pre)
        y, a = block(x)
        assert y.shape == (4, 8) and a.shape == (2, 4, 4)
        np.testing.assert_allclose(a.sum(-1), 1)
        assert np.all(a[:, np.triu_indices(4, 1)[0], np.triu_indices(4, 1)[1]] == 0)


def test_future_invariance():
    rng = np.random.default_rng(7)
    x = rng.normal(size=(4, 8))
    changed = x.copy()
    changed[-1] += np.arange(8) * 10
    for pre in (True, False):
        block = TransformerBlock(8, 2, 32, rng, pre)
        np.testing.assert_allclose(block(x)[0][:-1], block(changed)[0][:-1], atol=1e-10)


def test_residual_identity():
    rng = np.random.default_rng(8)
    x = rng.normal(size=(4, 8))
    block = TransformerBlock(8, 2, 32, rng)
    block.attn.wo[:] = 0
    block.ffn.w2[:] = 0
    np.testing.assert_allclose(block(x)[0], x)


def test_position_and_softmax():
    p = position_encoding(4, 7)
    assert p.shape == (4, 7) and not np.allclose(p[0], p[1])
    np.testing.assert_allclose(softmax(np.array([[1000., 1001.]])).sum(-1), 1)
