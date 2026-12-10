"""Aula 11: um neurônio aprende as portas E, OU e NÃO-E, mas não o XOU.

Rode:  python portas_logicas.py
"""
import numpy as np

X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
PORTAS = {
    "E (AND)":      [0, 0, 0, 1],
    "OU (OR)":      [0, 1, 1, 1],
    "NÃO-E (NAND)": [1, 1, 1, 0],
    "XOU (XOR)":    [0, 1, 1, 0],
}


def treinar_perceptron(y, epocas=20, taxa=0.1):
    w, b = np.zeros(2), 0.0
    for epoca in range(epocas):
        erros = 0
        for xi, alvo in zip(X, y):
            saida = int(w @ xi + b > 0)
            erro = alvo - saida
            # regra do perceptron: só mexe quando erra
            w += taxa * erro * xi
            b += taxa * erro
            erros += abs(erro)
        if erros == 0:
            return w, b, epoca + 1
    return w, b, None


for nome, y in PORTAS.items():
    w, b, epocas = treinar_perceptron(np.array(y))
    saidas = [int(w @ xi + b > 0) for xi in X]
    if epocas:
        print(f"{nome:14} aprendeu em {epocas} épocas  w={w.round(2)} b={b:.2f}  saídas={saidas}")
    else:
        print(f"{nome:14} NÃO aprendeu em 20 épocas       saídas={saidas} (esperado {y})")

print("\nO XOU não é separável por uma reta: precisa de uma camada escondida (xor_duas_camadas.py).")
