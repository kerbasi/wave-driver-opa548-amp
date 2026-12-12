# Bill of Materials — Mechanical Wave Driver Amplifier (OPA548T) + Isolated ±12 V PSU

## Authorized Distributor Parts (Mouser / DigiKey)
| Designator | Qty | Value | Description | Suggested MPN | Notes |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **U1** | 1 | `OPA548T` | TI Power Op-Amp, 7-pin TO-220 staggered (tab = V-) | `OPA548T` | Verify staggered lead-form OPA548T (not straight OPA548T-1) |
| **PS1** | 1 | `TEN 30-2422` | Isolated DC-DC Converter, 18-36V in -> +/-12V @ +/-1.25A (30W) | `TEN 30-2422 (or CUI PQA30-D24-D12-D / Cincon EC5BE24-12D)` | Industry-standard 2"x1" dual +/-12V footprint (RECOM RP30-2412DE also fits) |
| **R7** | 1 | `1.0 Ω 5W 1%` | High-side current-sense shunt, non-inductive | `LVR051R000FE73 (or Ohmite WNP5R1R0FET)` | Must be non-inductive, 1% tolerance, 3-5 W |
| **R6** | 1 | `10 Ω 1W 5%` | Zobel network resistor, metal oxide non-inductive | `FMP100JR-52-10R` | Placed BEFORE 1 Ohm shunt |
| **R2, R3, R4** | 3 | `10.0 kΩ 1%` | Input series & G=2 feedback resistors, 1/4 W metal film | `MFR-25FBF52-10K` | Swap R4 to 20.0k (+ C2=56pF) if G=3 needed |
| **R1** | 1 | `47.0 kΩ 1%` | BNC input pull-down resistor, 1/4 W metal film | `MFR-25FBF52-47K` | Prevents floating input when BNC unplugged |
| **R5** | 1 | `75.0 kΩ 1%` | ILIM programming resistor (Pin 3 to Pin 4 V-) | `MFR-25FBF52-75K` | Sets I_LIM ~ 0.84 A nom (<0.95 A max) to protect 1 A fuse |
| **R8** | 1 | `2.2 kΩ 1%` | Power-Good LED current-limit resistor, 1/4 W | `MFR-25FBF52-2K2` | ~4.5 mA LED current on +12 V |
| **L1, L2** | 2 | `10 µH 2A` | LC output pi-filter power inductors (low DCR < 50 mΩ) | `RLB1014-100ML (or Fastron 07P-100M)` | Attenuates DC-DC switching ripple by >45 dB |
| **F1** | 1 | `2A PTC` | Resettable PTC polyfuse, 30-60 V, 1.85-2.5 A hold | `MF-R185 (or MF-R250)` | Input overcurrent protection on 24 V rail |
| **D3** | 1 | `1N5822` | Reverse-polarity protection Schottky diode (40 V, 3 A) | `1N5822RLG` | Protects DC-DC module from reversed 24 V barrel plug |
| **D1, D2** | 2 | `1N5819` | Output-to-rail Schottky clamp diodes (40 V, 1 A) | `1N5819RLG` | Protects OPA548 output from voice-coil inductive kickback |
| **D4** | 1 | `Green LED` | 3 mm Green Power-Good indicator LED | `WP710A10GD` | +12 V rail active indicator |
| **C1, C2** | 2 | `100 pF 50V C0G` | Input HF filter (C1) & nested HF feedback (C2), C0G/NP0 | `FG18C0G1H101JNT06` | Use C0G/NP0 dielectric for stability |
| **C3, C4, C5, C11** | 4 | `100 nF 50V X7R` | Zobel (C3), local V+/V- (C4, C5) & 24V input (C11) ceramic caps | `FG28X7R1H104KNT06` | Place C4/C5 right at U1 Pins 4 & 5 |
| **C8, C9, C10** | 3 | `100 µF 35V` | DC-DC input (C10) & pre-LC filter (C8, C9) low-ESR electrolytics | `EEU-FR1V101` | Note C9 polarity: (+) to GND, (-) to VN_RAW! |
| **C6, C7** | 2 | `470 µF 35V` | Post-LC bulk V+/V- electrolytic decoupling, 105°C low-ESR | `EEU-FR1V471` | Note C7 polarity: (+) to GND, (-) to -12V! |
| **J1** | 1 | `BNC_IN` | Right-angle PCB-mount 50 Ω BNC jack | `1478035-1 (or 5227161-1)` | Connects oscilloscope waveform generator |
| **J2** | 1 | `24V_DC_IN` | PCB-mount 5.5 × 2.1 mm DC power barrel jack (center +) | `PJ-102AH` | Accepts standard 24 V DC / 2 A wall brick |
| **TP1, TP2, TP3** | 3 | `Scope Test Points` | Miniature PCB scope probe loops (CH1_VDRV, CH2_VOUT, GND) | `5000 (Red) / 5001 (Black)` | Easy hookup for Ch1 & Ch2 differential probe |
| **PSU_EXT** | 1 | `24 V DC / 2 A Brick` | External UL/CE-listed 24 V DC 2 A wall/desktop power adapter (5.5×2.1 mm center +) | `GST40A24-P1J (or GST60A24)` | Zero exposed mains inside lab enclosure |

## Mechanical / Enclosure / Local or AliExpress Parts
| Designator | Qty | Value | Description | Suggested Spec | Notes |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **J3** | 1 | `DRV_OUT` | 2-pin 5.08 mm pitch screw terminal (DRV+ / GND) | `1715721 (or generic KF301-2P)` | Wires to panel-mount 4 mm banana jacks |
| **MECH1** | 1 | `TO-220 Heatsink` | Extruded aluminum TO-220 heatsink, <= 5 °C/W | `529802B02500G (or >=40x30x25mm)` | Keeps T_J ~ 54°C normal at +/-12V |
| **MECH2** | 1 | `TO-220 Isolation Kit` | Sil-Pad / Mica insulator + M3 nylon shoulder washer + M3 screw | `SP400-0.007-00-54 + M3 bushing` | MANDATORY! OPA548T tab is internally connected to V-! |
| **MECH3** | 2 | `Banana Jacks (Pair)` | Panel-mount 4 mm insulated binding posts (Red & Black) | `4 mm Binding Post Pair` | For Arbor Scientific P7-1000 wave driver leads |
| **MECH4** | 1 | `Enclosure + Standoffs` | Project enclosure + 4x M3 brass standoffs/screws | `150x95x50mm (approx)` | Ensure airflow around heatsink |
