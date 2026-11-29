# 01 — Single Neuron: Linear Regression with NumPy

This first experiment implements the simplest trainable neuron:

\\[
\\hat{y} = wx + b
\\]

The model learns the weight `w` and bias `b` from examples. We use mean squared error (MSE):

\\[
L(w,b)=\\frac{1}{N}\\sum_{i=1}^{N}(\\hat{y}_i-y_i)^2
\\]

For this model, the gradients are:

\\[
\\frac{\\partial L}{\\partial w}
=\\frac{2}{N}\\sum_{i=1}^{N}(\\hat{y}_i-y_i)x_i
\\]

\\[
\\frac{\\partial L}{\\partial b}
=\\frac{2}{N}\\sum_{i=1}^{N}(\\hat{y}_i-y_i)
\\]

Gradient descent updates the parameters in the direction that reduces the loss:

\\[
w \\leftarrow w-\\eta\\frac{\\partial L}{\\partial w},
\\qquad
b \\leftarrow b-\\eta\\frac{\\partial L}{\\partial b}
\\]

Here, `eta` is the learning rate.

## Run

From the repository root:

```bash
python 01-deep-learning/01-single-neuron-regression/main.py
```

The script prints the learned parameters and displays:
- the generated data and fitted line;
- the training loss over iterations.

## Exercises

1. Change the learning rate from `0.05` to `0.5`. What changes?
2. Change it to `0.001`. How does convergence change?
3. Set the number of training iterations to `20`, then to `2000`.
4. Find the lines that calculate `dw` and `db`. Explain why each formula contains those terms.
5. Modify the data-generating equation in `main.py`. Can the model recover the new weight and bias?

Do not just report that the graph looks right. Explain the relationship between the loss, gradients, learning rate, and parameter updates.
