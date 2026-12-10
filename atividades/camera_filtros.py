"""Aula 6 e 12: filtros de convolução aplicados ao vivo na sua câmera.

Rode:  python camera_filtros.py
Teclas: 1 original, 2 bordas verticais, 3 bordas horizontais, 4 desfoque, 5 contorno, q sai.
Nada é gravado nem enviado: a imagem fica só na memória do seu computador.
"""
import cv2
import numpy as np

FILTROS = {
    ord("1"): ("original", None),
    ord("2"): ("bordas verticais", np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]], np.float32)),
    ord("3"): ("bordas horizontais", np.array([[-1, -2, -1], [0, 0, 0], [1, 2, 1]], np.float32)),
    ord("4"): ("desfoque", np.ones((5, 5), np.float32) / 25),
    ord("5"): ("contorno", np.array([[-1, -1, -1], [-1, 8, -1], [-1, -1, -1]], np.float32)),
}


def aplicar(quadro, filtro):
    cinza = cv2.cvtColor(quadro, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
    if filtro is None:
        return quadro
    saida = cv2.filter2D(cinza, -1, filtro)
    # bordas têm valores negativos; o módulo deixa tudo visível
    return np.clip(np.abs(saida) * (1 if filtro.sum() else 3), 0, 1)


def main():
    cam = cv2.VideoCapture(0)
    if not cam.isOpened():
        print("Não achei a câmera. Feche outros programas que usam a câmera e tente de novo.")
        return
    nome, filtro = FILTROS[ord("2")]
    while True:
        ok, quadro = cam.read()
        if not ok:
            break
        quadro = cv2.flip(quadro, 1)
        cv2.imshow("Filtros (1-5 troca, q sai)", aplicar(quadro, filtro))
        tecla = cv2.waitKey(1) & 0xFF
        if tecla == ord("q"):
            break
        if tecla in FILTROS:
            nome, filtro = FILTROS[tecla]
            print("filtro:", nome)
    cam.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
