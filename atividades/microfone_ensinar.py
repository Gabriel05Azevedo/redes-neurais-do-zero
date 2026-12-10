"""Aula 12: ensine o computador a reconhecer dois sons seus (por exemplo, "sim" e "não", ou palma e estalo).

Rode:  python microfone_ensinar.py
Grava 1 segundo de cada exemplo, resume em 16 faixas de frequência e compara
cada som novo com a média de cada classe (o centroide mais próximo).
Nada é salvo em disco.
"""
import numpy as np
import sounddevice as sd

TAXA, FAIXAS = 16000, 16


def gravar(segundos=1.0):
    som = sd.rec(int(TAXA * segundos), samplerate=TAXA, channels=1)
    sd.wait()
    return som[:, 0]


def vetor(som):
    # janelas de 512 amostras; a média das faixas descreve o "timbre" do som
    janelas = [som[i:i + 512] for i in range(0, len(som) - 512, 256)]
    espectros = [np.abs(np.fft.rfft(j * np.hanning(512)))[1:] for j in janelas]
    media = np.mean(espectros, axis=0)
    v = np.log1p(np.array([p.mean() for p in np.array_split(media, FAIXAS)]))
    return (v - v.mean()) / (v.std() + 1e-6)


def coletar(nome, n=5):
    vetores = []
    for i in range(n):
        input(f"[{nome}] exemplo {i + 1}/{n}: aperte Enter e faça o som...")
        vetores.append(vetor(gravar()))
    return np.mean(vetores, axis=0)


if __name__ == "__main__":
    a = input("Nome do primeiro som: ") or "A"
    b = input("Nome do segundo som: ") or "B"
    ca, cb = coletar(a), coletar(b)
    print("\nPronto. Agora teste (Ctrl+C sai).")
    try:
        while True:
            input("Enter e faça um dos sons...")
            v = vetor(gravar())
            da, db = np.linalg.norm(v - ca), np.linalg.norm(v - cb)
            certeza = abs(da - db) / (da + db)
            print(f"→ {a if da < db else b}  (distâncias {da:.1f} e {db:.1f}; certeza {certeza:.0%})")
    except KeyboardInterrupt:
        print("\nfim")
