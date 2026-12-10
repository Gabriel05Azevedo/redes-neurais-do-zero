"""K vizinhos mais próximos: classifica olhando os exemplos mais parecidos.

Não há treino: o "modelo" são os próprios exemplos. Rode: python 10_knn.py
"""
import numpy as np

rng = np.random.default_rng(10)
# frutas inventadas: [peso em g, tom de cor de 0 (verde) a 1 (vermelho)]
macas = np.c_[rng.normal(150, 20, 30), rng.normal(0.8, 0.1, 30)]
limoes = np.c_[rng.normal(90, 15, 30), rng.normal(0.2, 0.1, 30)]
X = np.r_[macas, limoes]; y = np.array(["maçã"] * 30 + ["limão"] * 30)

# as medidas têm escalas muito diferentes (gramas x 0..1): padroniza antes
media, desvio = X.mean(0), X.std(0)
Xn = (X - media) / desvio


def classificar(fruta, k=5):
    d = np.linalg.norm(Xn - (fruta - media) / desvio, axis=1)
    vizinhos = y[np.argsort(d)[:k]]
    nomes, votos = np.unique(vizinhos, return_counts=True)
    return nomes[votos.argmax()], dict(zip(nomes, votos))


for fruta in [[140, 0.7], [100, 0.3], [120, 0.5]]:
    print(fruta, "→", *classificar(np.array(fruta)))

# Experimente: tire a padronização (use X no lugar de Xn). Agora só o peso importa. Por quê?
