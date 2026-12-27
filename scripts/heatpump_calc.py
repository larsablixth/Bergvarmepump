"""Independent check of the heat pump sizing. Prints every number quoted in
docs/calculation-check.md.   pip install CoolProp   then   python heatpump_calc.py

Sources: SCI APB42FAAMT datasheet (two rating points at 60 rps, +-5 %), Danfoss
H62L-CZ and H39L-EZU datasheets (plate area, hold-up), propane from CoolProp.
Lines marked GUESS are not from a datasheet.
"""
from math import exp, log, pi, sqrt

from CoolProp.CoolProp import PropsSI

R = "Propane"
K = 273.15
SWEPT = 42e-6                     # m3/rev
DRIVE = 0.97                      # drive efficiency, GUESS
SHELL = (0.0, 0.15)               # share of shaft input lost through the shell, GUESS
A_COND = 28 * 0.062               # m2, H62L-CZ-30: (N-2) plates of 62/1000 m2
A_EVAP = 34 * 0.039               # m2, H39L-EZU-36
V_COND = 0.041 * (30 - 2) / 2     # L, refrigerant side
V_EVAP = 0.0274 * (36 - 2) / 2 + 0.012


def prop(out, *args):
    return PropsSI(out, *args, R)


def psat(t):
    return prop("P", "T", t + K, "Q", 1)


def tsat(p):
    return prop("T", "P", p, "Q", 1) - K


def states(te, tc, sh=5.0, sc=3.0):
    pe, pc = psat(te), psat(tc)
    t1 = te + K + sh
    h1, d1, s1 = (prop(x, "P", pe, "T", t1) for x in "HDS")
    h2s = prop("H", "P", pc, "S", s1)
    h3 = prop("H", "P", pc, "T", tc + K - sc)
    return pe, pc, h1, d1, h2s, h3


def calibrate():
    """Volumetric and overall efficiency at SCI's two rating points."""
    pe, pc, h1, d1, h2s, h3 = states(7.2, 54.4, 11.1, 8.3)
    m = 7900 / (h1 - h3)
    a = (pc / pe, m / (d1 * SWEPT * 60), m * (h2s - h1) / 2260)
    pe, pc, h1, d1, h2s, h3 = states(-7, 50, 5, 4)
    vals = []
    for loss in SHELL:            # heat out = refrigerant heat; shell loss unknown
        m = (6200 - (1 - loss) * 2200) / (h1 - h3)
        vals.append((m / (d1 * SWEPT * 60), m * (h2s - h1) / 2200))
    return a, (pc / pe, *(sum(v) / 2 for v in zip(*vals)))


CAL = calibrate()


def eff(pr, rps, hold=False):
    """hold=True keeps the last measured efficiency above pressure ratio 4.5 (optimistic);
    otherwise the measured fall continues in a straight line (pessimistic)."""
    (r1, v1, e1), (r2, v2, e2) = CAL
    f = max((pr - r1) / (r2 - r1), -0.3)      # straight line, extrapolated above 4.5
    vol = v1 + f * (v2 - v1)
    eta = e1 + (min(f, 1) if hold else f) * (e2 - e1)
    k = 1 - 0.15 * max(0, 30 - rps) / 15 - 0.07 * max(0, rps - 90) / 30   # GUESS
    return max(vol, 0.55), max(eta, 0.38) * k


def run(te, tc, rps, sh=5.0, sc=3.0, hold=False):
    pe, pc, h1, d1, h2s, h3 = states(te, tc, sh, sc)
    vol, eta = eff(pc / pe, rps, hold)
    m = vol * d1 * SWEPT * rps
    shaft = m * (h2s - h1) / eta
    heat = [m * (h1 - h3) + (1 - s) * shaft for s in SHELL]
    t2 = [prop("T", "P", pc, "H", h1 + (1 - s) * shaft / m) - K for s in SHELL]
    q = sum(heat) / 2
    return dict(m=m, qe=m * (h1 - h3), p=shaft / DRIVE, q=q, cop=q / (shaft / DRIVE),
                t2=t2, pr=pc / pe, eta=eta, vol=vol, d1=d1, pe=pe, pc=pc, rps=rps)


def speed_for(te, tc, q):
    lo, hi = 10, 160
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if run(te, tc, mid)["q"] < q else (lo, mid)
    return lo


def dp_pipe(m, rho, mu, d):
    v = m / (rho * pi * d * d / 4)
    re = rho * v * d / mu
    return v, 0.316 / re**0.25 / d * rho * v * v / 2


