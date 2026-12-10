"""Aula 12: ensine a sua câmera a separar duas coisas (por exemplo, mão aberta e mão fechada).

Rode:  python camera_ensinar.py
Teclas: a guarda um exemplo da classe A, b da classe B, t treina, q sai.
Junte uns 20 exemplos de cada, mudando um pouco a posição. A rede é uma regressão
logística (um neurônio) sobre a imagem reduzida a 32 x 24 pixels em tons de cinza.
Nada é gravado nem enviado: os exemplos ficam só na memória.
"""
import cv2
import numpy as np

LARG, ALT = 32, 24


def vetor(quadro):
    cinza = cv2.cvtColor(quadro, cv2.COLOR_BGR2GRAY)
    pequeno = cv2.resize(cinza, (LARG, ALT), interpolation=cv2.INTER_AREA)
    v = pequeno.astype(np.float32).ravel() / 255
    return (v - v.mean()) / (v.std() + 1e-6)   # tira o efeito da luz do ambiente


def treinar(X, y, passos=500, taxa=0.1):
    w, b = np.zeros(X.shape[1]), 0.0
    for _ in range(passos):
        p = 1 / (1 + np.exp(-(X @ w + b)))
        w -= taxa * (X.T @ (p - y) / len(y) + 0.01 * w)
        b -= taxa * (p - y).mean()
    return w, b


def main():
    cam = cv2.VideoCapture(0)
    if not cam.isOpened():
        print("Não achei a câmera.")
        return
    exemplos, rotulos, modelo = [], [], None
    while True:
        ok, quadro = cam.read()
        if not ok:
            break
        quadro = cv2.flip(quadro, 1)
        v = vetor(quadro)
        nA, nB = rotulos.count(0), rotulos.count(1)
        texto = f"A: {nA}  B: {nB}   (a, b guardam; t treina)"
        if modelo is not None:
            p = 1 / (1 + np.exp(-(v @ modelo[0] + modelo[1])))
            texto = f"B {p:.0%}" if p >= 0.5 else f"A {1 - p:.0%}"
        cv2.putText(quadro, texto, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 200, 255), 2)
        cv2.imshow("Ensinar a camera (q sai)", quadro)
        tecla = cv2.waitKey(1) & 0xFF
        if tecla == ord("q"):
            break
        if tecla in (ord("a"), ord("b")):
            exemplos.append(v)
            rotulos.append(0 if tecla == ord("a") else 1)
        if tecla == ord("t"):
            if min(nA, nB) < 5:
                print("Guarde pelo menos 5 exemplos de cada classe.")
            else:
                modelo = treinar(np.array(exemplos), np.array(rotulos, float))
                print(f"treinado com {len(rotulos)} exemplos")
    cam.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
