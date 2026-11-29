"""Train a single linear neuron using NumPy and manual gradient descent."""

import numpy as np
import matplotlib.pyplot as plt


def make_dataset(n_samples: int = 100, seed: int = 42):
    """Generate noisy examples from y = 3x + 2."""
    rng = np.random.default_rng(seed)
    x = rng.uniform(-2.0, 2.0, size=(n_samples, 1))
    noise = rng.normal(0.0, 0.5, size=(n_samples, 1))
    y = 3.0 * x + 2.0 + noise
    return x, y


def predict(x, weight, bias):
    """Forward pass: y_hat = w*x + b."""
    return weight * x + bias


def mean_squared_error(y_pred, y_true):
    """Return the average squared prediction error."""
    return np.mean((y_pred - y_true) ** 2)


def train(x, y, learning_rate=0.05, epochs=1000):
    """Learn weight and bias using manually calculated gradients."""
    rng = np.random.default_rng(7)
    weight = float(rng.normal())
    bias = 0.0
    n_samples = x.shape[0]
    losses = []

    for epoch in range(epochs):
        # 1. Forward pass: make predictions.
        y_pred = predict(x, weight, bias)

        # 2. Calculate loss.
        loss = mean_squared_error(y_pred, y)
        losses.append(loss)

        # 3. Backward pass: calculate dL/dw and dL/db.
        error = y_pred - y
        dw = (2.0 / n_samples) * np.sum(error * x)
        db = (2.0 / n_samples) * np.sum(error)

        # 4. Gradient descent: update parameters.
        weight -= learning_rate * dw
        bias -= learning_rate * db

    return weight, bias, losses


def main():
    x, y = make_dataset()

    weight, bias, losses = train(
        x,
        y,
        learning_rate=0.05,
        epochs=1000,
    )

    print(f"Learned weight: {weight:.3f} (target is approximately 3.0)")
    print(f"Learned bias:   {bias:.3f} (target is approximately 2.0)")
    print(f"Final MSE:      {losses[-1]:.4f}")

    x_line = np.linspace(x.min(), x.max(), 200).reshape(-1, 1)
    y_line = predict(x_line, weight, bias)

    fig, axes = plt.subplots(1, 2, figsize=(11, 4))

    axes[0].scatter(x, y, alpha=0.65, label="Training data")
    axes[0].plot(x_line, y_line, color="crimson", label="Learned model")
    axes[0].set_title("Single Neuron: Linear Regression")
    axes[0].set_xlabel("x")
    axes[0].set_ylabel("y")
    axes[0].legend()
    axes[0].grid(alpha=0.25)

    axes[1].plot(losses)
    axes[1].set_title("Training Loss")
    axes[1].set_xlabel("Epoch")
    axes[1].set_ylabel("MSE")
    axes[1].grid(alpha=0.25)

    fig.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
