#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
HILL CLIMBING - Dağ Tırmanışı
Tırmanıcı rastgele bir noktadan başlar, her adımda sağına ve soluna bakar,
daha yüksek olan tarafa gider. Gidecek yer kalmayınca durur.

  - Plato           : etraf dümdüz, yön bulamaz ve takılır
  - Yerel maksimum  : küçük bir tepe, "zirvedeyim" sanar
  - Global maksimum : gerçek zirve

Butonla baştan başlatabilir ya da dağa tıklayıp başlangıç noktasını seçebilirsin.

Kurulum:   pip install numpy matplotlib
Çalıştır:  python hill_climbing_dag.py
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Button
from matplotlib.animation import FuncAnimation

# ----------------------------- DAĞ -----------------------------------
x = np.linspace(0, 100, 401)          # adım = 0.25
sig = lambda z: 1 / (1 + np.exp(-z))
y = (0.5
     + 3.0 * (sig((x - 8) * 1.5) - sig((x - 22) * 1.5))   # plato (düz alan)
     + 4.5 * np.exp(-((x - 38) / 6) ** 2)                 # yerel maksimum
     + 8.0 * np.exp(-((x - 68) / 7) ** 2)                 # global maksimum
     + 3.0 * np.exp(-((x - 91) / 4) ** 2))                # yerel maksimum
G = int(np.argmax(y))
EPS = 1e-3

# ----------------------------- ÇİZİM ---------------------------------
fig, ax = plt.subplots(figsize=(12, 6.5), facecolor="#0f172a")
plt.subplots_adjust(bottom=0.16, top=0.88)
ax.set_facecolor("#0f172a")
ax.set_xlim(0, 100); ax.set_ylim(0, 10.5)
ax.axis("off")

ax.fill_between(x, 0, y, color="#334155")
ax.plot(x, y, color="#94a3b8", lw=2)

def etiket(xp, metin, renk, dy=1.0):
    i = int(np.argmin(abs(x - xp)))
    ax.annotate(metin, (x[i], y[i]), (x[i], y[i] + dy), color=renk, ha="center",
                fontsize=11, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=renk))

etiket(15, "PLATO", "#fde047", 1.6)
etiket(38, "YEREL MAKSİMUM", "#f87171")
etiket(91, "YEREL MAKSİMUM", "#f87171")
etiket(x[G], "GLOBAL MAKSİMUM", "#4ade80", 1.2)

trail, = ax.plot([], [], color="#22d3ee", lw=3, alpha=0.7)
ball, = ax.plot([], [], "o", ms=16, color="#22d3ee", mec="white", mew=2, zorder=5)
durum = fig.text(0.5, 0.93, "", ha="center", color="white", fontsize=16, fontweight="bold")
skor = fig.text(0.98, 0.05, "", ha="right", color="#cbd5e1", fontsize=11, family="monospace")

# ----------------------------- ALGORİTMA ------------------------------
state = {"i": 0, "path": [], "done": False}
stats = {"global": 0, "yerel": 0, "plato": 0}


def baslat(i=None):
    state["i"] = np.random.randint(0, len(x)) if i is None else i
    state["path"] = [state["i"]]
    state["done"] = False
    ball.set_color("#22d3ee")
    durum.set_text("Tırmanıyor...")
    durum.set_color("white")


def adim():
    i = state["i"]
    komsular = [j for j in (i - 1, i + 1) if 0 <= j < len(x)]
    en_iyi = max(komsular, key=lambda j: y[j])
    if y[en_iyi] > y[i] + EPS:            # daha yüksek komşu var: oraya git
        state["i"] = en_iyi
        state["path"].append(en_iyi)
        return
    # gidecek yer yok, neden durduğunu bul
    state["done"] = True
    if abs(i - G) <= 2:
        stats["global"] += 1
        durum.set_text("★ GLOBAL MAKSİMUM bulundu!"); renk = "#4ade80"
    elif any(abs(y[j] - y[i]) <= EPS for j in komsular):
        stats["plato"] += 1
        durum.set_text("PLATODA takıldı: etraf düz, yön bulamıyor"); renk = "#fde047"
    else:
        stats["yerel"] += 1
        durum.set_text("YEREL MAKSİMUMA takıldı: zirve sandı ama değil"); renk = "#f87171"
    durum.set_color(renk); ball.set_color(renk)


def guncelle(_):
    if not state["done"]:
        adim()
    p = state["path"]
    trail.set_data(x[p], y[p] + 0.15)
    ball.set_data([x[state["i"]]], [y[state["i"]] + 0.25])
    skor.set_text(f"Global: {stats['global']}   Yerel: {stats['yerel']}   Plato: {stats['plato']}")
    return ()


def tikla(e):                              # dağa tıklayınca oradan başla
    if e.inaxes == ax and e.xdata is not None:
        baslat(int(np.argmin(abs(x - e.xdata))))


btn = Button(fig.add_axes([0.40, 0.04, 0.20, 0.07]), "Baştan Başlat",
             color="#0e7490", hovercolor="#155e75")
btn.label.set_color("white"); btn.label.set_fontsize(12); btn.label.set_fontweight("bold")
btn.on_clicked(lambda e: baslat())
fig.canvas.mpl_connect("button_press_event", tikla)
fig.text(0.02, 0.05, "İpucu: dağa tıklayıp başlangıç noktasını seçebilirsin",
         color="#64748b", fontsize=10)

baslat()
anim = FuncAnimation(fig, guncelle, interval=30, cache_frame_data=False)
plt.show()