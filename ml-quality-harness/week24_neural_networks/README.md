# Week 24: Neural network concepts

**Learn:** Neurons, layers, weights, biases, activations, loss, the forward pass and backpropagation, at a conceptual level.

**Read:** [3Blue1Brown: neural networks](https://www.3blue1brown.com/topics/neural-networks), [TensorFlow Playground](https://playground.tensorflow.org/), [Google: neural networks](https://developers.google.com/machine-learning/crash-course/neural-networks)

## 1. Exercises

Complete the functions in [exercises.py](exercises.py), then run:

```powershell
python -m pytest checks/test_week24.py
```

## 2. Assignment

File: [tiny_network.py](tiny_network.py)

Complete a tiny network that learns XOR, a problem that no single neuron can solve. Then change the hidden-layer size and learning rate, record what happens and draw an annotated network diagram in `notes.md`. Try seed 0 as well: the same network can get stuck on an unlucky start. Stop after six experiments: the aim is understanding, not the best score.

## 3. Predict the output

Write down your prediction before you open the answer.

**Question 1**

```python
def relu(x):
    return max(0, x)

print([relu(x) for x in (-2, 0, 3)])
```

<details><summary>Answer</summary>

```text
[0, 0, 3]
```

ReLU passes positive values through and turns the rest into 0.

</details>

**Question 2**

```python
w = 1.0
for _ in range(3):
    gradient = 2 * (w - 3)
    w = w - 0.5 * gradient
print(w)
```

<details><summary>Answer</summary>

```text
3.0
```

The loss is (w - 3) squared. This learning rate reaches the minimum in one step and stays there.

</details>

**Question 3**

```python
w = 1.0
for _ in range(3):
    gradient = 2 * (w - 3)
    w = w - 1.5 * gradient
print(w)
```

<details><summary>Answer</summary>

```text
19.0
```

With a learning rate that is too large, each step overshoots further: 7, then -5, then 19.

</details>

## 4. Explain without notes

Answer aloud or in [notes.md](notes.md):

1. How is a weight updated? Use the words loss, gradient and learning rate.
2. Why does a network need a non-linear activation?
3. Why is a low training loss not enough to call a model good?

## Definition of done

- [ ] All automated checks for this week pass
- [ ] My diagram labels the weights, biases, activations and loss
- [ ] The experiment log has at least six runs
- [ ] I can explain how weights are updated and why training loss alone is not enough
