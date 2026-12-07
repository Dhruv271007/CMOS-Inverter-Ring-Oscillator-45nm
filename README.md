<div align="center">

# ⚡ CMOS Inverter & 5-Stage Ring Oscillator in 45 nm

### Full-custom design → layout → DRC / LVS → parasitic extraction → post-layout analysis, in Cadence Virtuoso (gpdk045)

![Cadence Virtuoso](https://img.shields.io/badge/Cadence-Virtuoso-C4122F?style=for-the-badge)
![Spectre](https://img.shields.io/badge/Simulator-Spectre%20%2F%20ADE%20Assembler-8B0000?style=for-the-badge)
![PVS](https://img.shields.io/badge/Cadence%20PVS-DRC%20%7C%20LVS-2E7D32?style=for-the-badge)
![Quantus](https://img.shields.io/badge/Extraction-Quantus%20PEX-1565C0?style=for-the-badge)
![Technology](https://img.shields.io/badge/Technology-gpdk045%20(45%20nm)-555?style=for-the-badge)

**Symmetric inverter at W<sub>P</sub> = 191 nm (|T<sub>r</sub> − T<sub>f</sub>| = 0.03 ps)** &nbsp;•&nbsp; **DRC & LVS clean** &nbsp;•&nbsp; **Ring oscillator 13.57 GHz → 7.65 GHz after RC extraction**

*EE 204 Analog Circuits course project, IIT Bombay*

<img src="figures/09_layout_gates_body_ties.png" width="360" alt="Inverter layout"/> &nbsp; <img src="figures/24_ring_osc_comparison.png" width="480" alt="Ring oscillator: all extraction cases"/>

</div>

---

> **About this repository.** The design was done entirely by me in Cadence Virtuoso on IIT Bombay lab servers. The Cadence design database and the gpdk045 PDK can't be taken off those machines (the PDK is licensed), so this repository documents the design flow and results with the original screenshots, measured data, an analysis script that re-plots the results, and the full [project report](report/EE204_Analog_Project_Report.pdf).

---

## 📑 Contents

1. [Results at a glance](#-results-at-a-glance)
2. [Design flow](#-design-flow)
3. [Part 1: Inverter design](#-part-1-inverter-design)
4. [Part 2: Sizing for symmetric switching](#-part-2-sizing-for-symmetric-switching)
5. [Part 3: Layout, DRC, LVS, PEX](#-part-3-layout-drc-lvs-pex)
6. [Part 4: 5-stage ring oscillator](#-part-4-5-stage-ring-oscillator)
7. [Part 5: Post-layout parasitic analysis](#-part-5-post-layout-parasitic-analysis)
8. [Repository layout](#-repository-layout)
9. [Re-plotting the results](#-re-plotting-the-results)

---

## 🏆 Results at a glance

| Item | Result |
|---|---|
| Initial inverter (W<sub>P</sub> = 120 nm) | T<sub>r</sub> = 20.52 ps, T<sub>f</sub> = 13.46 ps, mismatch 7.06 ps |
| **Symmetric inverter** | **W<sub>P</sub> = 191 nm**: T<sub>r</sub> = 13.83 ps, T<sub>f</sub> = 13.80 ps, **mismatch 0.03 ps** |
| Layout verification | ✅ DRC clean · ✅ LVS match · ✅ Quantus PEX (R, C, RC views) |
| Ring oscillator (schematic) | **13.57 GHz** (period ≈ 73.7 ps, t<sub>pd</sub> ≈ 7.4 ps per stage) |
| Ring oscillator (R-only extracted) | 13.34 GHz (**−1.7 %**) |
| Ring oscillator (C-only extracted) | 7.76 GHz (**−42.8 %**) |
| Ring oscillator (RC extracted) | **7.65 GHz (−43.6 %)** |
| **Key finding** | **Parasitic capacitance**, not interconnect resistance, causes almost all of the post-layout slowdown |

---

## 🔁 Design flow

```mermaid
flowchart LR
    S["📐 Schematic<br/>+ symbol"] --> T["🧪 Testbench<br/>ADE Assembler"]
    T --> W["📈 W_P sweep<br/>T_r = T_f at 191 nm"]
    W --> L["🧱 Layout<br/>gpdk045"]
    L --> D["✅ DRC"]
    D --> V["✅ LVS"]
    V --> P["🧲 Quantus PEX<br/>RC / R / C views"]
    W --> R["🔁 5-stage<br/>ring oscillator"]
    P --> R2["📉 Post-layout<br/>ring oscillator sims"]
    R --> R2
```

---

## 🔌 Part 1: Inverter design

| Schematic | Symbol |
|:---:|:---:|
| <img src="figures/01_inverter_schematic.png" width="380"/> | <img src="figures/02_inverter_symbol.png" width="420"/> |

| Testbench | ADE Assembler (Maestro) setup |
|:---:|:---:|
| <img src="figures/03_inverter_testbench.png" width="420"/> | <img src="figures/04_ade_assembler_setup.png" width="420"/> |

### Transient simulation: rise and fall time (W<sub>P</sub> = 120 nm)

| Measurement | Input / output waveforms |
|:---:|:---:|
| <img src="figures/05a_rise_fall_measurement.png" width="420"/> | <img src="figures/06_inverter_transient.png" width="420"/> |

<details><summary>More measurement screenshots</summary><br/>
<img src="figures/05b_rise_fall_measurement.png" width="720"/>
</details>

---

## ⚖️ Part 2: Sizing for symmetric switching

The **rise time** is set by the PMOS pull-up. Holes have lower mobility than electrons, so a PMOS as wide as the NMOS conducts less current and charges the load more slowly (T<sub>r</sub> = 20.52 ps vs T<sub>f</sub> = 13.46 ps). Drain current scales with W/L, so I widened the PMOS and swept W<sub>P</sub> to find where T<sub>r</sub> = T<sub>f</sub>.

<div align="center"><img src="plots/wp_sweep_rise_fall.png" width="620"/></div>

| W<sub>P</sub> (nm) | T<sub>r</sub> (ps) | T<sub>f</sub> (ps) | \|T<sub>r</sub> − T<sub>f</sub>\| (ps) |
|---:|---:|---:|---:|
| 120 | 20.52 | 13.46 | 7.06 |
| 140 | 19.30 | 13.90 | 5.40 |
| 160 | 16.01 | 13.60 | 2.41 |
| 180 | 14.57 | 13.78 | 0.79 |
| 190 | 13.34 | 13.86 | 0.52 |
| **191** | **13.83** | **13.80** | **0.03** ✅ |
| 192 | 13.77 | 13.81 | 0.04 |
| 193 | 13.71 | 13.83 | 0.12 |
| 194 | 13.65 | 13.84 | 0.19 |
| 195 | 13.60 | 13.84 | 0.24 |
| 200 | 12.31 | 13.94 | 1.63 |

| Finding the optimum | Parametric sweep in ADE |
|:---:|:---:|
| <img src="figures/07_optimal_wp.png" width="420"/> | <img src="figures/08_wp_parametric_sweep.png" width="420"/> |

---

## 🧱 Part 3: Layout, DRC, LVS, PEX

### Layers used

| Layer | Purpose | Used in |
|---|---|---|
| Nwell | N-well containing the PMOS | PMOS |
| Oxide | Active-region mask | Both |
| Poly | Gate conductor | Both |
| Nimp | N-type source/drain implant | NMOS |
| Pimp | P-type source/drain implant | PMOS |
| Cont | Contacts to Metal1 | Both |
| Metal1 | First interconnect metal | Both |

| Gate connections & body ties | Routed layout with 4 pins (Vin, Vout, VDD, GND) |
|:---:|:---:|
| <img src="figures/09_layout_gates_body_ties.png" width="330"/> | <img src="figures/10a_layout_routed.png" width="470"/> |

<details><summary>Pin view</summary><br/>
<img src="figures/10b_layout_pins.png" width="720"/>
</details>

### ✅ Design Rule Check

| DRC log | DRC results viewer |
|:---:|:---:|
| <img src="figures/11_drc_log.png" width="380"/> | <img src="figures/12_drc_results.png" width="460"/> |

### ✅ Layout vs Schematic and 🧲 parasitic extraction

| LVS results | Quantus PEX run |
|:---:|:---:|
| <img src="figures/13_lvs_results.png" width="460"/> | <img src="figures/14_pex_run.png" width="330"/> |

<div align="center">
<img src="figures/15_parasitic_components.png" width="620"/><br/>
<em>Extracted parasitic resistors and capacitors in the av_extracted view</em>
</div>

---

## 🔁 Part 4: 5-stage ring oscillator

An odd number of inverters in a loop has **no stable logic state**, so the circuit oscillates. The period is T = 2·N·t<sub>pd</sub>, so f = 1 / (2·N·t<sub>pd</sub>).

| Working principle (handwritten) | |
|:---:|:---:|
| <img src="figures/16_ring_osc_notes_1.png" width="330"/> | <img src="figures/17_ring_osc_notes_2.png" width="420"/> |

<div align="center"><img src="figures/18_ring_osc_schematic.png" width="720"/><br/><em>5-stage ring oscillator built from the symmetric inverter</em></div>

**Why an initial condition is needed.** The loop has an unstable analog equilibrium near V<sub>DD</sub>/2, where the PMOS and NMOS currents of every stage balance. A simulator can sit at that point forever, so one node is given an initial condition to kick the circuit into oscillation.

<div align="center"><img src="figures/19_ring_osc_transient.png" width="720"/><br/><em>Annotated transient output: <b>13.5657 GHz</b> (schematic)</em></div>

**Overshoot and undershoot.** The output briefly goes above 1 V and below 0 V at each transition. This is caused by the **gate–drain (Miller) capacitance** coupling the fast input edge straight onto the output node. An ideal square-wave model doesn't capture this.

---

## 📉 Part 5: Post-layout parasitic analysis

I re-simulated the ring oscillator using the inverter's **RC-, R-only and C-only extracted views** to separate the two effects.

| RC extracted (7.65 GHz) | R-only (13.34 GHz) | C-only (7.76 GHz) |
|:---:|:---:|:---:|
| <img src="figures/20_ring_osc_rc_extracted.png" width="280"/> | <img src="figures/22_ring_osc_r_only.png" width="280"/> | <img src="figures/23_ring_osc_c_only.png" width="280"/> |

<details><summary>Extraction setup (R-only / C-only views)</summary><br/>
<img src="figures/21a_r_only_c_only_run.png" width="360"/> <img src="figures/21b_extracted_views.png" width="320"/>
</details>

<div align="center"><img src="figures/24_ring_osc_comparison.png" width="720"/><br/><em>All four cases overlaid</em></div>

| Frequency | Derived per-stage delay |
|:---:|:---:|
| <img src="plots/ring_osc_frequency.png" width="420"/> | <img src="plots/ring_osc_stage_delay.png" width="420"/> |

| Case | Frequency | Change | t<sub>pd</sub> = 1/(2Nf) |
|---|---:|---:|---:|
| Schematic | 13.5657 GHz | — | 7.37 ps |
| R-only | 13.34 GHz | −1.7 % | 7.50 ps |
| C-only | 7.76 GHz | −42.8 % | 12.89 ps |
| **RC** | **7.65 GHz** | **−43.6 %** | **13.07 ps** |

### 🧠 Takeaway

- **Capacitance dominates.** Extracted capacitance (junction, overlap and wiring) adds to the load each inverter must charge and discharge. With the same drive current, that stretches T<sub>r</sub> and T<sub>f</sub> and nearly **halves** the frequency.
- **Resistance is secondary.** Short Metal1 and poly wires in a single-inverter cell add only ~1.7 %.
- **RC is slightly slower than C-only.** The small extra resistance adds a little more delay on top of the capacitive load.
- **Lesson:** schematic-only simulation overestimates speed by almost 2× here. Post-layout extraction is essential before trusting any timing number.

---

## 📁 Repository layout

```
.
├── README.md
├── report/
│   └── EE204_Analog_Project_Report.pdf    Full 19-page project report
├── figures/                               All 24 report figures (original Cadence screenshots)
├── plots/                                 Clean plots regenerated from the measured data
└── analysis/
    └── plot_results.py                    Re-plots the W_P sweep and ring-oscillator results
```

## 📊 Re-plotting the results

```bash
pip install matplotlib
python analysis/plot_results.py
```

This regenerates everything in `plots/` and prints the ring-oscillator summary (frequency, period, per-stage delay, % drop).

---

<div align="center">

**EE 204 · Analog Circuits · IIT Bombay**

*Schematic → layout → silicon-realistic timing.*

</div>
