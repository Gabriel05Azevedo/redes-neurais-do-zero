"""Derivadas automáticas em 40 linhas: o que PyTorch e TensorFlow fazem por baixo.

Cada número guarda de onde veio. Depois, .voltar() aplica a regra da cadeia de trás para a frente.
Rode: python 12_autograd_minimo.py
"""
import math


class Valor:
    def __init__(self, dado, filhos=(), operacao=""):
        self.dado, self.grad = dado, 0.0
        self._filhos, self._op, self._voltar = filhos, operacao, lambda: None

    def __add__(self, outro):
        outro = outro if isinstance(outro, Valor) else Valor(outro)
        r = Valor(self.dado + outro.dado, (self, outro), "+")
        def voltar():
            self.grad += r.grad; outro.grad += r.grad
        r._voltar = voltar
        return r

    def __mul__(self, outro):
        outro = outro if isinstance(outro, Valor) else Valor(outro)
        r = Valor(self.dado * outro.dado, (self, outro), "*")
        def voltar():
            self.grad += outro.dado * r.grad; outro.grad += self.dado * r.grad
        r._voltar = voltar
        return r

    def tanh(self):
        t = math.tanh(self.dado)
        r = Valor(t, (self,), "tanh")
        def voltar():
            self.grad += (1 - t ** 2) * r.grad
        r._voltar = voltar
        return r

    def voltar(self):
        ordem, visto = [], set()
        def visitar(v):
            if v not in visto:
                visto.add(v)
                for f in v._filhos:
                    visitar(f)
                ordem.append(v)
        visitar(self)
        self.grad = 1.0
        for v in reversed(ordem):
            v._voltar()


# um neurônio: saída = tanh(w1*x1 + w2*x2 + b)
x1, x2 = Valor(2.0), Valor(-1.0)
w1, w2, b = Valor(0.5), Valor(-1.5), Valor(0.3)
saida = (w1 * x1 + w2 * x2 + b).tanh()
saida.voltar()
print(f"saída = {saida.dado:.4f}")
print(f"d saída / d w1 = {w1.grad:.4f}   d saída / d w2 = {w2.grad:.4f}   d saída / d b = {b.grad:.4f}")

# confere com a derivada numérica: empurra w1 um pouquinho e vê quanto a saída muda
h = 1e-6
num = (math.tanh((0.5 + h) * 2 - 1.5 * -1 + 0.3) - math.tanh(0.5 * 2 - 1.5 * -1 + 0.3)) / h
print(f"conferência numérica d saída / d w1 ≈ {num:.4f}")
