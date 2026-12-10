"""Sobreajuste na prática: polinômios de grau crescente, erro no treino e em dados novos.

Rode: python 07_sobreajuste.py
"""
import numpy as np

rng = np.random.default_rng(7)
f = lambda x: np.sin(2 * np.pi * x)
x_treino = np.sort(rng.uniform(0, 1, 15)); y_treino = f(x_treino) + rng.normal(0, 0.2, 15)
x_novo = np.sort(rng.uniform(0, 1, 200)); y_novo = f(x_novo) + rng.normal(0, 0.2, 200)

print("grau  erro treino  erro dados novos")
for grau in range(0, 13):
    c = np.polyfit(x_treino, y_treino, grau)
    et = np.mean((np.polyval(c, x_treino) - y_treino) ** 2)
    en = np.mean((np.polyval(c, x_novo) - y_novo) ** 2)
    marca = "  ← sobreajuste" if en > 3 * et and grau > 5 else ""
    print(f"{grau:4}  {et:11.4f}  {en:16.4f}{marca}")

# O erro no treino só cai. O erro em dados novos cai e depois sobe.
# Experimente: use 100 pontos de treino em vez de 15. O sobreajuste diminui?
