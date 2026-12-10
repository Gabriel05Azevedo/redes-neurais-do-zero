"""Um neurônio com sigmoide separa duas classes de pontos (regressão logística).

Rode: python 02_regressao_logistica.py
"""
import numpy as np

rng = np.random.default_rng(0)
# duas nuvens de pontos: classe 0 em torno de (-1, -1) e classe 1 em torno de (1, 1)
X = np.r_[rng.normal(-1, 0.8, (100, 2)), rng.normal(1, 0.8, (100, 2))]
y = np.r_[np.zeros(100), np.ones(100)]

sig = lambda z: 1 / (1 + np.exp(-z))
w, b = np.zeros(2), 0.0

for epoca in range(300):
    p = sig(X @ w + b)
    # gradiente da entropia cruzada
    w -= 0.1 * X.T @ (p - y) / len(y)
    b -= 0.1 * np.mean(p - y)

p = sig(X @ w + b)
print("pesos:", w.round(2), "viés:", round(b, 2))
print("acerto:", f"{np.mean((p > 0.5) == y):.0%}")
print("ponto (0.5, 0.3) é da classe 1 com chance", f"{sig(np.array([0.5, 0.3]) @ w + b):.0%}")

# A fronteira é a reta onde w·x + b = 0. Aproxime as nuvens (troque -1 e 1 por -0.3 e 0.3)
# e veja o acerto cair: nenhuma reta separa bem dados muito misturados.
