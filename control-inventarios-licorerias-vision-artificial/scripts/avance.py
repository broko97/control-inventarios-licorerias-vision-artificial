# -*- coding: utf-8 -*-
"""Resume el avance semanal y regenera docs/avance_semanal.png.

Uso (desde la raíz del repositorio):  python scripts/avance.py
Requiere: pip install matplotlib
"""
import csv, os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARCHIVO = os.path.join(RAIZ, "SEGUIMIENTO_SEMANAL.csv")
SALIDA = os.path.join(RAIZ, "docs", "avance_semanal.png")

filas = list(csv.DictReader(open(ARCHIVO, encoding="utf-8-sig")))
sem = [int(f["semana"]) for f in filas]
plan = [float(f["avance_acumulado_planeado"]) for f in filas]
real = [float(f["avance_acumulado_real"]) if f["avance_acumulado_real"].strip() else None for f in filas]

llenas = [i for i, r in enumerate(real) if r is not None]
print("Semana | Planeado | Real | Desviación")
for i in llenas:
    print(f"  S{sem[i]:<4}| {plan[i]:>7.0f}% | {real[i]:>3.0f}% | {real[i] - plan[i]:+.0f} pp")
if llenas:
    u = llenas[-1]
    d = real[u] - plan[u]
    estado = "al día o adelantado" if d >= 0 else "atrasado"
    print(f"\nÚltima semana registrada: S{sem[u]}. Desviación: {d:+.0f} puntos porcentuales ({estado}).")
else:
    print("\nAún no hay avance real registrado.")

fig, ax = plt.subplots(figsize=(10, 4.6))
ax.plot(sem, plan, marker="o", lw=2, color="#1F4E79", label="Avance acumulado planeado (%)")
if llenas:
    ax.plot([sem[i] for i in llenas], [real[i] for i in llenas], marker="s", lw=2, color="#E45756",
            label="Avance acumulado real (%)")
ax.set_xticks(sem)
ax.set_xticklabels([f"S{s}" for s in sem])
ax.set_ylim(0, 105)
ax.set_xlabel("Semana de ejecución")
ax.set_ylabel("Avance (%)")
ax.grid(axis="y", color="#EEEEEE")
ax.legend(frameon=False)
ax.set_title("Avance planeado frente al real")
fig.tight_layout()
fig.savefig(SALIDA, dpi=200)
print("Gráfico guardado en", SALIDA)