def compressor():
    print("CALIBRATION (pressure ratio, volumetric, overall):",
          [tuple(round(x, 3) for x in c) for c in CAL])
    print("\nCOMPRESSOR AT 8 kW HEAT")
    for name, te, tc in [("B2/W35", -4, 37), ("B0/W35", -6, 37), ("B-3/W35", -9, 37),
                         ("B-5/W35", -11, 37), ("B0/W45", -6, 47), ("B-3/W45", -9, 47),
                         ("B-5/W45", -11, 47), ("B0/W55", -6, 57), ("cond 60", -6, 60),
                         ("cond 63", -6, 63), ("cond 65", -6, 65), ("cond 68", -6, 68),
                         ("B-5 cond 60", -11, 60), ("B-5 cond 63", -11, 63)]:
        r = run(te, tc, speed_for(te, tc, 8000))
        print(f"{name:12} {r['rps']:4.0f} rps {r['m']*1e3:5.1f} g/s evap {r['qe']/1e3:.1f} kW "
              f"el {r['p']/1e3:.2f} kW COP {r['cop']:.2f} T2 {r['t2'][1]:.0f}-{r['t2'][0]:.0f} "
              f"PR {r['pr']:.1f} q20 {run(te, tc, 20)['q']/1e3:.1f} q15 {run(te, tc, 15)['q']/1e3:.2f}")


def exchangers():
    print(f"\nEXCHANGERS cond {A_COND:.2f} m2 {V_COND:.2f} L, evap {A_EVAP:.2f} m2 {V_EVAP:.2f} L")
    for te, tc, bi, bo, wi, wo in [(-6, 37, 0, -3, 30, 35), (-4.5, 36, 0, -3, 30, 35)]:
        r = run(te, tc, speed_for(te, tc, 8000))
        lm = (bi - bo) / log((bi - te) / (bo - te))
        print(f" evap {te}: needed U {r['qe']/lm/A_EVAP:.0f} W/m2K, highest superheat {bi-te} K")
        h2 = prop("H", "P", r["pc"], "T", sum(r["t2"]) / 2 + K)
        hv = prop("H", "P", r["pc"], "Q", 1)
        ql = r["m"] * (hv - prop("H", "P", r["pc"], "Q", 0))
        qd = r["m"] * (h2 - hv)
        c = r["q"] / (wo - wi)
        t_dew = wo - qd / c
        t_bub = t_dew - ql / c
        lm = (t_dew - t_bub) / log((tc - t_bub) / (tc - t_dew))
        print(f" cond {tc}: pinch at dew point {tc-t_dew:.1f} K, U {ql/lm/(0.8*A_COND):.0f} "
              f"with 80 % of the plates condensing")


def hot_water():
    print("\nHOT WATER, brine 0 C. Efficiency band: held flat .. falling on")
    for tc in (55, 57, 60, 63, 65, 68):
        for rps in (30, 70):
            o, w = run(-6, tc, rps, hold=True), run(-6, tc, rps)
            print(f" cond {tc} {rps} rps: {o['q']/1e3:.1f} kW, COP {w['cop']:.1f}-{o['cop']:.1f}, "
                  f"el {o['p']/1e3:.1f}-{w['p']/1e3:.1f} kW, discharge {o['t2'][1]:.0f}-{w['t2'][0]:.0f} C")
    c = 1400 / 3600 * 985 / 1000 * 4180                      # W/K at 1.4 m3/h
    print(" Tank temperature (at the coil) reached at that condensing temperature")
    for tc in (60, 63, 65):
        for area in (1.5, 2.0, 3.0):
            line = []
            for rps in (20, 30, 50, 70):
                q = run(-6, tc, rps, hold=True)["q"]
                # water leaves the condenser 1-2 K below condensing; coil U 500-700 W/m2K, GUESS
                t = [tc - 1 - q / 8000 - q / ((1 - exp(-area * u / c)) * c) for u in (500, 700)]
                line.append(f"{rps} rps {q/1e3:.1f} kW {t[0]:.0f}-{t[1]:.0f} C")
            print(f"  cond {tc} coil {area} m2: " + ", ".join(line))


