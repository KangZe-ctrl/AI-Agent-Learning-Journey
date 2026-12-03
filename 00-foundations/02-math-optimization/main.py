import numpy as np

rng = np.random.default_rng(42)
x = rng.normal(2, 3, 10000)
print("mean, variance:", x.mean(), x.var())
a = np.array([[2., 1.], [1., 2.]])
eigenvalues, u = np.linalg.eigh(a)
np.testing.assert_allclose(a @ u, u * eigenvalues)
def loss(w):
    return np.sum((w - 3)**2)
w = np.array([0., 1.])
eps = 1e-6
g = np.array([(loss(w + eps * v)-loss(w-eps*v))/(2*eps) for v in np.eye(2)])
np.testing.assert_allclose(g, 2*(w-3), atol=1e-7)
for _ in range(50):
    w -= .1 * 2*(w-3)
assert loss(w) < 1e-7
print("Optimum:", w, "Bayes example:", .9*.01/(.9*.01+.05*.99))
