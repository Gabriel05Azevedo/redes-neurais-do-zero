"""Aula 8 e 12: o som vira números. Mostra o volume e as faixas de frequência do microfone.

Rode:  python microfone_volume.py   (Ctrl+C sai)
Bata palmas, assobie, fale: veja como cada som muda os números.
Nada é gravado: cada pedaço de som é analisado e descartado.
"""
import numpy as np
import sounddevice as sd

TAXA, BLOCO, FAIXAS = 16000, 1024, 16


def faixas(bloco):
    espectro = np.abs(np.fft.rfft(bloco * np.hanning(len(bloco))))
    partes = np.array_split(espectro[1:], FAIXAS)
    return np.log1p(np.array([p.mean() for p in partes]))


def mostrar(dados, frames, tempo, status):
    bloco = dados[:, 0]
    volume = np.sqrt(np.mean(bloco ** 2))
    f = faixas(bloco)
    barras = "".join(" ▁▂▃▄▅▆▇█"[min(8, int(v * 2))] for v in f)
    palma = "  PALMA!" if volume > 0.2 else ""
    print(f"\rvolume {'#' * int(volume * 200):<40} graves→agudos {barras}{palma}   ", end="", flush=True)


if __name__ == "__main__":
    print("Ouvindo... (Ctrl+C para sair)")
    try:
        with sd.InputStream(channels=1, samplerate=TAXA, blocksize=BLOCO, callback=mostrar):
            while True:
                sd.sleep(1000)
    except KeyboardInterrupt:
        print("\nfim")
