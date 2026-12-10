"""Classificador softmax para três classes, com entropia cruzada.

Rode: python 04_softmax_tres_classes.py
"""
import numpy as np

rng = np.random.default_rng(3)
centros = np.array([[0, 2], [-2, -1], [2, -1]])
X = np.concatenate([rng.normal(c, 0.7, (80, 2)) for c in centros])
y = np.repeat([0, 1, 2], 80)
Y = np.eye(3)[y]                        # one-hot: classe 1 vira [0, 1, 0]


def softmax(Z):
    E = np.exp(Z - Z.max(axis=1, keepdims=True))
    return E / E.sum(axis=1, keepdims=True)


W, b = np.zeros((2, 3)), np.zeros(3)
for epoca in range(201):
    P = softmax(X @ W + b)
    perda = -np.mean(np.sum(Y * np.log(P + 1e-12), axis=1))
    W -= 0.5 * X.T @ (P - Y) / len(X)
    b -= 0.5 * np.mean(P - Y, axis=0)
    if epoca % 50 == 0:
        print(f"época {epoca:3}  perda {perda:.3f}  acerto {np.mean(P.argmax(1) == y):.0%}")

novo = np.array([[0.1, 0.0]])
print("ponto perto do meio:", softmax(novo @ W + b).round(2), "← incerto entre as três")

# A soma de cada linha de P é 1. Confira com print(P.sum(axis=1)[:5]).
