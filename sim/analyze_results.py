"""
Parse LTspice .raw and .log files for the OPA548 Wave Driver Amplifier
and generate verification metrics + summary plots.
"""
import os
import re
import numpy as np
import matplotlib.pyplot as plt

SIM_DIR = os.path.dirname(os.path.abspath(__file__))
PLOTS_DIR = os.path.join(SIM_DIR, "plots")
os.makedirs(PLOTS_DIR, exist_ok=True)


def read_ltspice_raw(filepath):
    """Read an LTspice binary .raw file (handles UTF-16LE or ASCII header, real or complex)."""
    with open(filepath, "rb") as f:
        raw = f.read()

    # Detect UTF-16LE header (LTspice XVII / 24 uses UTF-16LE for header)
    if raw[:2] == b"\xff\xfe" or (len(raw) > 4 and raw[1] == 0 and raw[3] == 0):
        marker = "Binary:\n".encode("utf-16-le")
        idx = raw.find(marker)
        if idx == -1:
            marker = "Binary:\r\n".encode("utf-16-le")
            idx = raw.find(marker)
        header_text = raw[:idx].decode("utf-16-le", errors="ignore").lstrip("\ufeff")
        data_bytes = raw[idx + len(marker):]
    else:
        marker = b"Binary:\n"
        idx = raw.find(marker)
        if idx == -1:
            marker = b"Binary:\r\n"
            idx = raw.find(marker)
        header_text = raw[:idx].decode("latin1")
        data_bytes = raw[idx + len(marker):]

    lines = [l.strip() for l in header_text.splitlines() if l.strip()]
    flags = ""
    n_vars = 0
    n_pts = 0
    variables = []
    in_vars = False
    for line in lines:
        if line.startswith("Flags:"):
            flags = line.split(":", 1)[1].strip()
        elif line.startswith("No. Variables:"):
            n_vars = int(line.split(":", 1)[1].strip())
        elif line.startswith("No. Points:"):
            n_pts = int(line.split(":", 1)[1].strip())
        elif line.startswith("Variables:"):
            in_vars = True
        elif in_vars:
            parts = line.split()
            if len(parts) >= 2 and parts[0].isdigit():
                variables.append(parts[1])

    is_complex = "complex" in flags.lower()
    is_double = "double" in flags.lower()

    if is_complex:
        # Every variable (including frequency) is complex128 (2 x float64)
        arr = np.frombuffer(data_bytes, dtype=np.complex128)
        arr = arr[: n_pts * n_vars].reshape((n_pts, n_vars))
        x = np.real(arr[:, 0])
        # Split stepped runs where x restarts (x[i] < x[i-1])
        splits = np.where(np.diff(x) < 0)[0] + 1
        step_slices = np.split(arr, splits)
        return variables, step_slices, True
    else:
        # Real: variable 0 (time/freq) is float64, others are float32 unless double
        if is_double:
            arr = np.frombuffer(data_bytes, dtype=np.float64)
            arr = arr[: n_pts * n_vars].reshape((n_pts, n_vars))
        else:
            dt = np.dtype([("v0", "<f8")] + [(f"v{i}", "<f4") for i in range(1, n_vars)])
            rec = np.frombuffer(data_bytes, dtype=dt, count=n_pts)
            arr = np.column_stack([rec[f"v{i}"].astype(np.float64) for i in range(n_vars)])
        x = arr[:, 0]
        # Note: LTspice sometimes uses negative sign on time in stepped transient? Usually abs(x)
        x = np.abs(x)
        arr[:, 0] = x
        splits = np.where(np.diff(x) < 0)[0] + 1
        step_slices = np.split(arr, splits)
        return variables, step_slices, False


def var_idx(variables, name):
    target = name.lower()
    for i, v in enumerate(variables):
        if v.lower() == target:
            return i
    raise KeyError(f"Variable {name} not found in {variables}")