def pipes():
    print("\nSUCTION, riser minimum = 0.85 sqrt(g D (900-rho)/rho)")
    for te, tc, rps in [(-6, 57, 15), (-6, 37, 15), (-11, 37, 20), (-11, 37, 15), (-6, 37, 66), (-4, 37, 90)]:
        r = run(te, tc, rps)
        mu = prop("V", "P", r["pe"], "T", te + 5 + K)
        out = []
        for n, d in (("1/2", 11.1e-3), ("5/8", 13.875e-3), ("3/4", 17.05e-3)):
            v, dp = dp_pipe(r["m"], r["d1"], mu, d)
            k = te - tsat(r["pe"] - dp)
            out.append(f"{n} {v:.1f} m/s (min {0.85*sqrt(9.81*d*(900-r['d1'])/r['d1']):.1f}) {dp/1e3:.2f} kPa/m {k:.2f} K/m")
        print(f" {te}/{tc} {rps} rps {r['m']*1e3:.1f} g/s: " + "; ".join(out))
    print("DISCHARGE 3/8 and LIQUID 5/16, 1/4")
    for te, tc, rps in [(-6, 57, 15), (-6, 37, 66), (-6, 63, 83)]:
        r = run(te, tc, rps)
        t2 = sum(r["t2"]) / 2 + K
        d2, mu = prop("D", "P", r["pc"], "T", t2), prop("V", "P", r["pc"], "T", t2)
        v, dp = dp_pipe(r["m"], d2, mu, 7.925e-3)
        vm = 0.85 * sqrt(9.81 * 7.925e-3 * (900 - d2) / d2)
        dl, ml = (prop(x, "P", r["pc"], "T", tc - 3 + K) for x in "DV")
        a, b = dp_pipe(r["m"], dl, ml, 6.34e-3), dp_pipe(r["m"], dl, ml, 4.75e-3)
        print(f" {te}/{tc} {rps}: discharge {v:.1f} m/s (min {vm:.1f}) {dp/1e3:.1f} kPa/m "
              f"{tc-tsat(r['pc']-dp):.2f} K/m | liquid 5/16 {a[0]:.2f} m/s {a[1]/1e3:.1f} kPa/m, "
              f"1/4 {b[0]:.2f} m/s {b[1]/1e3:.1f} kPa/m, {dl:.0f} kg/m3")


def valve():
    print("\nEXPANSION VALVE DPF 2.0C, catalogue 14.9 kW R290 at 5/38 C, 5 K/5 K")
    def cap(te, tc, sc):
        pe, pc, h1, _, _, h3 = states(te, tc, 5, sc)
        return sqrt(prop("D", "P", pc, "T", tc - sc + K) * (pc - pe)) * (h1 - h3)
    ref = cap(5, 38, 5)
    for te, tc, rps in [(-4, 37, 61), (-6, 37, 66), (-11, 37, 79), (-4, 30, 60), (-4, 37, 90), (-6, 57, 78), (-6, 63, 80), (-6, 37, 15)]:
        c, q = 14.9 * cap(te, tc, 3) / ref, run(te, tc, rps)["qe"] / 1e3
        print(f" {te}/{tc} {rps} rps: valve {c:.1f} kW, needed {q:.1f} kW = {q/c*100:.0f} %")


def charge():
    print("\nCHARGE")
    def mean_two_phase(t, x0, x1):
        dl, dv = prop("D", "T", t + K, "Q", 0), prop("D", "T", t + K, "Q", 1)
        n, s = 200, 0
        for i in range(n):
            x = x0 + (x1 - x0) * (i + .5) / n
            a = 1 / (1 + (1 - x) / x * (dv / dl) ** (2 / 3))    # Zivi
            s += a * dv + (1 - a) * dl
        return s / n, dl, dv
    for tc in (37, 60):
        two, dl, dv = mean_two_phase(tc, 1, 0)
        lo = V_COND * (.05 * dl + .75 * two + .2 * dv)
        hi = V_COND * (.20 * dl + .70 * two + .1 * dv)
        print(f" condenser at {tc} C: two-phase mean {two:.0f} kg/m3, {lo:.0f}-{hi:.0f} g")
    two, dl, dv = mean_two_phase(-6, .22, 1)
    print(f" evaporator: two-phase mean {two:.0f} kg/m3, {V_EVAP*(.8*two+.2*dv):.0f} g")
    for d in (6.34, 7.925):
        print(f" liquid line {d} mm: {pi*d*d/4*1e-6*prop('D','T',34+K,'Q',0)*1e3:.0f} g/m")
    print(f" filter drier net volume: DML 08 {0.114*475:.0f} g, DML 03 {0.051*475:.0f} g")
    print(f" suction gas {prop('D','P',psat(-6),'T',272.15):.1f} kg/m3, discharge gas 37C {prop('D','P',psat(37),'T',328):.0f}")


