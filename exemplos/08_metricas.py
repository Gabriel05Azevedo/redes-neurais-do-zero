"""Matriz de confusão, precisão, cobertura, F1 e área sob a curva ROC, calculadas à mão.

Rode: python 08_metricas.py
"""
import numpy as np

rng = np.random.default_rng(8)
real = (rng.random(200) < 0.2).astype(int)           # 20% de positivos
# um modelo imperfeito: dá notas maiores para os positivos, mas com sobreposição
nota = np.clip(rng.normal(0.35 + 0.3 * real, 0.15), 0, 1)


def metricas(limiar):
    prev = (nota >= limiar).astype(int)
    vp = np.sum((prev == 1) & (real == 1)); fp = np.sum((prev == 1) & (real == 0))
    fn = np.sum((prev == 0) & (real == 1)); vn = np.sum((prev == 0) & (real == 0))
    prec = vp / (vp + fp) if vp + fp else 0.0
    cob = vp / (vp + fn)
    f1 = 2 * prec * cob / (prec + cob) if prec + cob else 0.0
    return vp, fp, fn, vn, prec, cob, f1, fp / (fp + vn)


print("limiar  VP  FP  FN   VN  precisão cobertura   F1")
for lim in [0.3, 0.4, 0.5, 0.6, 0.7]:
    vp, fp, fn, vn, p, c, f1, _ = metricas(lim)
    print(f"{lim:6.1f} {vp:3} {fp:3} {fn:3} {vn:4}   {p:6.0%}   {c:6.0%}  {f1:4.2f}")

# curva ROC: taxa de verdadeiros positivos x taxa de falsos positivos, para todos os limiares
pontos = sorted((metricas(l)[7], metricas(l)[5]) for l in np.linspace(1, 0, 101))
xs, ys = zip(*pontos)
xs, ys = np.array(xs), np.array(ys)
auc = np.sum(np.diff(xs) * (ys[1:] + ys[:-1]) / 2)     # regra do trapézio
print(f"\nárea sob a curva ROC: {auc:.2f}  (0,5 = chute, 1,0 = perfeito)")
