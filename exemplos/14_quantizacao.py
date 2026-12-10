"""Quantização: guardar os pesos de uma rede em 8 bits e medir o que se perde.

Rode: python 14_quantizacao.py
"""
import numpy as np

rng = np.random.default_rng(14)
X = np.concatenate([rng.normal(c, 0.8, (150, 4)) for c in ([0, 0, 0, 0], [2, 2, 0, 0], [0, 2, 2, 2])])
y = np.repeat([0, 1, 2], 150); Y = np.eye(3)[y]

W1, b1 = rng.normal(0, 0.5, (4, 32)), np.zeros(32)
W2, b2 = rng.normal(0, 0.5, (32, 3)), np.zeros(3)


def rodar(W1, b1, W2, b2):
    h = np.maximum(0, X @ W1 + b1)
    Z = h @ W2 + b2
    return h, np.exp(Z - Z.max(1, keepdims=True)) / np.exp(Z - Z.max(1, keepdims=True)).sum(1, keepdims=True)


for _ in range(500):
    h, P = rodar(W1, b1, W2, b2)
    d = (P - Y) / len(Y); dh = d @ W2.T * (h > 0)
    W2 -= 0.2 * h.T @ d; b2 -= 0.2 * d.sum(0); W1 -= 0.2 * X.T @ dh; b1 -= 0.2 * dh.sum(0)


def quantizar(W, bits):
    maximo = 2 ** (bits - 1) - 1                 # 127 para 8 bits
    escala = np.abs(W).max() / maximo
    q = np.round(W / escala).astype(np.int32)    # é isso que ficaria guardado
    return q * escala                            # e isso é o que a conta usa


acerto = lambda P: np.mean(P.argmax(1) == y)
print(f"float32: {acerto(rodar(W1, b1, W2, b2)[1]):.1%}   memória {(W1.size + W2.size) * 4} bytes")
for bits in (8, 4, 2):
    P = rodar(quantizar(W1, bits), b1, quantizar(W2, bits), b2)[1]
    print(f"{bits} bits:  {acerto(P):.1%}   memória {(W1.size + W2.size) * bits // 8} bytes")

# Com 8 bits quase nada muda. Com 2 bits, cada peso só pode ser -1, 0 ou +1 vezes a escala.
