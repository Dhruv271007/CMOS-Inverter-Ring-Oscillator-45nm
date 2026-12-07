"""
Plots the measured results of the EE204 project (data taken from the Cadence
Virtuoso / Spectre simulations reported in report/EE204_Analog_Project_Report.pdf).

  1. Rise / fall time of the CMOS inverter vs PMOS width W_P
  2. |Tr - Tf| vs W_P  (symmetric point at W_P = 191 nm)
  3. 5-stage ring-oscillator frequency: schematic vs R / C / RC extracted
  4. Per-stage delay derived from the frequency:  t_pd = 1 / (2 N f)

Run:  python analysis/plot_results.py   (writes PNGs into plots/)
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "plots")
os.makedirs(OUT, exist_ok=True)

# ---- Inverter W_P sweep (NMOS fixed, L = 45 nm) -----------------------------
wp = [120, 140, 160, 180, 190, 191, 192, 193, 194, 195, 200]          # nm
tr = [20.52, 19.30, 16.01, 14.57, 13.34, 13.83, 13.77, 13.71, 13.65, 13.60, 12.31]  # ps
tf = [13.46, 13.90, 13.60, 13.78, 13.86, 13.80, 13.81, 13.83, 13.84, 13.84, 13.94]  # ps
diff = [abs(a - b) for a, b in zip(tr, tf)]

plt.figure(figsize=(7, 4.5))
plt.plot(wp, tr, "o-", label="Rise time $T_r$")
plt.plot(wp, tf, "s-", label="Fall time $T_f$")
plt.axvline(191, ls="--", c="gray")
plt.annotate("$W_P$ = 191 nm\n$T_r$ ≈ $T_f$ ≈ 13.8 ps", xy=(191, 13.82), xytext=(150, 18),
             arrowprops=dict(arrowstyle="->"))
plt.xlabel("PMOS width $W_P$ (nm)"); plt.ylabel("Time (ps)")
plt.title("CMOS inverter: rise/fall time vs PMOS width (gpdk045)")
plt.grid(alpha=.3); plt.legend(); plt.tight_layout()
plt.savefig(os.path.join(OUT, "wp_sweep_rise_fall.png"), dpi=150); plt.close()

plt.figure(figsize=(7, 4.5))
plt.plot(wp, diff, "o-", c="purple")
plt.axvline(191, ls="--", c="gray")
plt.xlabel("PMOS width $W_P$ (nm)"); plt.ylabel("$|T_r - T_f|$ (ps)")
plt.title("Rise/fall mismatch: minimum 0.03 ps at $W_P$ = 191 nm")
plt.grid(alpha=.3); plt.tight_layout()
plt.savefig(os.path.join(OUT, "wp_sweep_mismatch.png"), dpi=150); plt.close()

# ---- Ring oscillator: effect of extracted parasitics -----------------------
N = 5
cases = ["Schematic", "R-only", "C-only", "RC"]
freq = [13.5657, 13.34, 7.76, 7.65]                                   # GHz
base = freq[0]
colors = ["#2b8a3e", "#1971c2", "#e8590c", "#c92a2a"]

plt.figure(figsize=(7, 4.5))
bars = plt.bar(cases, freq, color=colors)
for b, f in zip(bars, freq):
    drop = (1 - f / base) * 100
    label = f"{f:.2f} GHz" + ("" if f == base else f"\n(−{drop:.1f} %)")
    plt.text(b.get_x() + b.get_width() / 2, f + 0.2, label, ha="center", va="bottom")
plt.ylim(0, 16.5)
plt.ylabel("Oscillation frequency (GHz)")
plt.title("5-stage ring oscillator: schematic vs post-layout extraction")
plt.tight_layout()
plt.savefig(os.path.join(OUT, "ring_osc_frequency.png"), dpi=150); plt.close()

tpd = [1e3 / (2 * N * f) for f in freq]                               # ps (f in GHz)
plt.figure(figsize=(7, 4.5))
bars = plt.bar(cases, tpd, color=colors)
for b, t in zip(bars, tpd):
    plt.text(b.get_x() + b.get_width() / 2, t + 0.15, f"{t:.2f} ps", ha="center")
plt.ylabel("Per-stage delay $t_{pd} = 1/(2Nf)$ (ps)")
plt.title("Derived inverter propagation delay (N = 5)")
plt.tight_layout()
plt.savefig(os.path.join(OUT, "ring_osc_stage_delay.png"), dpi=150); plt.close()

print("Ring oscillator summary")
for c, f, t in zip(cases, freq, tpd):
    print(f"  {c:9s} f = {f:7.4f} GHz   T = {1e3 / f:6.2f} ps   t_pd = {t:5.2f} ps   drop = {(1 - f / base) * 100:5.1f} %")
print("Plots written to", os.path.abspath(OUT))
