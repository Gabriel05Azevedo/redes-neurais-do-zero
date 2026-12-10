"""Prever o próximo valor de uma série: janelas deslizantes e uma rede pequena.

A série é inventada: uma onda com ruído, como uma temperatura que sobe e desce ao longo do dia.
Rode: python 13_serie_temporal.py
"""
import numpy as np

rng = np.random.default_rng(13)
t = np.arange(600)
serie = np.sin(2 * np.pi * t / 50) + 0.1 * rng.normal(size=600)

JANELA = 10   # usa os 10 últimos valores para prever o próximo
X = np.array([serie[i:i + JANELA] for i in range(len(serie) - JANELA)])
y = serie[JANELA:].reshape(-1, 1)
corte = 450                                  # treina no começo, testa no fim (nunca embaralhe séries!)
Xtr, ytr, Xte, yte = X[:corte], y[:corte], X[corte:], y[corte:]

W1, b1 = rng.normal(0, 0.3, (JANELA, 16)), np.zeros(16)
W2, b2 = rng.normal(0, 0.3, (16, 1)), np.zeros(1)
for epoca in range(2001):
    h = np.tanh(Xtr @ W1 + b1); p = h @ W2 + b2
    d = 2 * (p - ytr) / len(ytr)
    dh = d @ W2.T * (1 - h ** 2)
    W2 -= 0.1 * h.T @ d; b2 -= 0.1 * d.sum(0); W1 -= 0.1 * Xtr.T @ dh; b1 -= 0.1 * dh.sum(0)

prev = np.tanh(Xte @ W1 + b1) @ W2 + b2
erro_rede = np.mean((prev - yte) ** 2)
erro_ingenuo = np.mean((Xte[:, -1:] - yte) ** 2)       # "amanhã é igual a hoje"
print(f"erro da rede:              {erro_rede:.4f}")
print(f"erro de repetir o último:  {erro_ingenuo:.4f}")
print("a rede é melhor que o palpite ingênuo" if erro_rede < erro_ingenuo else "a rede não superou o palpite ingênuo")

# Sempre compare com um palpite simples. Experimente JANELA = 2: a rede ainda ganha?
