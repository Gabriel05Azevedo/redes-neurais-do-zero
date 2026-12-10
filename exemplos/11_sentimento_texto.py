"""Classifica frases curtas como positivas ou negativas com saco de palavras e um neurônio.

As frases de treino são poucas e inventadas: o objetivo é ver o método, não ter um bom modelo.
Rode: python 11_sentimento_texto.py
"""
import numpy as np

TREINO = [
    ("adorei o filme muito bom", 1), ("ótimo atendimento recomendo", 1), ("gostei bastante do livro", 1),
    ("produto excelente chegou rápido", 1), ("muito legal e divertido", 1), ("bom preço e boa qualidade", 1),
    ("odiei o filme muito chato", 0), ("péssimo atendimento não recomendo", 0), ("não gostei do livro", 0),
    ("produto ruim chegou quebrado", 0), ("muito chato e demorado", 0), ("caro e de má qualidade", 0),
]
vocab = sorted({p for frase, _ in TREINO for p in frase.split()})
indice = {p: i for i, p in enumerate(vocab)}


def vetor(frase):
    v = np.zeros(len(vocab))
    for p in frase.lower().split():
        if p in indice:
            v[indice[p]] += 1
    return v


X = np.array([vetor(f) for f, _ in TREINO]); y = np.array([r for _, r in TREINO], float)
w, b = np.zeros(len(vocab)), 0.0
for _ in range(500):
    p = 1 / (1 + np.exp(-(X @ w + b)))
    w -= 0.5 * X.T @ (p - y) / len(y); b -= 0.5 * np.mean(p - y)

ordem = np.argsort(w)
print("palavras mais negativas:", [vocab[i] for i in ordem[:4]])
print("palavras mais positivas:", [vocab[i] for i in ordem[-4:]])
for frase in ["o livro é muito bom", "atendimento ruim e chato", "não é ruim", "filme"]:
    p = 1 / (1 + np.exp(-(vetor(frase) @ w + b)))
    print(f"{frase!r:28} → positiva com chance {p:.0%}")

# "não é ruim" é positiva, mas o modelo não entende a negação: ele só soma palavras.
