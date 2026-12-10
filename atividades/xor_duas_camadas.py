"""Aula 11: uma rede com camada escondida aprende o XOU, com retropropagação feita à mão.

Rode:  python xor_duas_camadas.py
"""
import numpy as np

rng = np.random.default_rng(0)
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
y = np.array([[0], [1], [1], [0]], dtype=float)

sig = lambda z: 1 / (1 + np.exp(-z))

# 2 entradas -> 4 neurônios escondidos -> 1 saída
W1, b1 = rng.normal(0, 1, (2, 4)), np.zeros(4)
W2, b2 = rng.normal(0, 1, (4, 1)), np.zeros(1)
taxa = 1.0

for passo in range(5001):
    # ida
    h = sig(X @ W1 + b1)
    p = sig(h @ W2 + b2)
    perda = np.mean((p - y) ** 2)

    # volta: regra da cadeia, da saída para a entrada
    dp = 2 * (p - y) / len(X) * p * (1 - p)
    dW2, db2 = h.T @ dp, dp.sum(0)
    dh = dp @ W2.T * h * (1 - h)
    dW1, db1 = X.T @ dh, dh.sum(0)

    W1 -= taxa * dW1; b1 -= taxa * db1
    W2 -= taxa * dW2; b2 -= taxa * db2

    if passo % 1000 == 0:
        print(f"passo {passo:4}  perda {perda:.4f}")

print("\nentrada  saída")
for xi, pi in zip(X.astype(int), p.ravel()):
    print(f"{xi}   {pi:.3f}")