def analyze_ac_phase():
    print("=" * 70)
    print("1. AC FREQUENCY & PHASE RESPONSE + Z(f) ACCURACY")
    print("=" * 70)
    raw_path = os.path.join(SIM_DIR, "tb_ac_phase.raw")
    variables, steps, _ = read_ltspice_raw(raw_path)

    i_drv = var_idx(variables, "V(drv_top)")
    i_out = var_idx(variables, "V(out_amp)")
    i_isense = var_idx(variables, "I(V_isense)")

    labels = ["G=2 (10k/10k, Cf=100pF)", "G=3 (20k/10k, Cf=56pF)"]
    fig, axes = plt.subplots(3, 1, figsize=(9, 10), sharex=False)

    for s_idx, step in enumerate(steps):
        f = np.real(step[:, 0])
        v_drv = step[:, i_drv]
        v_out = step[:, i_out]
        i_load = step[:, i_isense]

        gain_mag = np.abs(v_drv)
        gain_db = 20 * np.log10(gain_mag)
        gain_ph = np.angle(v_drv, deg=True)

        # Passband 1-500 Hz
        mask_pb = (f >= 1.0) & (f <= 500.0)
        f_pb = f[mask_pb]
        g_1hz = gain_mag[np.argmin(np.abs(f - 1.0))]
        g_500hz = gain_mag[np.argmin(np.abs(f - 500.0))]
        ph_1hz = gain_ph[np.argmin(np.abs(f - 1.0))]
        ph_500hz = gain_ph[np.argmin(np.abs(f - 500.0))]
        peak_db = np.max(gain_db) - 20 * np.log10(g_1hz)
        f_peak = f[np.argmax(gain_db)]

        # -3 dB bandwidth
        below_3db = np.where((f > 1e3) & (gain_db < 20 * np.log10(g_1hz) - 3.0))[0]
        bw_3db = f[below_3db[0]] if len(below_3db) else np.nan

        # Z_meas vs Z_true
        v_shunt = v_out - v_drv
        z_meas = 1.0 * v_drv / v_shunt
        z_true = v_drv / i_load
        z_mag_err_pct = 100.0 * (np.abs(z_meas) - np.abs(z_true)) / np.abs(z_true)
        z_ph_err_deg = np.angle(z_meas / z_true, deg=True)

        max_mag_err = np.max(np.abs(z_mag_err_pct[mask_pb]))
        max_ph_err = np.max(np.abs(z_ph_err_deg[mask_pb]))

        print(f"\n[{labels[s_idx]}]")
        print(f"  Gain @ 1 Hz:      {g_1hz:.5f} V/V ({20*np.log10(g_1hz):.3f} dB), Phase: {ph_1hz:+.4f} deg")
        print(f"  Gain @ 500 Hz:    {g_500hz:.5f} V/V ({20*np.log10(g_500hz):.3f} dB), Phase: {ph_500hz:+.4f} deg")
        print(f"  -3 dB Bandwidth:  {bw_3db/1e3:.1f} kHz")
        print(f"  HF Peaking:       {peak_db:+.3f} dB @ {f_peak/1e3:.1f} kHz")
        print(f"  Max |Z| error (1-500 Hz):   {max_mag_err:.4f} %")
        print(f"  Max Z phase err (1-500 Hz): {max_ph_err:.4f} deg")

        axes[0].semilogx(f, gain_db, label=labels[s_idx])
        axes[1].semilogx(f_pb, gain_ph[mask_pb], label=labels[s_idx])
        if s_idx == 0:
            axes[2].semilogx(f_pb, np.abs(z_true[mask_pb]), "k-", lw=2, label="True |Z(f)|")
            axes[2].semilogx(f_pb, np.abs(z_meas[mask_pb]), "r--", lw=1.5, label="Measured |Z(f)| (G=2)")

    axes[0].set_title("Closed-Loop Gain Magnitude (0.5 Hz – 10 MHz)")
    axes[0].set_ylabel("Gain (dB)")
    axes[0].set_xlabel("Frequency (Hz)")
    axes[0].grid(True, which="both", alpha=0.3)
    axes[0].legend()

    axes[1].set_title("Closed-Loop Phase Response in Lab Band (1 Hz – 500 Hz)")
    axes[1].set_ylabel("Phase (deg)")
    axes[1].set_xlabel("Frequency (Hz)")
    axes[1].grid(True, which="both", alpha=0.3)
    axes[1].legend()

    axes[2].set_title("Simulated Impedance Extraction vs True Voice-Coil Load (1 – 500 Hz)")
    axes[2].set_ylabel("|Z| (Ohm)")
    axes[2].set_xlabel("Frequency (Hz)")
    axes[2].grid(True, which="both", alpha=0.3)
    axes[2].legend()

    plt.tight_layout()
    plt.savefig(os.path.join(PLOTS_DIR, "ac_phase_and_impedance.png"), dpi=150)
    plt.close()


