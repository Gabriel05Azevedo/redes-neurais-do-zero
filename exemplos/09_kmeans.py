"""K-médias: agrupa pontos sem saber a resposta (aprendizado não supervisionado).

Rode: python 09_kmeans.py
"""
import numpy as np

rng = np.random.default_rng(9)
X = np.concatenate([rng.normal(c, 0.6, (60, 2)) for c in [(0, 0), (4, 1), (2, 4)]])

K = 3
centros = X[rng.choice(len(X), K, replace=False)]       # começa em pontos sorteados
for rodada in range(20):
    dist = np.linalg.norm(X[:, None] - centros[None], axis=2)   # distância de cada ponto a cada centro
    grupo = dist.argmin(axis=1)
    novos = np.array([X[grupo == k].mean(axis=0) for k in range(K)])
    print(f"rodada {rodada}: centros {novos.round(2).tolist()}")
    if np.allclose(novos, centros):
        print("parou: os centros não mudam mais")
        break
    centros = novos

print("pontos por grupo:", np.bincount(grupo))
# Experimente: K = 2 ou K = 5. O algoritmo sempre acha K grupos, existam eles ou não.
