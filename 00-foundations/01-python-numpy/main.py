from dataclasses import dataclass
import numpy as np

@dataclass
class Linear:
    w: np.ndarray
    b: float
    def __call__(self, x):
        return x @ self.w + self.b

rng = np.random.default_rng(42)
x = rng.normal(size=(10, 3))
model = Linear(np.array([1., 2., -1.]), 0.5)
y = model(x)
manual = np.array([sum(row * model.w) + model.b for row in x])
np.testing.assert_allclose(y, manual)
print("Input:", x.shape, "output:", y.shape, "mean:", y.mean())