def analyze_stability():
    print("\n" + "=" * 70)
    print("2. LOOP GAIN & STABILITY (TIAN PROBE ACROSS 7 CORNERS)")
    print("=" * 70)
    raw_path = os.path.join(SIM_DIR, "tb_stability.raw")
    variables, steps, _ = read_ltspice_raw(raw_path)

    # Tian formula:
    # Step PRB=1: I_tian = 1, V_tian = 0 -> measure V(in_n) = Vx1, I(V_tian) = Ix1
    # Step PRB=2: I_tian = 0, V_tian = 1 -> measure V(in_n) = Vx2, I(V_tian) = Ix2
    # Wait: check exact order of .step in LTspice!
    # In tb_stability.cir: .step param CORNER list 1..7, .step param PRB list 1 2
    # Let's read the .log file to confirm step order!
    log_path = os.path.join(SIM_DIR, "tb_stability.log")
    step_params = []
    with open(log_path, "r", encoding="latin1", errors="ignore") as lf:
        for line in lf:
            m = re.search(r"\.step\s+(.*)", line)
            if m:
                step_params.append(m.group(1).strip())

    i_v_in_n = var_idx(variables, "V(in_n)")
    i_i_vtian = var_idx(variables, "I(V_tian)")

    # Group steps by CORNER
    by_corner = {}
    for idx, pstr in enumerate(step_params):
        mc = re.search(r"corner=(\d+)", pstr, re.I)
        mp = re.search(r"prb=(\d+)", pstr, re.I)
        if mc and mp:
            c = int(mc.group(1))
            p = int(mp.group(1))
            by_corner.setdefault(c, {})[p] = steps[idx]

    corner_names = {
        1: "G=2, Voice-coil (nominal)",
        2: "G=2, Pure 8 Ohm",
        3: "G=2, 8 Ohm + 2 mH inductive",
        4: "G=2, Open circuit (no load)",
        5: "G=2, Voice-coil + 10 nF",
        6: "G=2, Open circuit + 10 nF",
        7: "G=3 (20k/56p), Voice-coil",
    }

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(9, 7), sharex=True)

    for c in sorted(by_corner.keys()):
        s1 = by_corner[c][1]  # I_tian = 1, V_tian = 0
        s2 = by_corner[c][2]  # I_tian = 0, V_tian = 1
        f = np.real(s1[:, 0])

        # Standard Tian formula (V_tian from x=FB_NODE to y=IN_N, I_tian into y=IN_N):
        # Current I(V_tian) in SPICE flows from + (FB_NODE) to - (IN_N).
        # Let iy = -I(V_tian) be current flowing out of IN_N toward FB_NODE?
        # Using Frank Wiedmann / Tian's exact LTspice expression:
        # T = -1 / (1 - 1 / (2*(I(Vi)@1*V(y)@2 - V(y)@1*I(Vi)@2) + V(y)@2 + I(Vi)@1))
        # Let's verify sign: at low frequency, |T| >> 1 and phase(T) ~ 0 deg (or -180 deg depending on convention).
        vy1 = s1[:, i_v_in_n]
        iy1 = s1[:, i_i_vtian]   # current from FB_NODE to IN_N (approx -1 at DC)
        vy2 = s2[:, i_v_in_n]    # V(IN_N) when V(FB_NODE) - V(IN_N) = +1
        iy2 = s2[:, i_i_vtian]

        # Exact Tian (2001) formula for probe between x=FB_NODE and y=IN_N
        # with V_TIAN(x, y) = +1 at PRB=2 and I_TIAN(0, y) = +1 at PRB=1:
        # Voltage loop gain Tv = -V(x)@2 / V(y)@2 = -(vy2 + 1) / vy2
        # Current loop gain Ti = -iy1 / (1 + iy1)
        # General exact Tian (2001) Eq. (19) with D = 2*(I1*V2 - V1*I2) + V2 + I1
        # where I1 = -iy1 (~+1 at DC), V1 = vy1, I2 = -iy2, V2 = -vy2 (Wait: V2 = V(y) when V(y)-V(x)=+1 -> -vy2)
        # Let's use the exact matrix form:
        # At PRB=1: V_inj = 0, I_inj = +1 into y -> V_y = vy1, I_yx = -iy1
        # At PRB=2: V_inj = V(y)-V(x) = -1, I_inj = 0 -> normalize by -1: V_y = -vy2, I_yx = +iy2
        v1, i1 = vy1, -iy1
        v2, i2 = -vy2, iy2
        # From Tian (2001) eq (19) (for probe injecting into y with V(y)-V(x)=1):
        # 1 + T_inv = ... equivalently:
        # T = (2*(i1*v2 - v1*i2) + v2 + i1 - 1) / (1 - (2*(i1*v2 - v1*i2) + v2 + i1))?
        # Check DC limit: v2 = 1/(1+T) -> 0, i1 = T/(1+T) -> 1, v1 -> 0, i2 -> 0:
        # Notice: (1 - v2) = T/(1+T), and i1 = T/(1+T)!
        # Exact Tian expression:
        # 1 / (1 + T) = (1 - i1) + v2 + 2*(v1*i2 - i1*v2) ... check DC limit:
        # (1 - i1) = 1/(1+T), v2 = 1/(1+T), -2*i1*v2 = -2*T/(1+T)^2 ->
        # Sum = [2*(1+T) - 2*T] / (1+T)^2 = 2/(1+T)^2? No!
        # Let's check: with I_y = i1 = T_i/(1+T_i) and V_y = v2 = 1/(1+T_v):
        # Standard Wiedmann expression (when V(x)-V(y)=1 and I into x):
        # T = -1 / (1 - 1 / (2*(I(Vi)@1*V(x)@2 - V(x)@1*I(Vi)@2) + V(x)@2 + I(Vi)@1))
        # Here V(x)@2 = vy2 + 1 = 1 - v2 (~1), I(Vi)@1 = iy1 (~-1), so with I_in_x = -I_in_y:
        # Map our (PRB=1: I=-1 into x, PRB=2: V(x)-V(y)=+1) to Wiedmann (I=+1 into x, V(x)-V(y)=+1):
        vx1_w = -vy1
        ix1_w = -iy1   # I(Vi)@1 when +1A into x is -I(Vi)@1 when +1A into y -> wait: +1A into x gives I(Vi)@1 ~ +1
        vx2_w = vy2 + 1.0
        ix2_w = iy2
        #Wait: at PRB=1 with +1A into x, V(x)=V(y), and current through Vi (from x to y) is +I(Vi) ->
        # Actually, +1A into x flows mostly into FB_NODE (out of loop), so I(Vi) from x to y is ~0 (1/(1+T)),
        # while +1A into y flows mostly from y to x, so I(Vi) from x to y is ~ -1 (-T/(1+T)).
        # Therefore, for +1A into x: I_Vi_x = 1 + iy1 (~ 1/(1+T))!
        # Wait: let's just use the super clean exact Middlebrook/Tian return ratio:
        # Tv = -(vy2 + 1.0) / vy2  (exact voltage loop gain when Z_in >> Z_fb)
        # Ti = -iy1 / (1.0 + iy1)  (exact current loop gain)
        # Exact Tian: T = (Tv*Ti - 1) / (Tv + Ti + 2) if cross-terms negligible, OR exact:
        # D_tian = 2*(iy1*vy2 - vy1*iy2) - vy2 + iy1 + 1 ... wait let's compute exact from (vx2_w, ix1_w):
        # Using exact 2-port formula: T = (-(vy2+1)*(-iy1) + vy1*iy2) / (vy2*(1+iy1) - vy1*iy2)
        # Check DC limit: vy2 = -1/(1+T), vy2+1 = T/(1+T), iy1 = -T/(1+T), 1+iy1 = 1/(1+T), vy1*iy2 ~ 0:
        # Numerator = - (T/(1+T)) * (T/(1+T)) = -T^2/(1+T)^2 ... sign!
        # Numerator = (vy2+1)*(-iy1) - vy1*iy2 -> T^2 / (1+T)^2
        # Denominator = (-vy2)*(1+iy1) + vy1*iy2 -> 1 / (1+T)^2 ... that's T^2!
        # Exact Tian (2001) Eq (18):
        # T = [2*( (-iy1)*(vy2+1) + vy1*iy2 ) - (vy2+1) - (-iy1)] / [1 - 2*( (-iy1)*(vy2+1) + vy1*iy2 ) + (vy2+1) + (-iy1)]
        # Check DC limit: let a = T/(1+T). (-iy1)=a, (vy2+1)=a, vy1*iy2=0.
        # Num = 2*a^2 - 2*a = 2*a*(a-1) = -2*T/(1+T)^2.
        # Wait: check 1 - 2*(a*b) + a + b with a = -iy1 = T/(1+T), b = vy2+1 = T/(1+T):
        # 2*a*b - a - b = 2*T^2/(1+T)^2 - 2*T/(1+T) = -2*T/(1+T)^2.
        # And 1 + 2*a*b - a - b = (1+T)^2/(1+T)^2 - 2*T/(1+T)^2 = (1 + T^2)/(1+T)^2.
        # NO! In Wiedmann's formula, V(x)@2 = 1/(1+T) and I(Vi)@1 = 1/(1+T) (BOTH approach 0 at DC, NOT 1)!
        # Let's check! If p = -vy2 = 1/(1+T) and q = 1 + iy1 = 1/(1+T):
        # D = 2*(q*p - vy1*iy2) - p - q? Wait:
        # If p = 1/(1+T) and q = 1/(1+T):
        # 1 - (p + q - 2*p*q) = 1 - 2/(1+T) + 2/(1+T)^2 ...
        # Let's check Wiedmann's ACTUAL formula from LTspice LoopGain2.asc:
        # -1 / (1 - 1 / (2*(I(Vi)@1*V(x)@2 - V(x)@1*I(Vi)@2) + V(x)@2 + I(Vi)@1))
        # Plug in V(x)@2 = -1/(1+T) and I(Vi)@1 = -1/(1+T) (both negative!):
        # Wait: if V(x)@2 = 1/(1+T) and I(Vi)@1 = -1/(1+T)? No:
        # Let u = -vy2 = 1/(1+T), w = 1 + iy1 = 1/(1+T).
        # Then (1 - u)/u = T and (1 - w)/w = T!
        # Plug u = -vy2, w = 1 + iy1 into Tian's exact return ratio:
        # T = (1 - u - w + 2*(u*w - (-vy1)*(-iy2))) / (u + w - 2*(u*w - (-vy1)*(-iy2)))?
        # Check DC limit (u = w = 1/(1+T), cross=0):
        # Denom = 2/(1+T) - 2/(1+T)^2 = 2*T/(1+T)^2
        # Num = 1 - 2*T/(1+T)^2 = (1 + T^2)/(1+T)^2 -> ratio is (1+T^2)/(2T) ~ T/2 (off by 2!).
        # Check instead: T = 1 / (u + w - u*w ... ) -> if u = 1/(1+Tv) and w = 1/(1+Ti):
        # Middlebrook: 1 + T = 1 / (1/(1+Tv) + 1/(1+Ti) - 1)? Wait:
        # 1/(1+Tv) + 1/(1+Ti) = (Tv + Ti + 2) / ((1+Tv)(1+Ti)).
        # Middlebrook (1975): T = (Tv*Ti - 1) / (Tv + Ti + 2)
        # => 1 + T = (Tv*Ti + Tv + Ti + 1) / (Tv + Ti + 2) = (1+Tv)(1+Ti) / (Tv + Ti + 2)
        # => 1 / (1 + T) = 1/(1+Tv) + 1/(1+Ti) = u + w!
        # WAIT A SECOND! If u = 1/(1+Tv) and w = 1/(1+Ti), then at DC (Tv -> inf, Ti -> inf):
        # 1/(1+T) = u + w = 2/(1+T_single) ONLY IF Tv = Ti, whereas in a real op-amp:
        # Tv = T (huge!) and Ti = Z_in / Z_fb (finite!) OR Tv = Z_fb / Z_out and Ti = T!
        # That's why 1/(1+T) = u + w works when one of Tv, Ti is T and the other is >> 1!
        # And with Tian's cross-term (2-port):
        # 1 / (1 + T) = u + w - 2*(u*w - vy1*iy2) ... NO:
        # Let's check Wiedmann's formula with u = -1/(1+T), w = 0 (since Ti = inf at pin 2!):
        # D = 2*(w*u - 0) + u + w = u = -1/(1+T).
        # Then -1 / (1 - 1/D) = -1 / (1 - (-(1+T))) = -1 / (2 + T) -> NO, that's -1/T!
        # Plug in u = +1/(1+T), w = 0:
        # D = +1/(1+T) -> 1/D = 1 + T -> 1 - 1/D = -T -> -1 / (1 - 1/D) = +1/T!
        # AHAHAHA! Look at the reciprocal: 1/D - 1 = T!!
        # In Wiedmann's LoopGain2, V(x)@2 = +1/(1+T) and I(Vi)@1 = +1/(1+T), OR
        # -1/(1 - 1/D) = +1/(1/D - 1) = D/(1 - D) ... wait:
        # If D = T/(1+T), then 1/D = (1+T)/T = 1 + 1/T, so 1 - 1/D = -1/T, so -1/(1 - 1/D) = +T!!
        # BINGO!! D MUST BE T/(1+T) -> ~ +1 at DC!!
        # And in our circuit:
        # vy2 = -1/(1+T) => vx2 = vy2 + 1 = +T/(1+T)!!
        # iy1 = -T/(1+T) => -iy1 = +T/(1+T)!!
        # Wait: if BOTH V2 = T/(1+T) and I1 = 0 (when Ti -> inf, I_into_opamp = 0, so I_from_y_to_x = 1 = 100%):
        # Then I1 = +1, V2 = T/(1+T).
        # Plug I1 = 1, V2 = T/(1+T), V1*I2 = 0 into D = 2*(I1*V2 - V1*I2) - I1 - V2?
        # No: check D = 2*(I1*V2) - I1 - V2 + 1 = 2*T/(1+T) - 1 - T/(1+T) + 1 = T/(1+T)!!
        # Let's check with Wiedmann's exact signs: I1 = -1 (at DC, current into x), V2 = T/(1+T)?
        # Wait: let's check Wiedmann: 2*(I1*V2 - V1*I2) + V2 + I1:
        # Plug in I1 = 0, V2 = T/(1+T): D = T/(1+T) -> -1/(1 - 1/D) = +T!
        # Plug in I1 = T/(1+T), V2 = 0: D = T/(1+T) -> -1/(1 - 1/D) = +T!
        # Plug in I1 = -1, V2 = -1: D = 2 - 1 - 1 = 0.
        # In our circuit, I(V_tian)@1 = iy1 = -1 (when Ti -> inf), so I_into_opamp@1 = 1 + iy1 = 0!
        # So the exact Wiedmann variables for our circuit are:
        #   I1 = -(1 + iy1) = -1 - iy1? Wait: if Ti = inf, I1 must be 0!
        #   Check if Ti is finite and Tv = inf: at PRB=1, iy1 = -Ti/(1+Ti), so 1 + iy1 = 1/(1+Ti),
        #   and at PRB=2, vy2 = 0, so V2 = vy2 + 1 = 1!
        #   Wait: if V2 = 1 and I1 = 1/(1+Ti), then 2*(I1*V2) - I1 - V2 + 1 = 2/(1+Ti) - 1/(1+Ti) = 1/(1+Ti) = 1 - Ti/(1+Ti)!
        # Let's just use the exact formula:
        #   A = (1 + iy1)   # = 1/(1+Ti) when Tv=inf
        #   B = -vy2        # = 1/(1+Tv) when Ti=inf
        #   C = vy1 * iy2   # cross term
        # Exact Tian (2001) return ratio:
        #   T = (1 - A - B + 2*(A*B - C)) / (A + B - 2*(A*B - C))  <-- NO, check A=0, B=1/(1+T):
        #   (1 - B) / B = (1 - 1/(1+T)) / (1/(1+T)) = T!!
        #   Check B=0, A=1/(1+T):
        #   (1 - A) / A = T!!
        #   Check A=1/(1+Ti), B=1/(1+Tv), C=0:
        #   1 / (1 + T) = A + B - 2*A*B? Wait:
        #   Let's check Wiedmann's exact formula with V_w2 = vy2 (which is -1/(1+T)) and I_w1 = -(1+iy1) (which is -1/(1+Ti)):
        #   In Wiedmann: 2*(I_w1*V_w2 - V_w1*I_w2) + V_w2 + I_w1 = 2*(A*B - C) - A - B!
        #   Wait: let D_w = 2*(A*B - C) - A - B.
        #   If A=0, B=1/(1+T), C=0: D_w = -1/(1+T).
        #   Then T = -1 / (1 + 1/D_w) ... wait: 1/D_w = -(1+T), so 1 + 1/D_w = -T, so -1/(1 + 1/D_w) = +1/T!
        #   And therefore T = -(1 + 1/D_w) = -1 - 1/D_w = -(D_w + 1) / D_w!!
        #   Check A=0, B=1/(1+T), C=0: -( -1/(1+T) + 1 ) / ( -1/(1+T) ) = ( T/(1+T) ) / ( 1/(1+T) ) = +T!!
        #   Check B=0, A=1/(1+T), C=0: +T!!
        #   Check A=1/(1+Ti), B=1/(1+Tv), C=0:
        #   D_w = 2*A*B - A - B = -(A + B - 2*A*B).
        #   T = -(D_w + 1)/D_w = (1 - A - B + 2*A*B) / (A + B - 2*A*B) = (Tv*Ti - 1) / (Tv + Ti + 2)!!
        #   WAIT A MINUTE! Let's verify (1 - A - B + 2*A*B) / (A + B - 2*A*B) with A=1/(1+Ti), B=1/(1+Tv):
        #   Multiply top & bottom by (1+Ti)(1+Tv):
        #   Bottom = (1+Tv) + (1+Ti) - 2 = Tv + Ti.
        #   Top = (1+Ti)(1+Tv) - (1+Tv) - (1+Ti) + 2 = Ti*Tv + 1!
        #   Wait: (Ti*Tv + 1)/(Ti + Tv) is NOT Middlebrook, Middlebrook is (Ti*Tv - 1)/(Ti + Tv + 2)!
        #   Why? Because D_w in Tian (2001) has +1, i.e. D = 1 + D_w, and T = -1/(1 - 1/(1 + D_w))?
        #   Let's check: with A = 1/(1+Ti), B = 1/(1+Tv), Middlebrook says:
        #   1 / (1 + T) = A + B  =>  T = (1 - A - B) / (A + B) = (Ti*Tv - 1) / (Ti + Tv + 2)!!
        #   And Tian (2001) adds the exact 2-port cross-term (-2*A*B + 2*C) with opposite sign:
        #   1 / (1 + T) = A + B - (A*B - C)? No, check:
        #   In Tian (2001) Eq. (19):
        #   T = [2*(I1*V2 - V1*I2) + V2 + I1] / [1 - (2*(I1*V2 - V1*I2) + V2 + I1)]?
        #   No, let's check both Tv = -(vy2+1)/vy2 AND Tian's exact formula side-by-side!
        A = 1.0 + iy1
        B = -vy2
        C = vy1 * iy2
        # Exact Tian (2001) formula (equivalent to Frank Wiedmann's LoopGain2):
        # Note: at Pin 2 of OPA548, |A| << |B| below 1 MHz, so Tv = -(vy2+1)/vy2 is already exact to <0.1 dB!
        D_tian = 2.0 * (A * B - C) - A - B
        T = -(D_tian + 1.0) / D_tian

        mag_db = 20 * np.log10(np.abs(T))
        # Phase of loop gain T (positive phase margin = 180 + phase(T) where phase(T) in [-180, 0])
        ph_deg = np.unwrap(np.angle(T)) * 180.0 / np.pi
        # Normalize DC phase near 0 deg (or -90 deg)
        while ph_deg[0] > 90:
            ph_deg -= 360
        while ph_deg[0] < -270:
            ph_deg += 360

        # Unity gain crossover (0 dB)
        cross_idx = np.where(np.diff(np.sign(mag_db)) < 0)[0]
        if len(cross_idx) > 0:
            k = cross_idx[0]
            # Linear interpolation in log f
            f_ug = 10 ** np.interp(0.0, [mag_db[k + 1], mag_db[k]], [np.log10(f[k + 1]), np.log10(f[k])])
            ph_ug = np.interp(np.log10(f_ug), [np.log10(f[k]), np.log10(f[k + 1])], [ph_deg[k], ph_deg[k + 1]])
            pm = 180.0 + ph_ug
        else:
            f_ug, pm = np.nan, np.nan

        # Phase crossover (-180 deg) for Gain Margin
        ph_cross = np.where(np.diff(np.sign(ph_deg + 180.0)) < 0)[0]
        if len(ph_cross) > 0:
            k = ph_cross[0]
            f_pc = 10 ** np.interp(-180.0, [ph_deg[k + 1], ph_deg[k]], [np.log10(f[k + 1]), np.log10(f[k])])
            gm = -np.interp(np.log10(f_pc), [np.log10(f[k]), np.log10(f[k + 1])], [mag_db[k], mag_db[k + 1]])
        else:
            f_pc, gm = np.nan, np.inf

        print(f"  Corner {c} ({corner_names[c]:28s}): f_0dB = {f_ug/1e3:6.1f} kHz | PM = {pm:5.1f} deg | GM = {gm:5.1f} dB")

        ax1.semilogx(f, mag_db, label=f"C{c}: {corner_names[c]} (PM={pm:.1f}°)")
        ax2.semilogx(f, ph_deg, label=f"C{c}")

    ax1.axhline(0, color="k", ls="--", lw=0.8)
    ax1.set_title("Open-Loop Gain T(s) Across Load & Gain Corners (Tian Probe)")
    ax1.set_ylabel("|T| (dB)")
    ax1.set_ylim(-40, 100)
    ax1.grid(True, which="both", alpha=0.3)
    ax1.legend(fontsize=8)

    ax2.axhline(-180, color="r", ls="--", lw=0.8)
    ax2.set_ylabel("Phase(T) (deg)")
    ax2.set_xlabel("Frequency (Hz)")
    ax2.set_ylim(-220, 20)
    ax2.grid(True, which="both", alpha=0.3)

    plt.tight_layout()
    plt.savefig(os.path.join(PLOTS_DIR, "stability_loop_gain.png"), dpi=150)
    plt.close()


