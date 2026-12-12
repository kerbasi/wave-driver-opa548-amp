# Test Unit (Perfboard) BOM & Cost Estimate — Qty 1

Estimated single-unit pricing in **USD** for building **1 prototype test unit on perfboard/protoboard** (no custom PCB fab cost).

---

## 1. Authorized Distributor Order (Mouser / DigiKey)
*Recommended to consolidate into a single DigiKey or Mouser order to pay shipping once (and hit free-shipping thresholds if ordering spares).*

| Item | Designator | Qty | Part / Suggested MPN | Est. Unit Price | Line Total |
| :--- | :--- | :---: | :--- | :---: | :---: |
| **Power Op-Amp** | `U1` | 1 | TI **OPA548T** (Mouser ~\$21.85 / DigiKey ~\$24.50) | \$22.00 | \$22.00 |
| **Isolated ±12 V DC-DC (30 W)** | `PS1` | 1 | Mean Well **DKMW30G-12** *(1"×1", ±12 V @ ±1.25 A — saves ~\$40 vs Traco TEN 30-2422!)* | \$32.50 | \$32.50 |
| **1.0 Ω 1% 5 W Non-Inductive Shunt** | `R7` | 1 | Vishay **NS0051R000FE12** or Bourns **PWR220T-20-1R00F** | \$3.50 | \$3.50 |
| **10 Ω 1 W Zobel Resistor** | `R6` | 1 | Yageo `FMP100JR-52-10R` (metal oxide) | \$0.30 | \$0.30 |
| **1/4 W 1% Metal Film Resistors** | `R1–R5, R8` | 7 | `10k` (×3), `47k` (×1), `75.0k` (×1), `2.2k` (×1) *(buy 10-packs ~\$0.10 ea)* | \$0.15 | \$1.05 |
| **10 µH 2 A Inductors (LC Filter)** | `L1, L2` | 2 | Bourns `RLB1014-100ML` (radial) | \$1.10 | \$2.20 |
| **2 A Resettable PTC Fuse** | `F1` | 1 | Bourns `MF-R185` or `MF-R250` | \$0.65 | \$0.65 |
| **Schottky Diodes (Clamps & Rev-Pol)** | `D1, D2, D3` | 3 | `1N5819` (×2, ~\$0.30 ea) + `1N5822` (×1, ~\$0.50) | — | \$1.10 |
| **Ceramic Capacitors** | `C1–C5, C11` | 6 | `100 pF` C0G (×2, ~\$0.35) + `100 nF` 50 V X7R (×4, ~\$0.25) | — | \$1.70 |
| **Electrolytic Capacitors (35 V)** | `C6–C10` | 5 | `470 µF 35 V` (×2, ~\$0.85) + `100 µF 35 V` (×3, ~\$0.45) | — | \$3.05 |
| **Green 3 mm Power LED** | `D4` | 1 | Standard 3 mm green THT LED | \$0.25 | \$0.25 |
| **Subtotal — Mouser / DigiKey** | | | | | **\$68.30** |

*(Tip: Order **2× `OPA548T`** if budget allows, since perfboard wiring mistakes can destroy the op-amp and re-ordering incurs another shipping fee.)*

---

## 2. AliExpress / Local Parts (Hardware, Connectors & Perfboard)

| Item | Qty | Description | Est. Cost |
| :--- | :---: | :--- | :---: |
| **Perfboard / Protoboard** | 1 | Double-sided plated-through FR4 perfboard (e.g., 9×15 cm or 10×15 cm) | \$2.00 |
| **24 V DC / 2 A Wall Adapter** | 1 | External 24 V 2 A brick (5.5 × 2.1 mm center-positive) | \$10.00 |
| **TO-220 Heatsink (≤ 5 °C/W)** | 1 | Extruded aluminum TO-220 heatsink (≥ 40×30×25 mm) | \$3.00 |
| **TO-220 Isolation Kit** | 1 | Sil-Pad / mica insulator + M3 nylon shoulder washer + M3 screw/nut *(mandatory — tab = V−!)* | \$1.00 |
| **Connectors** | 1 set | 1× BNC jack, 1× 5.5×2.1 mm DC jack, 1 pair 4 mm banana binding posts, 2-pin terminal block | \$5.00 |
| **Test Loops & Hookup Wire** | 1 set | 3× scope test loops/pins (Ch1, Ch2+, GND) + 20 AWG wire + solder | \$2.00 |
| **Subtotal — AliExpress / Local** | | | **\$23.00** |

---

## 3. Total Test Unit Cost Summary

| Category | Estimated Cost (USD) |
| :--- | :---: |
| Authorized Distributor Parts (Mouser / DigiKey) | **\$68.30** |
| Local / AliExpress Hardware & Perfboard | **\$23.00** |
| **Parts Total (before shipping)** | **~\$91.30** |
| Estimated Shipping (Mouser/DigiKey ~\$8–\$20, depending on country/free-ship threshold) | **\$0 – \$20.00** |
| **Estimated Grand Total (1 Test Unit)** | **~\$91 – \$111 USD** |

---

## 4. Two Ways to Cut Prototype Cost for the Test Unit
1. **Benchtop Power Supply for First Prototype (−\$46):** If your lab already has a dual ±12 V benchtop supply for testing, skip `PS1` (\$32.50), the 24 V brick (\$10), `L1/L2` (\$2.20), `F1/D3` (\$1.15), and `C8–C11` (\$2.25) on the first perfboard test → **amplifier-only test unit drops to ~\$43 in parts!**
2. **Budget Self-Contained PSU Alternative (−\$30):** Two isolated **12 V / 2 A wall-wart bricks** wired in series (+12 V / GND / −12 V, ~\$12 total) replace `PS1` (\$32.50) + 24 V brick (\$10) → **self-contained test unit drops to ~\$61 in parts.**
