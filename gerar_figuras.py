"""Gera as figuras das aulas em img/. Rode: python gerar_figuras.py"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Rectangle

PET, AGUA, AMB, TINTA, SUAVE, PAINEL = "#0f4c5c", "#7cc6b8", "#f2a541", "#0f2e35", "#4b6a6f", "#eef6f4"
plt.rcParams.update({"font.size": 11, "axes.edgecolor": SUAVE, "axes.labelcolor": TINTA,
                     "xtick.color": SUAVE, "ytick.color": SUAVE, "text.color": TINTA,
                     "axes.spines.top": False, "axes.spines.right": False, "figure.dpi": 150})
rng = np.random.default_rng(7)


def salvar(fig, nome):
    fig.savefig(f"img/{nome}.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("img/" + nome + ".png")


def caixa(ax, x, y, w, h, texto, cor=PAINEL, borda=PET, fs=11):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08", fc=cor, ec=borda, lw=1.5))
    ax.text(x + w / 2, y + h / 2, texto, ha="center", va="center", fontsize=fs)


def seta(ax, x1, y1, x2, y2):
    ax.annotate("", (x2, y2), (x1, y1), arrowprops=dict(arrowstyle="-|>", color=TINTA, lw=1.5))


# aula 1: linha do tempo
fig, ax = plt.subplots(figsize=(9, 2.8))
eventos = [(1943, "McCulloch e Pitts:\nneurônio lógico"), (1958, "Rosenblatt:\nperceptron"),
           (1969, "Minsky e Papert:\nlimites (XOU)"), (1986, "Retropropagação\npopularizada"),
           (1998, "LeNet lê\ndígitos"), (2012, "AlexNet:\nGPU + ImageNet"), (2017, "Transformer:\natenção"),
           (2019, "Redes em\nmicrocontroladores")]
ax.axhline(0, color=SUAVE, lw=2)
# posições igualmente espaçadas (a escala do tempo não é proporcional)
for i, (ano, txt) in enumerate(eventos):
    y = 1 if i % 2 == 0 else -1
    ax.plot([i, i], [0, y * 0.55], color=SUAVE, lw=1)
    ax.scatter([i], [0], s=70, color=AMB if ano >= 2012 else AGUA, edgecolor=TINTA, zorder=3)
    ax.text(i, y * 0.62, f"{ano}\n{txt}", ha="center", va="bottom" if y > 0 else "top", fontsize=9)
ax.set_ylim(-1.9, 1.9); ax.set_xlim(-0.7, len(eventos) - 0.3); ax.axis("off")
salvar(fig, "a01_historia")

# aula 1: regras x dados
fig, ax = plt.subplots(figsize=(8, 3)); ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 4)
ax.text(0, 3.6, "Programação tradicional", fontsize=12, weight="bold")
caixa(ax, 0, 2.2, 1.8, 0.9, "regras"); caixa(ax, 2.1, 2.2, 1.8, 0.9, "dados")
caixa(ax, 4.8, 2.2, 2, 0.9, "programa", cor="white"); caixa(ax, 7.7, 2.2, 2, 0.9, "respostas", cor=AMB, borda=AMB)
seta(ax, 3.95, 2.65, 4.75, 2.65); seta(ax, 6.85, 2.65, 7.65, 2.65)
ax.text(0, 1.5, "Aprendizado de máquina", fontsize=12, weight="bold")
caixa(ax, 0, 0.1, 1.8, 0.9, "dados"); caixa(ax, 2.1, 0.1, 1.8, 0.9, "respostas")
caixa(ax, 4.8, 0.1, 2, 0.9, "treino", cor="white"); caixa(ax, 7.7, 0.1, 2, 0.9, "regra\n(modelo)", cor=AMB, borda=AMB)
seta(ax, 3.95, 0.55, 4.75, 0.55); seta(ax, 6.85, 0.55, 7.65, 0.55)
salvar(fig, "a01_regra_vs_dados")

# aula 2: ativações
z = np.linspace(-5, 5, 400)
fig, axs = plt.subplots(1, 3, figsize=(9, 2.6), sharey=False)
for ax, (nome, f) in zip(axs, [("sigmoide", 1 / (1 + np.exp(-z))), ("tanh", np.tanh(z)), ("ReLU", np.maximum(0, z))]):
    ax.axhline(0, color="#cfe3df", lw=1); ax.axvline(0, color="#cfe3df", lw=1)
    ax.plot(z, f, color=PET, lw=2.5); ax.set_title(nome); ax.set_xlabel("z")
salvar(fig, "a02_ativacoes")

# aula 3: diagrama de rede
fig, ax = plt.subplots(figsize=(7, 3.6)); ax.axis("off"); ax.set_aspect("equal")
camadas = [2, 4, 3]; xs = [0, 3, 6]; nomes = ["entrada", "camada escondida", "saída (softmax)"]
pos = [[(x, (n - 1) / 2 - j) for j in range(n)] for x, n in zip(xs, camadas)]
for a, b in zip(pos[:-1], pos[1:]):
    for p in a:
        for q in b:
            ax.plot([p[0], q[0]], [p[1], q[1]], color=SUAVE, lw=0.8, alpha=0.6)
for k, (camada, nome) in enumerate(zip(pos, nomes)):
    for p in camada:
        ax.add_patch(Circle(p, 0.33, fc=AMB if k == 2 else AGUA, ec=TINTA, lw=1.5, zorder=3))
    ax.text(xs[k], 2.35, nome, ha="center", fontsize=10)
for p, t in zip(pos[2], ["gato", "cachorro", "pássaro"]):
    ax.text(p[0] + 0.5, p[1], t, va="center", fontsize=10)
ax.text(1.5, -2.3, "W₁: 2×4 + 4 vieses", ha="center", fontsize=9, color=SUAVE)
ax.text(4.5, -2.3, "W₂: 4×3 + 3 vieses", ha="center", fontsize=9, color=SUAVE)
ax.set_xlim(-0.8, 7.6); ax.set_ylim(-2.6, 2.7)
salvar(fig, "a03_rede")

# aula 3: fronteira de uma rede pequena treinada em NumPy (duas luas)
n = 200
t = rng.uniform(0, np.pi, n)
X = np.r_[np.c_[np.cos(t), np.sin(t)], np.c_[1 - np.cos(t), 0.5 - np.sin(t)]] + rng.normal(0, 0.12, (2 * n, 2))
y = np.r_[np.zeros(n), np.ones(n)]
W1, b1 = rng.normal(0, 1, (2, 16)), np.zeros(16); W2, b2 = rng.normal(0, 1, (16, 1)), np.zeros(1)
sig = lambda v: 1 / (1 + np.exp(-v))
for _ in range(4000):
    h = np.tanh(X @ W1 + b1); p = sig(h @ W2 + b2).ravel()
    d = ((p - y) / len(y))[:, None]; dh = d @ W2.T * (1 - h ** 2)
    W2 -= 0.5 * h.T @ d; b2 -= 0.5 * d.sum(0); W1 -= 0.5 * X.T @ dh; b1 -= 0.5 * dh.sum(0)
gx, gy = np.meshgrid(np.linspace(-1.6, 2.6, 300), np.linspace(-1.1, 1.6, 200))
G = sig(np.tanh(np.c_[gx.ravel(), gy.ravel()] @ W1 + b1) @ W2 + b2).reshape(gx.shape)
acerto = ((p > 0.5) == y).mean()
fig, axs = plt.subplots(1, 2, figsize=(9, 3.3))
for ax, regiao, tit in [(axs[0], None, "os dados: duas classes em forma de lua"), (axs[1], G, f"rede 2-16-1 treinada (acerto no treino {acerto:.0%})")]:
    if regiao is not None:
        ax.contourf(gx, gy, regiao, levels=[0, 0.5, 1], colors=["#d9efe9", "#fbe3bd"])
        ax.contour(gx, gy, regiao, levels=[0.5], colors=[TINTA], linewidths=1.5)
    ax.scatter(*X[y == 0].T, s=10, color=PET); ax.scatter(*X[y == 1].T, s=10, color=AMB)
    ax.set_title(tit, fontsize=10); ax.set_xticks([]); ax.set_yticks([])
salvar(fig, "a03_fronteira")

# aula 4: superfície de perda e caminhos
xd = np.array([1, 2, 3, 4.]); yd = 3 * xd + 1
def perda(w, b): return np.mean((w * xd[:, None, None] + b - yd[:, None, None]) ** 2, axis=0)
Wg, Bg = np.meshgrid(np.linspace(-1, 6, 200), np.linspace(-6, 8, 200))
fig, axs = plt.subplots(1, 3, figsize=(10, 3.2), sharey=True)
for ax, (taxa, cor, nota) in zip(axs, [(0.01, AGUA, "lenta"), (0.04, PET, "ainda no vale"), (0.11, AMB, "ziguezague, mas chega")]):
    ax.contour(Wg, Bg, np.log1p(perda(Wg, Bg)), levels=14, colors=[SUAVE], linewidths=0.5, alpha=0.6)
    w, b, cam = 0.0, -5.0, []
    for _ in range(60):
        cam.append((w, b)); e = w * xd + b - yd
        w -= taxa * np.mean(2 * e * xd); b -= taxa * np.mean(2 * e)
    cam = np.array(cam); ax.plot(cam[:, 0], cam[:, 1], "-o", ms=2.5, color=cor, lw=1.2)
    ax.scatter([3], [1], marker="*", s=160, color=TINTA, zorder=5)
    ax.set_title(f"taxa {taxa}: {nota}", fontsize=10); ax.set_xlim(-1, 6); ax.set_ylim(-6, 8); ax.set_xlabel("peso w")
axs[0].set_ylabel("viés b")
salvar(fig, "a04_superficie")

# aula 5: sub, bom e sobreajuste
xs5 = np.sort(rng.uniform(0, 1, 14)); ys5 = np.sin(2 * np.pi * xs5) + rng.normal(0, 0.2, 14)
xt = np.sort(rng.uniform(0, 1, 60)); yt = np.sin(2 * np.pi * xt) + rng.normal(0, 0.2, 60)
xx = np.linspace(0, 1, 300)
fig, axs = plt.subplots(1, 3, figsize=(9, 2.8), sharey=True)
for ax, g, tit in zip(axs, [1, 3, 12], ["grau 1: subajuste", "grau 3: bom", "grau 12: sobreajuste"]):
    c = np.polyfit(xs5, ys5, g)
    ax.scatter(xs5, ys5, s=18, color=PET, zorder=3); ax.plot(xx, np.clip(np.polyval(c, xx), -2, 2), color=AMB, lw=2)
    ax.set_title(tit, fontsize=10); ax.set_ylim(-2, 2); ax.set_xticks([])
salvar(fig, "a05_ajuste")
# média de 40 sorteios de treino para a curva não depender da sorte
graus = range(0, 11); et, ev = [], []
for g in graus:
    a, b_ = [], []
    for _ in range(40):
        xa = np.sort(rng.uniform(0, 1, 14)); ya = np.sin(2 * np.pi * xa) + rng.normal(0, 0.2, 14)
        c = np.polyfit(xa, ya, g); a.append(np.mean((np.polyval(c, xa) - ya) ** 2)); b_.append(np.mean((np.polyval(c, xt) - yt) ** 2))
    et.append(np.median(a)); ev.append(np.median(b_))
fig, ax = plt.subplots(figsize=(6.5, 3))
ax.plot(graus, et, "-o", color=PET, label="erro no treino"); ax.plot(graus, ev, "-o", color=AMB, label="erro em dados novos")
ax.set_yscale("log"); ax.set_xlabel("complexidade do modelo (grau do polinômio)"); ax.set_ylabel("erro quadrático médio"); ax.legend(fontsize=9)
ax.axvspan(2.5, 5.5, color=AGUA, alpha=0.2); ax.text(4, max(ev) * 0.6, "ponto bom", ha="center", fontsize=9)
salvar(fig, "a05_validacao")

# aula 6: passo da convolução
img = np.array([[0, 0, 0, 1, 1, 1]] * 6)
ker = np.array([[-1, 0, 1]] * 3)
out = np.array([[np.sum(img[r:r + 3, c:c + 3] * ker) for c in range(4)] for r in range(4)])
fig, axs = plt.subplots(1, 3, figsize=(9, 3.2), gridspec_kw={"width_ratios": [6, 3, 4]})
for ax, M, tit, dest in [(axs[0], img, "imagem 6×6", (1, 1)), (axs[1], ker, "filtro 3×3", None), (axs[2], out, "saída 4×4", (1, 1))]:
    ax.set_xlim(0, M.shape[1]); ax.set_ylim(M.shape[0], 0); ax.set_aspect("equal"); ax.axis("off"); ax.set_title(tit, fontsize=10)
    for r in range(M.shape[0]):
        for c in range(M.shape[1]):
            v = M[r, c]; cor = "white" if M is img and v == 0 else (AGUA if v > 0 else ("#fbe3bd" if v < 0 else "white"))
            ax.add_patch(Rectangle((c, r), 1, 1, fc=cor, ec=SUAVE, lw=0.8)); ax.text(c + .5, r + .55, str(v), ha="center", va="center", fontsize=10)
axs[0].add_patch(Rectangle((1, 1), 3, 3, fill=False, ec=AMB, lw=3)); axs[2].add_patch(Rectangle((1, 1), 1, 1, fill=False, ec=AMB, lw=3))
axs[2].text(2, 4.6, "0·(−1)+0·0+1·1 em cada linha = 3", ha="center", fontsize=8.5, color=SUAVE)
salvar(fig, "a06_conv_passo")

# aula 6: mapas de características numa imagem sintética
H = W = 96; yy, xx2 = np.mgrid[0:H, 0:W]
cena = np.zeros((H, W)); cena[15:45, 10:40] = 1; cena[((yy - 65) ** 2 + (xx2 - 65) ** 2) < 18 ** 2] = 0.7; cena[60:90, 8:40] += 0.5 * (np.sin(xx2[60:90, 8:40] / 2) > 0)
def conv(im, k):
    r = np.zeros((im.shape[0] - 2, im.shape[1] - 2))
    for a in range(3):
        for b in range(3): r += k[a, b] * im[a:a + r.shape[0], b:b + r.shape[1]]
    return r
filtros = [("bordas verticais", np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]])), ("bordas horizontais", np.array([[-1, -2, -1], [0, 0, 0], [1, 2, 1]])), ("contorno", np.array([[-1, -1, -1], [-1, 8, -1], [-1, -1, -1]]))]
fig, axs = plt.subplots(1, 5, figsize=(10, 2.4))
axs[0].imshow(cena, cmap="gray"); axs[0].set_title("imagem", fontsize=9)
for ax, (nome, k) in zip(axs[1:4], filtros):
    ax.imshow(np.abs(conv(cena, k)), cmap="magma"); ax.set_title(nome, fontsize=9)
m = np.abs(conv(cena, filtros[2][1])); m = m[:m.shape[0] // 4 * 4, :m.shape[1] // 4 * 4]
axs[4].imshow(m.reshape(m.shape[0] // 4, 4, m.shape[1] // 4, 4).max(axis=(1, 3)), cmap="magma"); axs[4].set_title("contorno após\nmax pooling 4×4", fontsize=9)
for ax in axs: ax.axis("off")
salvar(fig, "a06_mapas")

# aula 7: memória e quantização
fig, axs = plt.subplots(1, 2, figsize=(9, 3))
camadas7 = ["densa\n(32×32×3 → 64)", "convolução\n3×3, 3→64", "separável\n3×3, 3→64"]
params = [32 * 32 * 3 * 64 + 64, 3 * 3 * 3 * 64 + 64, (3 * 3 * 3 + 3) + (3 * 64 + 64)]
axs[0].barh(camadas7, params, color=[AMB, AGUA, PET]); axs[0].set_xscale("log"); axs[0].set_xlabel("parâmetros (escala log)")
for i, v in enumerate(params): axs[0].text(v * 1.15, i, f"{v:,}".replace(",", "."), va="center", fontsize=9)
axs[0].set_xlim(100, 2e6)
Wq = rng.normal(0, 0.05, 20000); esc = np.abs(Wq).max() / 127; Wi = np.round(Wq / esc) * esc
axs[1].hist(Wq, bins=80, color=AGUA, label="float32 (4 bytes)"); axs[1].hist(Wi, bins=80, histtype="step", color=AMB, lw=1.5, label="int8 (1 byte)")
axs[1].set_title(f"20 mil pesos: erro máximo {np.abs(Wq - Wi).max():.4f}", fontsize=10); axs[1].legend(fontsize=8); axs[1].set_yticks([])
salvar(fig, "a07_memoria")

# aula 8: som sintético de três vogais e espectrograma
taxa = 16000; dur = 0.35
formantes = {"a": (800, 1200), "i": (300, 2300), "u": (320, 800)}
som = []
for v in "aiu":
    tt = np.arange(int(taxa * dur)) / taxa; f0 = 130
    pulso = sum(np.sin(2 * np.pi * f0 * k * tt) * np.exp(-((f0 * k - formantes[v][0]) / 180) ** 2 - 0) +
                np.sin(2 * np.pi * f0 * k * tt) * 0.6 * np.exp(-((f0 * k - formantes[v][1]) / 220) ** 2) for k in range(1, 30))
    som.append(pulso * np.hanning(len(tt))); som.append(np.zeros(int(taxa * 0.08)))
som = np.concatenate(som); som /= np.abs(som).max()
fig, axs = plt.subplots(2, 1, figsize=(9, 4), sharex=True, gridspec_kw={"height_ratios": [1, 2]})
tt = np.arange(len(som)) / taxa
axs[0].plot(tt, som, color=PET, lw=0.5); axs[0].set_ylabel("amplitude"); axs[0].set_title("Sinal sintético com as vogais a, i, u (16 mil amostras por segundo)", fontsize=10)
axs[1].specgram(som, NFFT=512, Fs=taxa, noverlap=384, cmap="magma"); axs[1].set_ylim(0, 3500)
axs[1].set_ylabel("frequência (Hz)"); axs[1].set_xlabel("tempo (s)")
for i, v in enumerate("aiu"): axs[1].text(i * (dur + 0.08) + dur / 2, 3200, v, color="white", ha="center", fontsize=14, weight="bold")
salvar(fig, "a08_som")

# aula 9: habitual de duas pessoas
xg = np.linspace(8, 16, 500)
fig, ax = plt.subplots(figsize=(7, 3))
for mu, sd, cor, nome in [(10, 0.2, PET, "pessoa A: média 10, desvio 0,2"), (12, 1, AMB, "pessoa B: média 12, desvio 1")]:
    dens = np.exp(-(xg - mu) ** 2 / (2 * sd ** 2)); ax.fill_between(xg, dens, color=cor, alpha=0.35); ax.plot(xg, dens, color=cor, label=nome)
ax.axvline(11, color=TINTA, ls="--"); ax.text(11.05, 0.92, "medida 11:\nz = +5 para A\nz = −1 para B", fontsize=9, va="top")
ax.set_yticks([]); ax.set_xlabel("valor medido"); ax.legend(fontsize=9, loc="upper center", bbox_to_anchor=(0.5, -0.3), ncol=2, frameon=False)
salvar(fig, "a09_habitual")

# aula 10: a média esconde grupos (números inventados)
fig, ax = plt.subplots(figsize=(7, 2.8))
grupos = ["média geral", "grupo 1\n(70% dos dados)", "grupo 2\n(25%)", "grupo 3\n(5%)"]; vals = [90, 95, 82, 61]
ax.bar(grupos, vals, color=[PET, AGUA, AGUA, AMB]); ax.set_ylim(0, 100); ax.set_ylabel("acerto (%)")
for i, v in enumerate(vals): ax.text(i, v + 2, f"{v}%", ha="center")
ax.set_title("Exemplo inventado: 90% de acerto geral, mas 61% no grupo com poucos dados", fontsize=10)
salvar(fig, "a10_grupos")

# aula 11: portas no plano
fig, axs = plt.subplots(1, 4, figsize=(10, 2.8))
P = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
casos = [("E", [0, 0, 0, 1], [(1, 1, -1.5)]), ("OU", [0, 1, 1, 1], [(1, 1, -0.5)]), ("NÃO-E", [1, 1, 1, 0], [(-1, -1, 1.5)]), ("XOU: duas retas", [0, 1, 1, 0], [(1, 1, -0.5), (-1, -1, 1.5)])]
lx = np.linspace(-0.4, 1.4, 10)
for ax, (nome, alvo, retas) in zip(axs, casos):
    for (w1, w2, b) in retas: ax.plot(lx, -(w1 * lx + b) / w2, color=PET, lw=2)
    if len(retas) == 2: ax.fill_between(lx, -(lx - 0.5), -(lx - 1.5), color=AGUA, alpha=0.3)
    for (x1, x2), a in zip(P, alvo): ax.scatter(x1, x2, s=150, color=AMB if a else "white", edgecolor=TINTA, zorder=3)
    ax.set_xlim(-0.4, 1.4); ax.set_ylim(-0.4, 1.4); ax.set_aspect("equal"); ax.set_title(nome, fontsize=10); ax.set_xticks([0, 1]); ax.set_yticks([0, 1])
salvar(fig, "a11_portas")

# aula 12: do quadro da câmera à probabilidade
quadro = np.ones((240, 320)) * 0.85; yy, xx3 = np.mgrid[0:240, 0:320]
quadro[((yy - 130) / 70) ** 2 + ((xx3 - 160) / 55) ** 2 < 1] = 0.35
for k in range(4): quadro[40:110, 118 + k * 22:132 + k * 22] = 0.35
quadro += rng.normal(0, 0.03, quadro.shape)
peq = quadro.reshape(24, 10, 32, 10).mean(axis=(1, 3)); vet = ((peq - peq.mean()) / peq.std()).ravel()
fig = plt.figure(figsize=(10, 2.6)); gs = fig.add_gridspec(1, 5, width_ratios=[3, 2.4, 3.2, 1.2, 1.4])
a0 = fig.add_subplot(gs[0]); a0.imshow(quadro, cmap="gray", vmin=0, vmax=1); a0.set_title("quadro 320×240\n(ilustração)", fontsize=9)
a1 = fig.add_subplot(gs[1]); a1.imshow(peq, cmap="gray"); a1.set_title("32×24 em cinza", fontsize=9)
a2 = fig.add_subplot(gs[2]); a2.imshow(vet[None, :200], aspect="auto", cmap="gray"); a2.set_title("vetor de 768 números\n(primeiros 200)", fontsize=9)
a3 = fig.add_subplot(gs[3]); a3.axis("off"); a3.add_patch(Circle((0.5, 0.5), 0.35, fc=AGUA, ec=TINTA)); a3.text(0.5, 0.5, "σ(w·x+b)", ha="center", va="center", fontsize=8); a3.set_xlim(0, 1); a3.set_ylim(0, 1); a3.set_aspect("equal")
a4 = fig.add_subplot(gs[4]); a4.barh(["B", "A"], [0.12, 0.88], color=[AGUA, AMB]); a4.set_xlim(0, 1); a4.set_title("probabilidade", fontsize=9)
for a in (a0, a1, a2): a.set_xticks([]); a.set_yticks([])
salvar(fig, "a12_pipeline")
