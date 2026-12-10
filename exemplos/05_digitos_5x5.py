"""Uma rede pequena reconhece dígitos desenhados numa grade 5 x 5, com ruído.

Os dígitos são desenhados à mão no próprio código. Mude um desenho e treine de novo.
Rode: python 05_digitos_5x5.py
"""
import numpy as np

DESENHOS = {
    0: ".###. #...# #...# #...# .###.", 1: "..#.. .##.. ..#.. ..#.. .###.",
    2: ".###. ....# .###. #.... #####", 3: "####. ....# .###. ....# ####.",
    4: "#..#. #..#. ##### ...#. ...#.", 5: "##### #.... ####. ....# ####.",
    6: ".###. #.... ####. #...# .###.", 7: "##### ....# ...#. ..#.. ..#..",
    8: ".###. #...# .###. #...# .###.", 9: ".###. #...# .#### ....# .###.",
}
BASE = {d: np.array([c == "#" for c in s.replace(" ", "")], float) for d, s in DESENHOS.items()}

rng = np.random.default_rng(5)


def exemplos(n_por_digito, ruido=0.1):
    X, y = [], []
    for d, img in BASE.items():
        for _ in range(n_por_digito):
            troca = rng.random(25) < ruido          # inverte alguns pixels
            X.append(np.where(troca, 1 - img, img)); y.append(d)
    return np.array(X), np.array(y)


Xtr, ytr = exemplos(60)
Xte, yte = exemplos(20)
Y = np.eye(10)[ytr]
W1, b1 = rng.normal(0, 0.3, (25, 32)), np.zeros(32)
W2, b2 = rng.normal(0, 0.3, (32, 10)), np.zeros(10)


def prever(X):
    h = np.maximum(0, X @ W1 + b1)
    Z = h @ W2 + b2
    E = np.exp(Z - Z.max(1, keepdims=True))
    return h, E / E.sum(1, keepdims=True)


for epoca in range(301):
    h, P = prever(Xtr)
    d2 = (P - Y) / len(Y)
    dh = d2 @ W2.T * (h > 0)
    W2 -= 0.5 * h.T @ d2; b2 -= 0.5 * d2.sum(0)
    W1 -= 0.5 * Xtr.T @ dh; b1 -= 0.5 * dh.sum(0)
    if epoca % 100 == 0:
        print(f"época {epoca:3}  acerto no teste {np.mean(prever(Xte)[1].argmax(1) == yte):.0%}")

img = BASE[3].copy(); img[[0, 7, 12]] = 1 - img[[0, 7, 12]]
print("\num 3 com 3 pixels trocados:")
print("\n".join("".join("#" if v else "." for v in img[i * 5:i * 5 + 5]) for i in range(5)))
print("a rede diz:", prever(img[None])[1].argmax())

# Experimente: aumente o ruído para 0.25. Quais dígitos a rede passa a confundir?
