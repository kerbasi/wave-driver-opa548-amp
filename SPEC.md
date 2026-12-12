# Mechanical Wave Driver Voltage Amplifier (OPA548)

## Project Goal
Design and build a DC-coupled linear voltage amplifier to drive an **Arbor Scientific Mechanical Wave Driver (P7-1000)** for an undergraduate standing-waves & impedance-sweep lab.
- **Control Signal:** Oscilloscope built-in waveform generator (sine wave).
- **Frequency Range:** 1 Hz – 500 Hz (scan/sweep mode).
- **Measurements:**
  - `Ch1` (standard probe, DC-coupled): Voltage across wave driver ($V_{\text{driver}}$).
  - `Ch2` (differential probe, DC-coupled): Voltage across high-side $1\,\Omega$ shunt ($V_{\text{shunt}} \Rightarrow I$).
- **Output:** Compute and plot complex impedance $Z(f) = R_{\text{shunt}} \cdot \frac{V_{\text{driver}}}{V_{\text{shunt}}}$ (magnitude and phase) over 1–500 Hz.

## Load Specifications (Arbor Scientific P7-1000)
- Electromechanical voice-coil actuator, nominally ~8 Ω.
- Protected by a **1 A / 250 V fuse** (keep drive current < 1 A).

## Finalized Amplifier Architecture
- **IC:** Genuine TI **OPA548T** (7-pin TO-220). *Note: TO-220 tab is internally connected to `V-` (Pin 4) — requires insulating pad + shoulder washer on heatsink.*
- **Power Supply:** Integrated isolated ±12 V DC-DC supply on the same PCB — powered by an external **24 V DC / 2 A wall brick** (5.5 × 2.1 mm barrel jack, zero mains wiring) → 2 A PTC fuse + `1N5822` reverse-polarity diode → **2" × 1" 30 W isolated ±12 V DC-DC module** (`TRACO TEN 30-2422` / `CUI PQA30-D24-D12-D` / `Cincon EC5BE24-12D`, ±12 V @ ±1.25 A) → dual LC pi-filter (`10 µH` + `470 µF`).
- **Gain:** $G = 2$ (using 10k/10k; switch feedback to 20k + 47–68 pF for $G = 3$ if scope generator caps at 5 Vpp).

### Pinout & Connections
| Pin | Name | Connection |
| :--- | :--- | :--- |
| **1** | `+IN` | BNC input → **47k–100k pull-down to GND** (at BNC) → 10k series → Pin 1; 100 pF to GND at Pin 1 |
| **2** | `-IN` | 10k to post-shunt node (top of coil); 10k to GND; 100 pF directly to Pin 6 (nested HF feedback) |
| **3** | `ILIM` | 75.0 kΩ (1%) to Pin 4 (`V-`) → $I_{\text{LIM}} \approx 0.84\text{ A}$ nominal ($< 0.95\text{ A}$ worst-case) |
| **4** | `V-` | -15 V; 100 nF ceramic + 470 µF (≥25 V) electrolytic to GND right at pin |
| **5** | `V+` | +15 V; 100 nF ceramic + 470 µF (≥25 V) electrolytic to GND right at pin |
| **6** | `OUT` | High-side **1 Ω (1%, 3–5 W, non-inductive)** shunt → Driver → GND; Zobel network (**10 Ω 1 W + 100 nF**) to GND *before* shunt; Schottky clamp diodes (`1N5819` / `SS34`) to `V+` and `V-` |
| **7** | `E/S` | Leave open (output enabled) |

## Sourcing Strategy
- **Authorized distributor (Mouser/DigiKey):** OPA548T, 1 Ω 1% non-inductive shunt, 1% feedback/ILIM resistors, Schottky diodes.
- **AliExpress / local:** TO-220 heatsink + isolation kit, BNC/banana jacks, enclosure/perfboard.

## Next Steps
1. Simulate stability, phase response (1–500 Hz), and thermal dissipation in LTspice.
2. Create KiCad schematic, PCB layout, and BOM.
3. (Optional) Write a Python script to control the scope sweep and plot $Z(f)$ for students.
