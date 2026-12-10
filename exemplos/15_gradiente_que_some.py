"""Por que redes fundas com sigmoide treinam mal: o gradiente encolhe a cada camada.

Mede o tamanho do gradiente em cada uma de 10 camadas, com sigmoide e com ReLU.
Rode: python 15_gradiente_que_some.py
"""
import numpy as np

rng = np.random.default_rng(15)
CAMADAS, LARGURA = 10, 64
x = rng.normal(size=(32, LARGURA))

ativacoes = {
    "sigmoide": (lambda z: 1 / (1 + np.exp(-z)), lambda a: a * (1 - a)),
    "relu": (lambda z: np.maximum(0, z), lambda a: (a > 0).astype(float)),
}
for nome, (f, df) in ativacoes.items():
    escala = np.sqrt(2 / LARGURA) if nome == "relu" else np.sqrt(1 / LARGURA)
    Ws = [rng.normal(0, escala, (LARGURA, LARGURA)) for _ in range(CAMADAS)]
    saidas = [x]
    for W in Ws:                                  # ida
        saidas.append(f(saidas[-1] @ W))
    g = np.ones_like(saidas[-1])                  # finge que a perda empurra tudo igual
    tamanhos = []
    for W, a in zip(reversed(Ws), reversed(saidas[1:])):   # volta
        g = g * df(a)
        tamanhos.append(np.abs(g).mean())
        g = g @ W.T
    print(f"{nome:9}", " ".join(f"{v:.0e}" for v in reversed(tamanhos)), " (camada 1 → 10)")

# Com sigmoide, a derivada é no máximo 0,25: multiplicada 10 vezes, quase nada chega à camada 1.