def limits():
    print("\nPRESSURES")
    for g in (0.5, 0.7, 1.0, 1.5, 2.0, 24, 25, 27, 30, 31.5):
        print(f"  {g} bar(g) = {tsat((g+1.013)*1e5):.0f} C", end=";")
    print()
    for t in (-6, -11, -13, 20, 37, 63, 68):
        print(f"  {t} C = {psat(t)/1e5-1.013:.1f} bar(g)", end=";")
    b = run(-6, 37, 66)["cop"]
    print(f"\n COP change per K: suction {100*(1-run(-7,37,66)['cop']/b):.1f} %, discharge {100*(1-run(-6,38,66)['cop']/b):.1f} %")
    for w in (.28, .23):
        for t in (-1.5, -6.5):
            x = f"INCOMP::MEA[{w}]"
            c, d, mu = (PropsSI(o, "T", t + K, "P", 2e5, x) for o in "CDV")
            print(f" ethanol {w*100:.0f} % mass at {t} C: cp {c:.0f}, {d:.0f} kg/m3, {mu*1e3:.1f} mPas, "
                  f"freezes {PropsSI('T_FREEZE','T',300,'P',2e5,x)-K:.1f} C, 6.3 kW/3 K = {6300/c/3/d*3600:.2f} m3/h")


def opening(mc, mmax, lfl, area, mol):
    """Room opening, IEC 60335-2-40 GG: cm2."""
    return (mc - mmax) / (lfl * 104) * sqrt(area / (9.81 * mmax)) * mol / (mol - 29) * 1e4


def ventilation():
    print("\nVENTILATION")
    for g in (300, 350, 400, 450, 500):
        q = 30 * g / 1000 / 0.038
        beta = 125 / 158
        dp = 1.2 / 2 * (q / 3600 / (0.61 * pi * .125**2 / 4)) ** 2 * (1 - beta**4)
        print(f" {g} g: {q:.0f} m3/h, {dp:.0f} Pa across the 125 mm plate")
    print(f" box .85x.56x.9 = {.85*.56*.9:.2f} m3, flammable from {.85*.56*.9*38:.0f} g; 5 min at 365 m3/h = {365/12/(.85*.56*.9):.0f} air changes")
    mmax = 2.5 * .038**1.25 * .6 * sqrt(8)
    print(f" room opening, 390 g in 8 m2, gas at 0.6 m: {opening(.39, mmax, .038, 8, 44):.0f} cm2 (limit without {mmax*1e3:.0f} g)")
    m1 = mmax / 0.6
    print(f" same, gas released at 1.0 m: {opening(.39, m1, .038, 8, 44):.0f} cm2")
    d = 2.5 * .307**1.25 * 1.66 * 2
    print(f" check against Daikin's R32 table (3.25 kg, 4 m2, 1.66 m: 419 cm2): "
          f"{opening(3.25, d, .307, 4, 52):.0f} cm2 with factor 104")


def ejector():
    """Largest box airflow the ejector gives for a blower whose curve is a parabola
    from pmax (closed) to 888 m3/h (free). Constant-area mixing, duct losses by hand."""
    print("\nEJECTOR, 200 mm mixing tube 1.5 m")
    rho, dm = 1.25, 0.2
    a = pi * dm**2 / 4

    def box_loss(q):
        v1, v2 = q / (pi * .158**2 / 4), q / (pi * .198**2 / 4)
        return (3.55 + .022 * 3.4 / .158) * rho * v1**2 / 2 + 30 * (q * 9) ** 2 \
            + (1.6 + .022 * 2.6 / .198) * rho * v2**2 / 2

    def blower_needs(q, dn):
        an = pi * dn**2 / 4
        vs = q / (a - an)
        ps = -(box_loss(q) + 1.2 * rho * vs**2 / 2)
        lo, hi = 1, 200
        for _ in range(60):
            v = (lo + hi) / 2
            vm = (an * v + q) / a
            gain = rho * (an * v**2 + (a - an) * vs**2 - a * vm**2) / a - .02 * 1.5 / dm * rho * vm**2 / 2
            lo, hi = (lo, v) if gain > -ps else (v, hi)
        return an * v, 1.15 * rho * v**2 / 2 + ps

    for pmax in (600, 700, 850, 1000, 1300):
        best = (0, 0, 0, 0)
        for dn in range(50, 126, 5):
            for q in range(100, 601, 5):
                qb, pb = blower_needs(q / 3600, dn / 1000)
                if pb <= pmax * (1 - (qb * 3600 / 888) ** 2) and q > best[0]:
                    best = (q, dn, qb * 3600, pb)
        print(f" blower peak {pmax} Pa: box {best[0]} m3/h, nozzle {best[1]} mm, "
              f"blower at {best[2]:.0f} m3/h {best[3]:.0f} Pa")


if __name__ == "__main__":
    for f in (compressor, exchangers, hot_water, pipes, valve, charge, limits, ventilation, ejector):
        f()
