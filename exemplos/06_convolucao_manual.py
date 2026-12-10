"""Convolução 2D escrita à mão, aplicada a uma imagem gerada no código.

Rode: python 06_convolucao_manual.py      (salva convolucao.png se tiver matplotlib)
"""
import numpy as np


def convolucao(img, filtro):
    k = filtro.shape[0]
    alt, larg = img.shape[0] - k + 1, img.shape[1] - k + 1
    saida = np.zeros((alt, larg))
    for i in range(alt):
        for j in range(larg):
            saida[i, j] = np.sum(img[i:i + k, j:j + k] * filtro)
    return saida


def max_pooling(img, t=2):
    a, b = img.shape[0] // t, img.shape[1] // t
    return img[:a * t, :b * t].reshape(a, t, b, t).max(axis=(1, 3))


# imagem 40x40: um quadrado e uma diagonal
img = np.zeros((40, 40))
img[8:22, 8:22] = 1
for i in range(40):
    img[i, max(0, min(39, 39 - i))] = 1

FILTROS = {
    "vertical": np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]]),
    "horizontal": np.array([[-1, -2, -1], [0, 0, 0], [1, 2, 1]]),
    "desfoque": np.ones((3, 3)) / 9,
}
saidas = {n: convolucao(img, f) for n, f in FILTROS.items()}
for n, s in saidas.items():
    print(f"{n:10} saída {s.shape}, valores de {s.min():.2f} a {s.max():.2f}")
print("max pooling 2x2 da borda vertical:", max_pooling(np.abs(saidas["vertical"])).shape)

try:
    import matplotlib.pyplot as plt
    fig, axs = plt.subplots(1, 4, figsize=(10, 3))
    axs[0].imshow(img, cmap="gray"); axs[0].set_title("imagem")
    for ax, (n, s) in zip(axs[1:], saidas.items()):
        ax.imshow(np.abs(s), cmap="magma"); ax.set_title(n)
    for ax in axs: ax.axis("off")
    plt.savefig("convolucao.png", dpi=120); print("figura salva em convolucao.png")
except ImportError:
    pass

# Experimente: crie um filtro que realce só a diagonal, como [[2,-1,-1],[-1,2,-1],[-1,-1,2]].