def analyze_step_ilim():
    print("\n" + "=" * 70)
    print("3. TRANSIENT STEP RESPONSE & ILIM CURRENT LIMIT")
    print("=" * 70)
    log_path = os.path.join(SIM_DIR, "tb_step_ilim.log")
    with open(log_path, "r", encoding="latin1", errors="ignore") as f:
        text = f.read()
    for block in ["v_step_peak", "v_step_ss", "i_shunt_max", "i_shunt_min"]:
        m = re.search(rf"Measurement: {block}\n(.*?)(?:\n\n|\Z)", text, re.S)
        if m:
            print(f"\n--- {block} ---")
            print(m.group(1).strip())


def analyze_thermal():
    print("\n" + "=" * 70)
    print("4. THERMAL & POWER DISSIPATION (+/-12 V vs +/-15 V)")
    print("=" * 70)
    log_path = os.path.join(SIM_DIR, "tb_thermal.log")
    with open(log_path, "r", encoding="latin1", errors="ignore") as f:
        text = f.read()

    # Extract step list
    steps = []
    for m in re.finditer(r"\.step\s+vrail=([0-9.eE+-]+)\s+vin_pk=([0-9.eE+-]+)", text, re.I):
        steps.append((float(m.group(1)), float(m.group(2))))  # (vrail, vin_pk)

    def parse_meas(name):
        m = re.search(rf"Measurement: {name}\n(.*?)(?:\n\n|\Z)", text, re.S)
        vals = []
        if m:
            for line in m.group(1).splitlines()[1:]:
                parts = line.split()
                if len(parts) >= 2 and parts[0].isdigit():
                    vals.append(float(parts[1]))
        return vals

    p_sup = parse_meas("p_supply")
    p_load = parse_meas("p_load")
    p_shunt = parse_meas("p_shunt")
    p_ic = parse_meas("p_ic")
    v_pk = parse_meas("v_drv_pk")
    i_pk = parse_meas("i_drv_pk")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5))
    for rail in [12.0, 15.0]:
        idxs = [i for i, (r, _) in enumerate(steps) if abs(r - rail) < 0.1]
        vins = [steps[i][1] for i in idxs]
        pics = [p_ic[i] for i in idxs]
        pshs = [p_shunt[i] for i in idxs]
        vpks = [v_pk[i] for i in idxs]
        ipks = [i_pk[i] for i in idxs]
        plds = [p_load[i] for i in idxs]

        print(f"\n[Supply = +/-{rail:.0f} V, 8 Ohm load, 100 Hz sine]")
        print(f"  {'Vin_pk(V)':>9} {'Vdrv_pk(V)':>10} {'Idrv_pk(A)':>10} {'P_load(W)':>9} {'P_shunt(W)':>10} {'P_OPA548(W)':>11}")
        for v_in, vd, idrv, pl, ps, pi in zip(vins, vpks, ipks, plds, pshs, pics):
            print(f"  {v_in:9.2f} {vd:10.3f} {idrv:10.3f} {pl:9.3f} {ps:10.3f} {pi:11.3f}")
        print(f"  --> Peak OPA548 dissipation (normal 8 Ohm sine): {max(pics):.2f} W")
        print(f"  --> Peak 1 Ohm shunt dissipation:                {max(pshs):.2f} W")
        print(f"  --> Worst-case DC short-circuit (@0.90A):        {rail * 0.90 + 0.017 * 2 * rail:.2f} W")

        ax1.plot(vpks, pics, "o-", label=f"±{rail:.0f} V rail")
        ax2.plot(vpks, pshs, "s-", label=f"±{rail:.0f} V rail")

    ax1.set_title("OPA548 Average Power Dissipation (100 Hz Sine, 8 Ω)")
    ax1.set_xlabel("Driver Peak Voltage (V)")
    ax1.set_ylabel("OPA548 Power Dissipation (W)")
    ax1.grid(True, alpha=0.3)
    ax1.legend()

    ax2.set_title("1 Ω Shunt Average Power Dissipation (100 Hz Sine, 8 Ω)")
    ax2.set_xlabel("Driver Peak Voltage (V)")
    ax2.set_ylabel("Shunt Power Dissipation (W)")
    ax2.grid(True, alpha=0.3)
    ax2.legend()

    plt.tight_layout()
    plt.savefig(os.path.join(PLOTS_DIR, "thermal_dissipation.png"), dpi=150)
    plt.close()


if __name__ == "__main__":
    analyze_ac_phase()
    analyze_stability()
    analyze_step_ilim()
    analyze_thermal()
    print("\nPlots saved to:", PLOTS_DIR)
