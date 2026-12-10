"""Rede com uma camada escondida aprende uma fronteira curva (duas luas).

Rode: python 03_rede_duas_luas.py          (salva duas_luas.png se tiver matplotlib)
"""
import numpy as np

rng = np.random.default_rng(1)
n = 200
t = rng.uniform(0, np.pi, n)
X = np.r_[np.c_[np.cos(t), np.sin(t)], np.c_[1 - np.cos(t), 0.5 - np.sin(t)]]
X += rng.normal(0, 0.1, X.shape)
y = np.r_[np.zeros(n), np.ones(n)].reshape(-1, 1)

ESCONDIDOS = 16
W1, b1 = rng.normal(0, 1, (2, ESCONDIDOS)), np.zeros(ESCONDIDOS)
W2, b2 = rng.normal(0, 1, (ESCONDIDOS, 1)), np.zeros(1)
sig = lambda z: 1 / (1 + np.exp(-z))

for epoca in range(3001):
    h = np.tanh(X @ W1 + b1)              # camada escondida
    p = sig(h @ W2 + b2)                  # saída
    # retropropagação
    dp = (p - y) / len(y)
    dW2, db2 = h.T @ dp, dp.sum(0)
    dh = dp @ W2.T * (1 - h ** 2)
    dW1, db1 = X.T @ dh, dh.sum(0)
    for P, G in ((W1, dW1), (b1, db1), (W2, dW2), (b2, db2)):
        P -= 0.5 * G
    if epoca % 1000 == 0:
        print(f"época {epoca:4}  acerto {np.mean((p > 0.5) == y):.0%}")

try:
    import matplotlib.pyplot as plt
    gx, gy = np.meshgrid(np.linspace(-1.5, 2.5, 200), np.linspace(-1, 1.5, 150))
    G = sig(np.tanh(np.c_[gx.ravel(), gy.ravel()] @ W1 + b1) @ W2 + b2).reshape(gx.shape)
    plt.contourf(gx, gy, G, levels=[0, 0.5, 1], alpha=0.3)
    plt.scatter(*X.T, c=y.ravel(), s=8, cmap="coolwarm")
    plt.title("Fronteira aprendida"); plt.savefig("duas_luas.png", dpi=120)
    print("figura salva em duas_luas.png")
except ImportError:
    pass

# Experimente: ESCONDIDOS = 2. A rede ainda consegue? E com 1?
