import numpy as np
from sklearn.linear_model import LinearRegression, Ridge, Lasso
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error

rng = np.random.default_rng(42)
x = rng.normal(size=(300, 12))
y = 3*x[:,0] - 2*x[:,1] + rng.normal(size=len(x))
xt, xv, yt, yv = train_test_split(x, y, test_size=.25, random_state=42)
for model in [LinearRegression(), Ridge(alpha=1), Ridge(alpha=100), Lasso(alpha=.1)]:
    model.fit(xt, yt)
    print(model, "test MSE", mean_squared_error(yv, model.predict(xv)))
    assert model.predict(xv).shape == yv.shape
