"""Regressão linear treinada com descida do gradiente, sem bibliotecas de IA.

Gera pontos em torno da reta y = 2x + 1 e tenta descobrir os dois números de volta.
Rode: python 01_regressao_linear.py
"""
import numpy as np

rng = np.random.default_rng(42)
x = rng.uniform(0, 10, 50)
y = 2 * x + 1 + rng.normal(0, 1, 50)        # a "verdade" com um pouco de ruído

a, b = 0.0, 0.0
taxa = 0.01
for passo in range(2001):
    previsto = a * x + b
    erro = previsto - y
    a -= taxa * np.mean(2 * erro * x)
    b -= taxa * np.mean(2 * erro)
    if passo % 500 == 0:
        print(f"passo {passo:4}  erro médio² {np.mean(erro ** 2):7.3f}  a={a:.3f}  b={b:.3f}")

print(f"\naprendido: y ≈ {a:.2f}x + {b:.2f}   (verdade: y = 2x + 1)")

# O b aprendido não sai exatamente 1 porque só temos 50 pontos com ruído.
# Experimente: mude a taxa para 0.05 e veja o treino explodir;
# aumente o ruído de 1 para 5 e veja a reta ficar menos precisa.
