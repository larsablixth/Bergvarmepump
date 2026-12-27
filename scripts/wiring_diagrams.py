#!/usr/bin/env python3
"""Draws the heat pump wiring diagrams (docs/wiring/*.svg).

Plain SVG, no libraries. Run: python3 scripts/wiring_diagrams.py
Writes the Swedish sheets to docs/wiring/ (words in wiring_diagrams_sv.py). --lang en writes the English originals to docs/wiring/en/.
Sheets: 1 power, 2 safety chain + coils, 3 controller I/O, 4 field devices.
Orange dashed tags = terminal or colour NOT confirmed from a manual yet.
"""
import os, sys, html

OUT = os.path.join(os.path.dirname(__file__), '..', 'docs', 'wiring')
TR = lambda s: s    # main() swaps in the Swedish word list for --lang sv
W, H = 1700, 1200
DATE = '2026-12-26'

COL = dict(L1='#8B4513', L2='#111111', L3='#808080', N='#1f5fbf', PE='#2e9e3a',
           P24='#c0392b', M0='#1f3f9f', AC='#8e44ad', SIG='#222222', BUS='#0a7d5a',
           TXT='#111111', UNC='#e67e22', BOX='#555555', FAINT='#999999')


class Sheet:
    def __init__(self, title, number):
        self.e = []
        self.title, self.number = title, number

    # ---- primitives -------------------------------------------------
    def add(self, s):
        self.e.append(s)

    def line(self, x1, y1, x2, y2, c=COL['SIG'], w=2, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        self.add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}"{d}/>')

    def wire(self, pts, c=COL['SIG'], w=2, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        p = ' '.join(f'{x},{y}' for x, y in pts)
        self.add(f'<polyline points="{p}" fill="none" stroke="{c}" stroke-width="{w}"{d}/>')

    def rect(self, x, y, w, h, c=COL['BOX'], fill='none', sw=2, dash=None, rx=0):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{c}" stroke-width="{sw}"{d}/>')

    def circle(self, x, y, r, c=COL['SIG'], fill='white', sw=2):
        self.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{c}" stroke-width="{sw}"/>')

    def dot(self, x, y, c=COL['SIG']):
        self.add(f'<circle cx="{x}" cy="{y}" r="4" fill="{c}"/>')

    def text(self, x, y, s, size=14, anchor='start', c=COL['TXT'], weight='normal', italic=False):
        s = TR(s)
        st = ' font-style="italic"' if italic else ''
        self.add(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{c}" font-weight="{weight}"{st}>{html.escape(s)}</text>')

    def btext(self, x, y, s, size=14, anchor='start', c=COL['TXT'], weight='normal'):
        s = TR(s)
        w = len(s) * size * (0.62 if weight == 'bold' else 0.56)
        x0 = x - w / 2 if anchor == 'middle' else (x - w if anchor == 'end' else x)
        self.add(f'<rect x="{x0-3}" y="{y-size}" width="{w+6}" height="{size+5}" fill="white"/>')
        self.text(x, y, s, size, anchor, c, weight)

    def lines(self, x, y, rows, size=14, gap=None, **kw):
        gap = gap or size + 5
        for i, r in enumerate(rows):
            self.text(x, y + i * gap, r, size, **kw)

    def tag(self, x, y, s, unconfirmed=False, size=13, anchor='middle', c=None):
        """Cable or terminal tag centred at x,y."""
        s = TR(s)
        w = 8 + 7.6 * len(s) * size / 13
        x0 = x - w / 2 if anchor == 'middle' else (x if anchor == 'start' else x - w)
        col = COL['UNC'] if unconfirmed else (c or '#333')
        self.rect(x0, y - size, w, size + 7, c=col, fill='white', sw=1.5, dash='4,3' if unconfirmed else None, rx=4)
        self.text(x0 + w / 2, y, s, size, 'middle', col)

    def term(self, x, y, label=None, side='left', unconfirmed=False):
        self.circle(x, y, 5, c='#333', fill='white', sw=1.5)
        if label:
            dx = -9 if side == 'left' else 9
            self.text(x + dx, y + 5, label, 12, 'end' if side == 'left' else 'start',
                      COL['UNC'] if unconfirmed else '#333')

    # ---- vertical two-terminal symbols, from (x,y) down to (x,y+L) ---
    def v_no(self, x, y, L=60, c=COL['SIG']):
        a, b = y + L * 0.3, y + L * 0.7
        self.line(x, y, x, a, c); self.line(x, b, x, y + L, c)
        self.line(x, a, x + L * 0.22, b - 2, c)

    def v_nc(self, x, y, L=60, c=COL['SIG']):
        a, b = y + L * 0.3, y + L * 0.7
        self.line(x, y, x, a, c); self.line(x, b, x, y + L, c)
        self.line(x, b, x - L * 0.2, b, c, 1.5)
        self.line(x, a, x - L * 0.25, b + 3, c)

    def v_coil(self, x, y, L=60, c=COL['SIG']):
        self.line(x, y, x, y + L * 0.25, c); self.line(x, y + L * 0.75, x, y + L, c)
        self.rect(x - 16, y + L * 0.25, 32, L * 0.5, c=c, fill='white')

    def v_fuse(self, x, y, L=60, c=COL['SIG']):
        self.line(x, y, x, y + L, c)
        self.rect(x - 7, y + L * 0.2, 14, L * 0.6, c=c, fill='white')

    def v_res(self, x, y, L=60, c=COL['SIG']):
        self.line(x, y, x, y + L * 0.2, c); self.line(x, y + L * 0.8, x, y + L, c)
        self.rect(x - 9, y + L * 0.2, 18, L * 0.6, c=c, fill='#eee')

    def v_mcb(self, x, y, L=60, c=COL['SIG']):
        self.v_no(x, y, L, c)
        a = y + L * 0.3
        self.line(x - 5, a - 5, x + 5, a + 5, c, 1.5); self.line(x - 5, a + 5, x + 5, a - 5, c, 1.5)

    def link(self, xs, y, dash='5,4'):
        """mechanical link between poles of one device"""
        self.line(min(xs) - 4, y, max(xs) + 14, y, '#777', 1.5, dash)

    def motor(self, x, y, label='M', sub='1~', r=26):
        self.circle(x, y, r)
        self.text(x, y + 2, label, 18, 'middle', weight='bold')
        self.text(x, y + 18, sub, 11, 'middle')

    def pe_sym(self, x, y):
        c = COL['PE']
        self.line(x, y, x, y + 10, c)
        for i, w in enumerate((14, 9, 4)):
            self.line(x - w, y + 10 + i * 5, x + w, y + 10 + i * 5, c, 2)

    def boundary(self, x, y, w, h, label, c='#c0392b'):
        self.rect(x, y, w, h, c=c, dash='10,6', sw=2)
        self.text(x + 8, y + 18, label, 13, c=c, weight='bold')

    # ---- frame --------------------------------------------------------
    def frame(self):
        self.rect(10, 10, W - 20, H - 20, c='#333', sw=2)
        self.text(30, 48, self.title, 26, weight='bold')
        bx, by = W - 520, H - 95
        self.rect(bx, by, 500, 75, c='#333', fill='white', sw=1.5)
        self.lines(bx + 12, by + 22, [
            '8 kW R290 brine/water heat pump · wiring diagrams',
            f'Sheet {self.number} of 4 · drawn {DATE} · from docs/electrical-wiring-plan.md',
            'Orange dashed tag = not confirmed from a manual: check before wiring'],
            13, gap=19)

    def svg(self):
        self.frame()
        body = '\n'.join(self.e)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
                f'font-family="DejaVu Sans, Arial, Helvetica, sans-serif">\n'
                f'<rect width="{W}" height="{H}" fill="white"/>\n{body}\n</svg>\n')


# =====================================================================
def sheet1():
    s = Sheet('1 · Power: 400 V feeder, three groups, 230 V loads', 1)
    R = dict(L1=110, L2=128, L3=146, N=164, PE=182)
    xr0, xr1 = 230, 1660
    # incoming
    s.text(30, 92, 'House board: fuse 3×16 A gG / C', 13)
    s.text(30, 110, '(not behind a shared type A RCD)', 12, c='#a00')
    xs_in = dict(L1=60, L2=80, L3=100, N=120)
    for k, x in xs_in.items():
        s.line(x, 120, x, 210, COL[k])
    s.btext(30, 232, 'W01', 13, weight='bold'); s.btext(30, 250, '5G2.5+PE', 11)
    for k, x in xs_in.items():
        s.line(x, 245, x, 290, COL[k])
        s.v_no(x, 290, 60, COL[k])
    s.link(list(xs_in.values()), 320)
    s.btext(30, 470, 'Q0 main switch 4p 25 A,', 12, weight='bold')
    s.btext(30, 487, 'door handle, lockable', 12)
    for k, x in xs_in.items():
        s.wire([(x, 350), (x, 380 + list(xs_in).index(k) * 0), (x, 390), (200, 390), (200, R[k]), (xr0, R[k])], COL[k]) if False else None
    # route Q0 outputs up to rails
    for i, (k, x) in enumerate(xs_in.items()):
        yy = 370 + i * 12
        s.wire([(x, 350), (x, yy), (190 + i * 10, yy), (190 + i * 10, R[k]), (xr0, R[k])], COL[k])
    s.wire([(140, 120), (140, 420), (175, 420), (175, R['PE']), (xr0, R['PE'])], COL['PE'], dash='8,4')
    # rails
    for k, y in R.items():
        s.line(xr0, y, xr1, y, COL[k], 3 if k != 'PE' else 2, '8,4' if k == 'PE' else None)
        s.text(xr1 + 6, y + 5, k, 12, c=COL[k], weight='bold')

    # ---- group 1: compressor ------------------------------------------
    gx = [300, 330, 360]
    s.btext(380, 222, 'Group 1 · compressor', 15, weight='bold')
    for k, x in zip(('L1', 'L2', 'L3'), gx):
        s.dot(x, R[k]); s.line(x, R[k], x, 240, COL[k]); s.v_mcb(x, 240, 60, COL[k])
    s.link(gx, 258); s.btext(375, 265, 'F1  MCB C16 3p', 13, weight='bold'); s.btext(375, 282, 'no RCD (see notes)', 12)
    for k, x in zip(('L1', 'L2', 'L3'), gx):
        s.line(x, 300, x, 330, COL[k])
    s.rect(280, 330, 100, 46, c=COL['BOX'], dash='6,4'); s.text(330, 350, 'P1 energy meter', 11, 'middle')
    s.text(330, 366, 'SDM630 (optional)', 11, 'middle')
    for k, x in zip(('L1', 'L2', 'L3'), gx):
        s.line(x, 376, x, 410, COL[k]); s.v_no(x, 410, 60, COL[k])
    s.link(gx, 430); s.text(375, 438, 'K1  main contactor', 13, weight='bold')
    s.text(375, 455, 'AF09 · coil on sheet 2', 12)
    for k, x in zip(('L1', 'L2', 'L3'), gx):
        s.line(x, 470, x, 520, COL[k])
    s.rect(270, 520, 130, 120, c='#333', fill='#f6f6f6')
    s.text(335, 565, 'U1 Coolvert', 14, 'middle', weight='bold')
    s.text(335, 583, 'CV-2-4-0140-3-F-H-E', 11, 'middle')
    s.text(335, 600, 'control terminals', 11, 'middle'); s.text(335, 615, 'on sheet 2 and 4', 11, 'middle')
    for k, x in zip(('L1', 'L2', 'L3'), gx):
        s.term(x, 520)
    s.text(300, 536, 'L1', 10, 'middle'); s.text(330, 536, 'L2', 10, 'middle'); s.text(360, 536, 'L3', 10, 'middle')
    for lab, x in zip(('U', 'V', 'W'), gx):
        s.term(x, 640); s.text(x, 632, lab, 10, 'middle'); s.line(x, 645, x, 720, '#333')
    s.tag(430, 690, 'W02 screened 4G1.5, 4 m')
    s.motor(330, 765, 'M1', '3~ compressor')
    for x in gx:
        s.line(x, 720, 330 + (x - 330) * 0.5, 740, '#333')
    s.text(380, 790, 'APB42, terminal box closed', 12)
    s.wire([(250, R['PE']), (250, 700), (300, 700)], COL['PE'], dash='6,4')
    s.dot(250, R['PE']); s.btext(160, 740, 'PE + screen 360°', 11, c=COL['PE'])

    # ---- group 2: immersion heater -------------------------------------
    gx2 = dict(L1=520, L2=550, L3=580, N=610)
    s.btext(625, 222, 'Group 2 · immersion heater 3 × 2 kW', 15, weight='bold')
    for k, x in gx2.items():
        s.dot(x, R[k]); s.line(x, R[k], x, 240, COL[k]); s.v_no(x, 240, 60, COL[k])
    s.link(list(gx2.values()), 258); s.text(625, 262, 'Q2  RCD type A 30 mA 4p', 13, weight='bold')
    for k, x in gx2.items():
        s.line(x, 300, x, 320, COL[k])
    for k in ('L1', 'L2', 'L3'):
        s.v_mcb(gx2[k], 320, 60, COL[k])
    s.line(gx2['N'], 320, gx2['N'], 380, COL['N'])
    s.link([gx2['L1'], gx2['L3']], 338); s.text(625, 345, 'F2  MCB C10 3p', 13, weight='bold')
    # sub-rails
    sub = dict(L1=410, L2=425, L3=440, N=455)
    for k, y in sub.items():
        s.wire([(gx2[k], 380), (gx2[k], y), (900, y)], COL[k])
    els = [('a', 'L1', 650), ('b', 'L2', 740), ('c', 'L3', 830)]
    for name, ph, x in els:
        xn = x + 30
        s.dot(x, sub[ph]); s.dot(xn, sub['N'])
        s.line(x, sub[ph], x, 480, COL[ph]); s.line(xn, sub['N'], xn, 480, COL['N'])
        s.v_no(x, 480, 56, COL[ph]); s.v_no(xn, 480, 56, COL['N'])
        s.link([x, xn], 497)
        s.btext(x - 8, 520, f'K2{name}', 13, 'end', weight='bold')
        s.line(x, 536, x, 600, COL[ph]); s.line(xn, 536, xn, 600, COL['N'])
        s.term(x, 600); s.term(xn, 600)
    s.btext(650, 578, 'AC-1 ≥ 20 A, 2-pole, coils sheet 2', 11)
    s.tag(775, 636, 'W03 heat-resistant 5G1.5, 4.3 m · X1:1–6 + PE', size=11)
    s.boundary(625, 650, 300, 200, 'Immersion heater head (in the tank)', c='#7f5f00')
    for name, ph, x in els:
        xn = x + 30
        s.line(x, 605, x, 680, COL[ph])
        s.v_nc(x, 680, 46, COL[ph])
        s.v_res(x, 735, 60, COL[ph])
        s.wire([(x, 795), (x, 820), (xn, 820), (xn, 605)], COL['N'])
        s.text(x + 6, 700, 'θ', 14, c='#7f5f00')
        s.text(x + 14, 772, f'E{"abc".index(name)+1}', 12)
    s.lines(640, 875, ['θ = element thermostat 75–80 °C (in each element)',
                       'Overheat cut-out ~90 °C, manual reset: sheet 2',
                       '(prefer one that also breaks the element power)',
                       'Elements 230 V each, with N. If 400 V elements:',
                       'delta, no N, use 4G1.5 and a 3-pole RCD.'], 12, gap=17)
    s.wire([(905, R['PE']), (905, 840), (860, 840)], COL['PE'], dash='6,4'); s.dot(905, R['PE'])
    s.text(925, 838, 'PE + tank', 11, c=COL['PE']); s.text(925, 852, 'shell 6 mm²', 11, c=COL['PE'])

    # ---- group 3: 230 V auxiliaries ------------------------------------
    s.btext(1030, 222, 'Group 3 · 230 V auxiliaries', 15, weight='bold')
    xl, xnn = 980, 1010
    s.dot(xl, R['L1']); s.dot(xnn, R['N'])
    s.line(xl, R['L1'], xl, 240, COL['L1']); s.line(xnn, R['N'], xnn, 240, COL['N'])
    s.v_mcb(xl, 240, 60, COL['L1']); s.v_no(xnn, 240, 60, COL['N']); s.link([xl, xnn], 258)
    s.text(1030, 262, 'F3  RCBO C10 type A 30 mA, 1p+N', 13, weight='bold')
    s.text(1030, 280, '(put on L2 or L3 instead if that phase is lighter)', 11)
    yl, yn = 330, 348
    s.wire([(xl, 300), (xl, yl), (1640, yl)], COL['L1']); s.wire([(xnn, 300), (xnn, yn), (1640, yn)], COL['N'])
    loads = [
        (1035, 'M2', 'brine', 'pump', 'W04 · X1:10–11', None),
        (1112, 'M3', 'heating', 'pump', 'W05 · X1:12–13', None),
        (1189, 'M4', 'radiator', 'pump', 'W26 · X1:14–15', ('NO', 'K3')),
        (1266, 'M5', 'cooling', 'pump (opt.)', 'W28 · X1:16–17', ('NO', 'K4')),
        (1343, 'M6', 'ejector', 'blower', 'W06 · X1:18–19', ('NC', 'KF')),
        (1420, 'M8', 'outdoor', 'coil fan', 'W29 · X1:20–21', ('NO', 'K5')),
    ]
    for x, tagm, name, sub_, cab, sw in loads:
        xn = x + 24
        s.dot(x, yl); s.dot(xn, yn)
        s.line(x, yl, x, 400, COL['L1']); s.line(xn, yn, xn, 400, COL['N'])
        if sw:
            kind, k = sw
            if kind == 'NO':
                s.v_no(x, 400, 60, COL['L1']); s.line(xn, 400, xn, 460, COL['N'])
                s.text(x - 10, 440, k, 13, 'end', weight='bold')
            else:
                s.v_nc(x + 0, 400, 60, COL['L1']); s.v_nc(xn, 400, 60, COL['N'])
                s.link([x, xn], 424)
                s.text(x - 18, 440, k, 13, 'end', weight='bold')
        else:
            s.line(x, 400, x, 460, COL['L1']); s.line(xn, 400, xn, 460, COL['N'])
        s.line(x, 460, x, 560, COL['L1']); s.line(xn, 460, xn, 560, COL['N'])
        s.term(x, 520); s.term(xn, 520)
        s.tag(x + 12, 548, cab.split(' · ')[0], size=11)
        s.text(x + 12, 500, cab.split(' · ')[1], 10, 'middle')
        s.wire([(x, 565), (x + 12, 590)], COL['L1']); s.wire([(xn, 565), (x + 12, 590)], COL['N'])
        s.line(x, 560, x, 565, COL['L1']); s.line(xn, 560, xn, 565, COL['N'])
        if tagm.startswith('E'):
            s.v_res(x + 12, 590, 56); s.text(x + 26, 622, tagm, 12, weight='bold')
        else:
            s.motor(x + 12, 618, tagm, '1~')
        s.text(x + 12, 664, name, 11, 'middle', weight='bold'); s.text(x + 12, 679, sub_, 10, 'middle')
        s.pe_sym(x + 40, 640)
    s.lines(1035, 730, ['K3 coil via B7 limit thermostat 60 °C on the radiator supply (stops M4 by wire).',
                        'K3, K4, K5: interface relays, 24 V coil, 230 V 10 A contact (coils: sheet 3, A2 ch 5/6/8).',
                        'M8: the outdoor unit\'s own fan if it is a 230 V AC motor (keep its run capacitor), else a 230 V EC fan',
                        'at a fixed speed. W29 H07RN-F 3G1.5, 10 m, outdoors; lockable service switch by the unit.',
                        'KF: contactor with NC main poles; the blower runs whenever KF is NOT energised (sheet 2).',
                        'W06 blower 8 m: 1.0 V drop running, 2.9 V at start (1.3 %), fine on 1.5 mm².'], 11, gap=16)
    # power supplies
    sup = [(1515, 'G1', '24 V DC 100 W', 'HDR-100-24'), (1585, 'G2', '24 V AC 30 VA', 'safety transf.'),
           (1640, 'G3', '5 V 15 W', 'HDR-15-5')]
    for x, t, a, b in sup:
        xn = x + 16
        s.dot(x, yl); s.dot(xn, yn)
        s.line(x, yl, x, 470, COL['L1']); s.line(xn, yn, xn, 470, COL['N'])
        s.rect(x - 14, 470, 46, 70, c='#333', fill='#f6f6f6')
        s.text(x + 9, 500, t, 13, 'middle', weight='bold')
        s.text(x + 9, 520, '~/=', 11, 'middle')

    s.lines(1505, 570, ['G1 24 V DC 100 W, HDR-100-24', 'G2 24 V AC 30 VA, safety', 'G3 5 V 15 W, HDR-15-5 (Winsen)',
                        'Outputs: sheet 4a', '230 V only on their inputs'], 11, gap=15)

    # ---- notes ------------------------------------------------------------
    s.rect(30, 895, 580, 195, c='#bbb', fill='#fafafa', sw=1)
    s.lines(45, 918, [
        'Notes',
        '• Only one of compressor > 60 rps and heater steps at a time (16 A feeder).',
        '• Group 1 has no RCD: C16 alone must trip, so earth loop < ~1.4 Ω',
        '  at the drive input (measure). Drive leaks > 3.5 mA: two PE in W01.',
        '• Phase colours: L1 brown, L2 black, L3 grey, N blue, PE green-yellow.',
        '• X1 = numbered terminal row, 400 V half. Pump/blower PE to the earth bar.',
        '• Everything in this sheet sits in the 400 V half, except the field devices.',
        '• K1 drops only on a safety trip; the drive starts and stops the motor.',
        '• W01 drop at 16 A: 0.25 V per m (1.9 % at 30 m). Over 45 m: use 4 mm².'], 13, gap=19)
    return s


# =====================================================================
def sheet2():
    s = Sheet('2 · 24 V DC safety chain (circuits A, B, C) and contactor coils', 2)
    yt, yb = 130, 1010
    s.line(60, yt, 1660, yt, COL['P24'], 3); s.text(30, yt + 5, '+24', 13, c=COL['P24'], weight='bold')
    s.line(60, yb, 1660, yb, COL['M0'], 3); s.text(30, yb + 5, '0 V', 13, c=COL['M0'], weight='bold')
    s.lines(40, 1045, ['From G1 (sheet 4a): F10 → circuit A, F14 → circuits B, C and the coils. 0 V earthed at one point.',
                       'Every DC coil switched by a relay gets a suppressor (diode or varistor module; AF09 has one built in): it',
                       'protects the NORVI relay contacts and keeps switching spikes off the signal wiring.'], 12, gap=17)

    # ---- circuit A ------------------------------------------------------
    x = 110
    s.text(40, 95, 'A · hard chain', 15, weight='bold')
    s.dot(x, yt); s.v_fuse(x, yt, 60); s.text(x + 14, yt + 35, 'F10 1 A', 12)
    s.line(x, yt + 60, x, 200); s.v_nc(x, 200, 60); s.text(x + 14, 225, 'S0 e-stop /', 12); s.text(x + 14, 240, 'service switch', 12)
    s.line(x, 260, x, 300)
    s.boundary(175, 290, 200, 430, 'R290 enclosure')
    yy = 320
    for tg, name, nb, terms in (('B1', 'HP switch', 'manual reset', ('X2:1', 'X2:2')),
                                ('B2', 'LP switch', 'auto, 1.5 bar(g)', ('X2:3', 'X2:4')),
                                ('B3', 'discharge', 'stat, opens 120 °C', ('X2:5', 'X2:6'))):
        s.line(x, yy - 20, x, yy)
        s.term(x, yy, terms[0], 'left'); s.term(x, yy + 90, terms[1], 'left')
        s.wire([(x + 5, yy), (220, yy), (220, yy + 15)])
        s.v_nc(220, yy + 15, 60)
        s.wire([(220, yy + 75), (220, yy + 90), (x + 5, yy + 90)])
        s.text(234, yy + 40, f'{tg} {name}', 12, weight='bold'); s.text(234, yy + 56, nb, 11)
        yy += 135
    s.line(x, yy - 40, x, 860)
    s.text(185, 745, 'W10 7G0.75: each switch on its own pair;', 11)
    s.text(185, 760, 'series links only at X2 in the cabinet', 11); s.text(185, 775, '(no joints inside the box)', 11)
    s.v_coil(x, 860, 80); s.line(x, 940, x, yb); s.dot(x, yb)
    s.text(x + 22, 905, 'K1 coil', 13, weight='bold'); s.text(x + 22, 921, '(main poles sheet 1)', 11)

    # ---- circuit B --------------------------------------------------------
    xb, xa, xh = 520, 470, 570
    s.text(420, 95, 'B · run permit (relay KR)', 15, weight='bold')
    # airflow switch: only read by the ESP32 (weekly fan test, alarms)
    s.dot(xa - 40, yt); s.line(xa - 40, yt, xa - 40, 200)
    s.term(xa - 40, 205, 'X2:10', 'left'); s.v_no(xa - 40, 210, 70); s.term(xa - 40, 285, 'X2:11', 'left')
    s.text(xa - 100, 172, 'B4 airflow switch (W19)', 12, 'end', weight='bold')
    s.text(xa - 100, 188, 'Huba 630: COM/NO terminals', 11, 'end', c=COL['UNC'])
    s.line(xa - 40, 290, xa - 40, 330); s.text(xa - 40, 348, '→ A1 DI1', 12, 'middle')
    s.text(xa - 40, 364, '(fan test, alarms)', 11, 'middle')
    # run permit: ESP32 run -> K1 aux -> KR
    s.dot(xb, yt); s.line(xb, yt, xb, 380)
    s.v_no(xb, 380, 70); s.text(xb + 14, 420, 'A1 R2 (GPIO13)', 12, weight='bold'); s.text(xb + 14, 436, '"run"', 11)
    s.line(xb, 450, xb, 500); s.v_no(xb, 500, 70); s.text(xb + 14, 540, 'K1 aux 13-14', 12, weight='bold')
    s.line(xb, 570, xb, 860); s.v_coil(xb, 860, 80); s.line(xb, 940, xb, yb); s.dot(xb, yb)
    s.text(xb + 22, 905, 'KR coil', 13, weight='bold'); s.text(xb + 22, 921, '4 changeover', 11)
    s.lines(535, 610, ['B: ESP32 "run", then K1 aux.',
                       'No routine airing (26 Dec 2026):',
                       'the leak sensor in the box replaces',
                       'the pre-start purge, so B4 is not in',
                       'the run permit; the ESP32 reads it',
                       'in the weekly fan test and alarms.',
                       'KR: STO, SEC611 run, 2 spare',
                       '(Finder 55.34 + socket 94.04).'], 11, gap=15)

    # ---- circuit C ----------------------------------------------------------
    xc = 820
    s.text(770, 95, 'C · fan hold-off', 15, weight='bold')
    s.dot(xc, yt); s.line(xc, yt, xc, 380)
    s.v_no(xc, 380, 70); s.text(xc + 14, 420, 'A1 R5 (GPIO33)', 12, weight='bold'); s.text(xc + 14, 436, '"fan off"', 11)
    s.line(xc, 450, xc, 500); s.v_no(xc, 500, 70); s.text(xc + 14, 540, 'K1 aux 23-24', 12, weight='bold')
    s.line(xc, 570, xc, 860); s.v_coil(xc, 860, 80); s.line(xc, 940, xc, yb); s.dot(xc, yb)
    s.text(xc + 22, 905, 'KF coil', 13, weight='bold')
    s.lines(xc + 20, 640, ['KF energised = fan OFF.', 'ESP32 stopped, 24 V gone, or', 'any trip in A (K1 aux opens)',
                           '→ KF drops → blower runs', '(NC poles, sheet 1).'], 12, gap=17)

    # ---- DI2 from K1 ----------------------------------------------------------
    xd = 1000
    s.text(950, 95, 'K1 state', 15, weight='bold')
    s.dot(xd, yt); s.line(xd, yt, xd, 380); s.v_no(xd, 380, 70)
    s.text(xd + 14, 420, 'K1 aux 33-34', 12, weight='bold')
    s.line(xd, 450, xd, 500); s.text(xd, 520, '→ A1 DI2', 12, 'middle')
    s.text(xd, 538, '"chain OK"', 11, 'middle')
    s.lines(950, 580, ['K1 needs 3 NO aux:', 'built-in 1 NO + a', '2 NO front block'], 11, gap=15)

    # ---- K2 coils --------------------------------------------------------------
    xk = 1110
    s.text(1080, 95, 'Immersion steps', 15, weight='bold')
    s.dot(xk, yt); s.line(xk, yt, xk, 200)
    s.term(xk, 205, 'X2:55', 'left'); s.v_nc(xk, 210, 70); s.term(xk, 285, 'X2:56', 'left')
    s.text(xk + 14, 240, 'B5 overheat cut-out', 12, weight='bold'); s.text(xk + 14, 256, '~90 °C, manual reset (W21)', 11)
    s.line(xk, 290, xk, 330)
    cols = [(1110, 'A1 R0', 'K2a'), (1230, 'A1 R1', 'K2b'), (1350, 'A1 R3', 'K2c')]
    s.line(1110, 330, 1350, 330)
    for x, r, k in cols:
        s.dot(x, 330); s.line(x, 330, x, 380); s.v_no(x, 380, 70)
        s.text(x + 12, 420, r, 12, weight='bold')
        s.line(x, 450, x, 860); s.v_coil(x, 860, 80); s.line(x, 940, x, yb); s.dot(x, yb)
        s.text(x + 22, 905, f'{k} coil', 13, weight='bold')
    s.lines(1430, 790, ['One relay per 2 kW step. ESP32 allows', 'steps only with compressor off or', '< 60 rps, tank ≤ 75 °C.',
                        'Cut-out spare contact → A1 DI5', '(X2:57, if the cut-out has one).'], 12, gap=17)

    # ---- drive / SEC611 contacts ------------------------------------------
    bx = 1430
    s.text(bx, 95, 'KR contacts at the drive', 15, weight='bold')
    s.rect(bx + 120, 200, 110, 330, c='#333', fill='#f6f6f6'); s.text(bx + 175, 222, 'U1 Coolvert', 12, 'middle', weight='bold')
    pins = {4: 250, 8: 300, 7: 350, 9: 400, 5: 450, 10: 490, 11: 515}
    labels = {4: '4 +24 V out', 8: '8 STO+', 7: '7 0 V', 9: '9 STO−', 5: '5 DI1', 10: '10 relay', 11: '11 relay'}
    for p, y in pins.items():
        s.term(bx + 120, y); s.text(bx + 130, y + 5, labels[p], 11)
    s.wire([(bx + 115, 250), (bx + 40, 250), (bx + 40, 275)])
    s.v_no(bx + 40, 275, 50); s.wire([(bx + 40, 325), (bx + 40, 300), (bx + 115, 300)]) if False else None
    s.wire([(bx + 40, 325), (bx + 70, 325), (bx + 70, 300), (bx + 115, 300)])
    s.text(bx - 5, 305, 'KR 21-24', 11, 'end', weight='bold')
    s.wire([(bx + 115, 350), (bx + 90, 350), (bx + 90, 400), (bx + 115, 400)])
    s.text(bx + 88, 380, 'link', 10, 'end')
    s.text(bx + 110, 470, 'not wired', 10, 'end', c='#a00')
    s.wire([(bx + 115, 490), (bx + 30, 490), (bx + 30, 495)], COL['P24']); s.text(bx + 25, 500, '+24 (F13)', 10, 'end', COL['P24'])
    s.wire([(bx + 115, 515), (bx + 60, 515), (bx + 60, 545)]); s.text(bx + 60, 560, '→ A1 DI3', 11, 'middle')
    s.lines(bx, 590, ['Drive fault relay 10/11: set', 'its function to "drive healthy',
                      '= closed" (parameter to find', 'in the Coolvert guide).'], 11, gap=15, c=COL['UNC'])
    s.lines(bx, 670, ['KR 31-34 → SEC611 RUN input', '(voltage-free contact,', 'register 40077 = 1).'], 11, gap=15)
    s.lines(bx + 25, 880, ['P1-11 = 0 (Modbus): STO is the', 'only hardware enable, run and', 'speed come over Modbus. So STO',
                      'stays on KR: no torque without', 'the run permit. DI1 is fault reset', 'in this mode: leave it unwired.',
                      'Drive crankcase heating needs', 'STO closed: off (P2-16).'], 11, gap=15)
    s.lines(bx, 740, ['Coolvert terminals 1–11 from', 'the Coolvert User Guide V2.01.'], 11, gap=15)
    return s


# =====================================================================
def sheet3():
    s = Sheet('3 · Controller: NORVI ESP32 (A1) and relay module (A2), every input and output', 3)

    def pinrow(x, y, label, dest, cab='', unc=False, c=COL['SIG']):
        s.term(x, y)
        s.text(x - 10, y + 5, label, 13, 'end')
        s.line(x + 5, y, x + 60, y, c)
        s.text(x + 66, y + 5, dest, 13)
        if cab:
            s.tag(x + 66 + 7.4 * len(dest) + 60, y + 4, cab, unconfirmed=unc, size=11)

    # A1 box
    ax, ay = 60, 90
    s.rect(ax, ay, 200, 1000, c='#333', fill='#f3f6fb')
    s.text(ax + 100, ay + 26, 'A1 NORVI', 16, 'middle', weight='bold')
    s.text(ax + 100, ay + 44, 'ESP32 controller', 12, 'middle')
    s.text(ax + 100, ay + 60, 'IIOT AE01-R', 11, 'middle')
    s.text(ax + 100, ay + 74, 'GPIOs: bench-check', 11, 'middle', c=COL['UNC'])
    px = ax + 200
    rows = [
        ('h', 'Relay outputs, NO (direct ESP32 pins)'),
        ('R0 G14', 'K2a coil, heater step 1', ''),
        ('R1 G12', 'K2b coil, heater step 2', ''),
        ('R2 G13', 'KR coil, run permit (sheet 2, B)', ''),
        ('R3 G15', 'K2c coil, heater step 3', ''),
        ('R4 G2', 'spare', ''),
        ('R5 G33', 'KF coil, fan off (sheet 2, C)', ''),
        ('h', 'Transistor outputs (open collector)'),
        ('T0.0 G26', 'M2 brine pump speed PWM', 'W15'),
        ('T0.1 G27', 'M3 heating pump speed PWM', 'W16'),
        ('h', 'Digital inputs, 24 V'),
        ('DI0 G18', 'B4 airflow switch (fan test, alarms)', 'W19'),
        ('DI1 G39', 'K1 aux 33-34, chain OK', ''),
        ('DI2 G34', 'U1 drive relay 10/11', ''),
        ('DI3 G35', 'A3 SEC611 alarm relay', ''),
        ('DI4 G19', 'B5 cut-out spare contact (if any)', 'X2:57'),
        ('DI5 G21', 'Y1 end switch "at A" (if fitted)', 'W17'),
        ('DI6 G22', 'Y2 end switch "at pool" (if fitted)', 'W24'),
        ('DI7 G23', 'B6 pool flow switch', 'W25'),
        ('h', 'Analog: A8 ADS1115 on I2C, 3.3 V'),
        ('A8 A0', 'BP2 pressure via 10k/22k divider', 'W13'),
        ('A8 A1', 'BT discharge NTC 50k, 10k to 3.3 V', 'W14'),
        ('A8 A2', 'G4 5 V via 10k/22k (ratiometric)', ''),
        ('h', 'Buses'),
        ('RS485-1', 'Modbus: U1 → A3 SEC611 → P1 meter', 'W09'),
        ('RS485-2', 'GS1 Winsen 2400 8N2, via I2C UART A7', 'W23'),
        ('I2C G16/17', 'A2 0x20, A6 0x18, A7 0x70, A8 0x48, OLED', ''),
        ('Wi-Fi', 'Home Assistant, energy controller', ''),
        ('24 V in', 'from F13 (sheet 4)', ''),
    ]
    y = ay + 110
    for r in rows:
        if r[0] == 'h':
            y += 6
            s.text(px + 14, y, r[1], 13, weight='bold', c='#555')
            y += 26
            continue
        lab, dest, cab = r
        c = COL['BUS'] if lab.startswith(('RS', 'I2C', 'Eth')) else COL['SIG']
        pinrow(px, y - 4, '', dest, cab, c=c)
        s.text(px - 8, y + 1, lab, 13, 'end', weight='bold')
        y += 29

    # A2 relay module
    bx, by = 960, 90
    s.rect(bx, by, 200, 520, c='#333', fill='#f3f6fb')
    s.text(bx + 100, by + 26, 'A2 relay module', 16, 'middle', weight='bold')
    s.text(bx + 100, by + 44, '16 ch, 24 V DC, DIN', 12, 'middle')
    s.text(bx + 100, by + 60, 'XL9535 on I2C, 0x20', 11, 'middle')
    s.text(bx + 100, by + 74, '(order: bench-check)', 11, 'middle', c=COL['UNC'])
    rows2 = [
        ('ch 1 CO', 'Y1 DHW valve, Tonhe 3-wire', 'W17'),
        ('ch 2 CO', 'Y2 pool valve, Tonhe 3-wire', 'W24'),
        ('ch 3 NO', 'Y4 radiator shunt OPEN', 'W27'),
        ('ch 4 CO', 'Y4 radiator shunt CLOSE', 'W27'),
        ('ch 5 NO', 'K3 coil (via B7) → M4 radiator pump', ''),
        ('ch 6 NO', 'K4 coil → M5 cooling pump (opt.)', ''),
        ('ch 7 NO', 'M7 heatsink fan 24 V (>55 °C)', ''),
        ('ch 8 NO', 'K5 coil → M8 outdoor coil fan', ''),
        ('ch 9–10', 'spare', ''),
        ('ch 11 CO', 'Y3 outdoor-coil bypass, ARA643 24 V AC', 'W18'),
        ('ch 12–16', 'spare', ''),
    ]
    y = by + 112
    for lab, dest, cab in rows2:
        pinrow(bx + 200, y - 4, '', dest, cab)
        s.text(bx + 192, y + 1, lab, 13, 'end', weight='bold')
        y += 36
    s.lines(bx, 645, [
        'K3, K4, K5 sit in the 400 V half (230 V contact);',
        'their 24 V coils are switched here, wires pass',
        'the divider in the one grommet.',
        '',
        'Shunt interlock: ch 3 OPEN is wired through',
        'the NC contact of ch 4, so open and close',
        'can never be powered together (sheet 4).',
        '',
        'KR, KF and K2a–c are on A1\'s own relays: an I2C',
        'relay keeps its state if the ESP32 dies, so',
        'nothing fail-safe may sit on this module.',
    ], 12, gap=17)
    s.rect(960, 840, 700, 140, c='#bbb', fill='#fafafa', sw=1)
    s.lines(975, 865, [
        'Network commands (no wires): energy controller Shelly-style calls',
        'switch id 0–2 heater steps, 3 pool via heat pump, 4 pool above target;',
        'ignored when older than 2 minutes. Home Assistant: pool boost, target,',
        'pool filter pump request, alarms.',
        'DI common: 0 V; field contacts get +24 V from F13.'], 13, gap=19)
    return s


# =====================================================================
def sheet4():
    s = Sheet('4 · Field devices: 24 V distribution, valves, pumps, buses, sensors', 4)

    def panel(x, y, w, h, title):
        s.rect(x, y, w, h, c='#bbb', fill='none', sw=1)
        s.text(x + 10, y + 22, title, 15, weight='bold')

    # ---- P1: 24 V distribution ---------------------------------------
    panel(30, 70, 530, 500, 'a · 24 V distribution (24 V half)')
    s.rect(50, 110, 80, 60, c='#333', fill='#f6f6f6'); s.text(90, 135, 'G1', 13, 'middle', weight='bold')
    s.text(90, 152, '24 V DC', 11, 'middle')
    s.line(130, 125, 520, 125, COL['P24'], 3); s.line(130, 160, 520, 160, COL['M0'], 3)
    s.text(140, 120, '+24', 11, c=COL['P24']); s.text(140, 175, '0 V → earth bar, one point only', 11, c=COL['M0'])
    fuses = [('F10', '1 A', 'circuit A (K1)'), ('F11', '1 A', 'A3 SEC611 via A4 SP02'), ('F12', '1 A', 'Y1, Y2 Tonhe valves'),
             ('F13', '2 A', 'A1 NORVI, A2, DI field +24'), ('F14', '2 A', 'circuits B, C, K2a–c, K3, K4'),
             ('F15', '1 A', 'M7 heatsink fan, G4 24→5 V')]
    y = 200
    for f, a, d in fuses:
        s.wire([(170, 125), (170, y)], COL['P24']) if y == 200 else None
        s.dot(170, 125) if y == 200 else None
        s.line(170, y, 200, y, COL['P24'])
        s.line(200, y, 250, y, COL['P24']); s.rect(212, y - 6, 26, 12, c=COL['P24'], fill='white')
        s.line(250, y, 280, y, COL['P24'])
        s.text(290, y + 5, f'{f} {a} → {d}', 12)
        y += 30
    s.line(170, 125, 170, 350, COL['P24'])
    s.rect(50, 400, 80, 60, c='#333', fill='#f6f6f6'); s.text(90, 425, 'G2', 13, 'middle', weight='bold')
    s.text(90, 442, '24 V AC', 11, 'middle')
    s.line(130, 415, 200, 415, COL['AC'], 2); s.rect(212, 409, 26, 12, c=COL['AC'], fill='white'); s.line(250, 415, 280, 415, COL['AC'])
    s.line(200, 415, 250, 415, COL['AC'])
    s.text(290, 420, 'F17 1 A → A2 ch 11 (Y3) and ch 3/4 (Y4)', 12)
    s.line(130, 445, 280, 445, COL['AC'], 2, '6,3'); s.text(290, 450, '24 V AC common (N) → Y3, Y4', 12)
    s.rect(50, 480, 80, 60, c='#333', fill='#f6f6f6'); s.text(90, 505, 'G3', 13, 'middle', weight='bold')
    s.text(90, 522, '5 V DC', 11, 'middle')
    s.line(130, 495, 200, 495, COL['P24']); s.rect(212, 489, 26, 12, c=COL['P24'], fill='white'); s.line(250, 495, 280, 495, COL['P24'])
    s.line(200, 495, 250, 495, COL['P24'])
    s.text(290, 500, 'F16 0.5 A → GS1 Winsen only', 12); s.text(290, 518, '(trim to 5.05 V at the sensor)', 11)
    s.text(290, 548, 'G4 24→5 V (from F15) → BP2 transducer', 12)

    # ---- P2: Tonhe valves --------------------------------------------
    panel(580, 70, 540, 500, 'b · Y1 DHW valve and Y2 pool valve (Tonhe, 3-wire)')
    for i, (yname, relay, rest, act, cab, xt) in enumerate(
            (('Y1 DHW valve', 'A2 ch 1', 'B: tank middle', 'A: tank top', 'W17', 20),
             ('Y2 pool valve', 'A2 ch 2', 'radiators', 'pool', 'W24', 30))):
        x0 = 610 + i * 260
        s.text(x0, 120, f'{yname} · {relay}', 13, weight='bold')
        s.wire([(x0 + 20, 140), (x0 + 20, 170)], COL['P24']); s.text(x0 + 28, 152, '+24 (F12)', 11, c=COL['P24'])
        s.dot(x0 + 20, 170)
        # changeover contact
        s.line(x0 + 20, 170, x0 + 20, 200); s.line(x0 + 20, 200, x0 + 60, 228)
        s.line(x0 + 0, 228, x0 + 0, 240); s.line(x0 + 60, 228, x0 + 60, 240)
        s.text(x0 - 4, 225, 'NC', 10, 'end'); s.text(x0 + 66, 225, 'NO', 10)
        s.wire([(x0, 240), (x0, 290)]); s.wire([(x0 + 60, 240), (x0 + 60, 290)])
        s.term(x0, 295, f'X2:{xt+2}', 'left'); s.term(x0 + 60, 295); s.text(x0 + 70, 300, f'X2:{xt+1}', 12)
        s.term(x0 + 120, 295); s.text(x0 + 130, 300, f'X2:{xt}', 12)
        s.wire([(x0 + 120, 290), (x0 + 120, 250)], COL['M0']); s.text(x0 + 126, 262, '0 V', 11, c=COL['M0'])
        s.tag(x0 + 60, 330, f'{cab} 4×0.75 (7×0.75 with end switches)', size=10)
        s.rect(x0 - 20, 350, 180, 110, c='#333', fill='#f6f6f6')
        for xx in (x0, x0 + 60, x0 + 120):
            s.line(xx, 300, xx, 350)
        s.text(x0 - 14, 372, 'rest wire', 11); s.text(x0 + 46, 372, '"A" wire', 11); s.text(x0 + 108, 372, 'common', 11)
        s.text(x0 + 70, 400, 'motor + own limit switches', 11, 'middle')
        s.text(x0 + 70, 420, f'off = {rest} (rest)', 11, 'middle', weight='bold')
        s.text(x0 + 70, 438, f'on = {act}', 11, 'middle')
        s.text(x0 + 70, 480, 'wire colours: from the', 11, 'middle', c=COL['UNC'])
        s.text(x0 + 70, 494, 'listing / label', 11, 'middle', c=COL['UNC'])
    s.lines(600, 520, ['Relay off drives a valve to rest (ESP32 restart or power back: ~5 s).',
                       'Power cut or ESP32 dead: they stay put (I2C module keeps its state).',
                       'Wait 15 s after switching, compressor at minimum.'], 12, gap=17)

    # ---- P3: ESBE 3-point (bypass and shunt) ---------------------------
    panel(1140, 70, 530, 500, 'c · Y3 coil bypass and Y4 radiator shunt (24 V AC)')
    x0 = 1170
    s.text(x0, 120, 'Y3 bypass, ESBE ARA643 · A2 ch 11 (W18)', 13, weight='bold')
    s.wire([(x0 + 20, 140), (x0 + 20, 170)], COL['AC']); s.text(x0 + 28, 152, '~24 (F17)', 11, c=COL['AC'])
    s.line(x0 + 20, 170, x0 + 20, 190); s.line(x0 + 20, 190, x0 + 60, 214)
    s.line(x0, 214, x0, 226); s.line(x0 + 60, 214, x0 + 60, 226)
    s.text(x0 - 4, 212, 'NC', 10, 'end'); s.text(x0 + 66, 212, 'NO', 10)
    for xx, t, u in ((x0, 'X2:42', 'bypass'), (x0 + 60, 'X2:41', 'coil'), (x0 + 120, 'X2:40', 'N')):
        s.line(xx, 226, xx, 262); s.term(xx, 266)
        s.text(xx, 288, t, 11, 'middle'); s.text(xx, 302, u, 11, 'middle')
    s.wire([(x0 + 120, 226), (x0 + 120, 200)], COL['AC'], dash='6,3')
    s.text(x0 + 180, 230, 'off = coil bypassed (rest)', 11); s.text(x0 + 180, 246, 'on = coil in the brine', 11)
    s.text(x0 + 180, 266, 'ARA643 wire colours / terminals:', 11, c=COL['UNC'])
    s.text(x0 + 180, 282, 'from the ESBE sheet', 11, c=COL['UNC'])
    y0 = 330
    s.text(x0, y0, 'Y4 radiator shunt, 3-point · A2 ch 3 / ch 4 (W27)', 13, weight='bold')
    s.wire([(x0 + 20, y0 + 20), (x0 + 20, y0 + 40)], COL['AC']); s.text(x0 + 28, y0 + 32, '~24 (F17)', 11, c=COL['AC'])
    s.dot(x0 + 20, y0 + 40)
    s.wire([(x0 + 20, y0 + 40), (x0 + 120, y0 + 40)], COL['AC'])
    # ch10 changeover: common from AC, NO -> close, NC -> ch9 common
    s.line(x0 + 120, y0 + 40, x0 + 120, y0 + 60); s.line(x0 + 120, y0 + 60, x0 + 150, y0 + 84)
    s.line(x0 + 95, y0 + 84, x0 + 95, y0 + 96); s.line(x0 + 150, y0 + 84, x0 + 150, y0 + 96)
    s.text(x0 + 165, y0 + 70, 'ch 4 CO', 11, weight='bold')
    s.text(x0 + 90, y0 + 84, 'NC', 10, 'end'); s.text(x0 + 155, y0 + 100, 'NO', 10)
    s.wire([(x0 + 150, y0 + 96), (x0 + 150, y0 + 130), (x0 + 270, y0 + 130), (x0 + 270, y0 + 150)])
    s.wire([(x0 + 95, y0 + 96), (x0 + 95, y0 + 100), (x0 + 30, y0 + 100), (x0 + 30, y0 + 110)])
    s.v_no(x0 + 30, y0 + 110, 40); s.text(x0 + 44, y0 + 134, 'ch 3 NO', 11, weight='bold')
    s.wire([(x0 + 30, y0 + 150), (x0 + 30, y0 + 160), (x0 + 200, y0 + 160), (x0 + 200, y0 + 175)])
    for xx, t in ((x0 + 200, 'X2:46 open'), (x0 + 270, 'X2:47 close'), (x0 + 340, 'X2:45 N')):
        s.line(xx, y0 + 150 if xx != x0 + 200 else y0 + 175, xx, y0 + 176) if xx == x0 + 340 else None
        s.term(xx, y0 + 180); s.text(xx, y0 + 202, t.split()[0], 11, 'middle'); s.text(xx, y0 + 215, t.split()[1], 11, 'middle')
    s.wire([(x0 + 340, y0 + 175), (x0 + 340, y0 + 130)], COL['AC'], dash='6,3')
    s.lines(x0, y0 + 225, ['ch 4 off → its NC feeds ch 3; ch 4 on → close only.',
                           'Both off = shunt stays put. Reuse the old shunt',
                           'motor only if it is 24 V (check label).'], 10, gap=13)

    # ---- P4: Modbus + Winsen -----------------------------------------
    panel(30, 590, 820, 280, 'd · RS485 buses')
    yb = 680
    devs = [(90, 'A1 RS485-1', '120 Ω on'), (280, 'U1 Coolvert', '1 0V · 2 A+ · 3 B−'),
            (480, 'A3 SEC611', 'A/B/GND per label'), (680, 'P1 SDM630', 'A/B per label · 120 Ω')]
    for x, n, t in devs:
        s.rect(x - 60, yb - 40, 150, 40, c='#333', fill='#f6f6f6')
        s.text(x + 15, yb - 22, n, 12, 'middle', weight='bold')
        s.text(x + 15, yb - 7, t, 10, 'middle', c=COL['UNC'] if 'label' in t else '#333')
    for dy, lab in ((10, 'A+'), (24, 'B−'), (38, '0 V')):
        s.line(30 + 60, yb + dy, 780, yb + dy, COL['BUS'], 2)
        s.text(45, yb + dy + 4, lab, 11, c=COL['BUS'])
    for x, _, _ in devs:
        for dy in (10, 24, 38):
            s.dot(x + 15, yb + dy, COL['BUS'])
    s.tag(380, yb + 62, 'W09 Li2YCY (TP) 2×2×0.22, 2 m · chain, not a star · screen to earth at A1 only', size=11)
    s.text(50, yb + 80, 'Addresses 1 drive, 2 SEC611, 3 meter; 9600 8N1 (Coolvert P6-02 = 0, P6-03 = 0). Bias on A1 (fail-safe).', 11)
    s.text(50, yb + 94, 'Winsen line: 2400 baud over 5 m needs no 120 Ω terminator; the port\'s bias resistors keep it idle.', 11)
    yw = 840
    s.rect(30 + 30, yw - 40, 150, 40, c='#333', fill='#f6f6f6'); s.text(135, yw - 22, 'A7 RS485 port 2', 12, 'middle', weight='bold')
    s.text(135, yw - 7, '(WK2132 on I2C)', 10, 'middle')
    s.boundary(570, yw - 56, 265, 74, 'R290 enclosure')
    s.rect(600, yw - 40, 200, 46, c='#333', fill='#f6f6f6'); s.text(700, yw - 20, 'GS1 Winsen ZRT510E-R290', 11, 'middle', weight='bold')
    s.text(700, yw - 5, '5-pin XH: pin order per datasheet', 10, 'middle', c=COL['UNC'])
    for dy, lab, c in ((-30, 'A', COL['BUS']), (-18, 'B', COL['BUS'])):
        s.line(210, yw + dy, 600, yw + dy, c)
        s.text(215, yw + dy - 2, lab, 10, c=c)
    s.line(260, yw + 2, 600, yw + 2, COL['P24']); s.text(215, yw + 6, '+5 V from G3/F16', 10, c=COL['P24'])
    s.line(260, yw + 12, 600, yw + 12, COL['M0']); s.text(215, yw + 16, '0 V', 10, c=COL['M0'])
    s.tag(430, yw + 30, 'W23 3×2×0.5 screened, 5 m: 2 pairs +5/0 V in parallel, 1 pair A/B · X2:100–106 · M16 gas-tight', size=10)

    # ---- P5: pumps PWM + analog -------------------------------------
    panel(870, 590, 800, 280, 'e · Pump PWM, transducer, temperature sensors')
    for i, (m, to, cab, xt) in enumerate((('M2 brine pump', 'T0.0', 'W15', 60), ('M3 ALPHA2 GO', 'T0.1', 'W16', 65))):
        x0 = 900 + i * 260
        s.text(x0, 640, f'{m} · A1 {to}', 12, weight='bold')
        s.rect(x0, 655, 50, 70, c='#333', fill='#f6f6f6'); s.text(x0 + 25, 694, 'A1', 12, 'middle')
        s.rect(x0 + 190, 655, 50, 70, c='#333', fill='#f6f6f6'); s.text(x0 + 215, 694, m.split()[0], 12, 'middle')
        for dy, a, b in ((668, f'{to}', 'PWM in'), (690, '0 V', 'ref'), (712, '(unused)', 'feedback')):
            s.line(x0 + 50, dy, x0 + 190, dy, COL['SIG'] if dy != 712 else COL['FAINT'], 1.5, None if dy != 712 else '4,3')
            s.text(x0 + 55, dy - 3, a, 10); s.text(x0 + 185, dy - 3, b, 10, 'end')
        s.text(x0, 745, f'{cab} LiYCY 3×0.5, 3.5 m · X2:{xt}–{xt+2}', 11)
        s.text(x0, 760, 'brown PWM in, blue ref, black', 10, c=COL['UNC'])
        s.text(x0, 773, 'feedback: check pump manual', 10, c=COL['UNC'])
    x0 = 1430
    s.text(x0, 640, 'BP2 discharge · A8 A0 (W13)', 12, weight='bold')
    s.lines(x0, 662, ['X2:70 +5 V (G4)', 'X2:71 0 V', 'X2:72 signal → 10k/22k → A8', 'YCQB04H50 colours:', 'from its sheet'], 11, gap=15)
    s.text(x0, 760, 'Discharge temp · A8 A1 (W14):', 11, weight='bold')
    s.text(x0, 775, 'X2:73–74, NTC 50k, 10k to 3.3 V', 11)
    s.text(885, 790, 'Temperatures: A6 DS2482-800 (I2C, active pull-up) → four separate daisy-chained 1-wire lines, no long stubs:', 11, weight='bold')
    s.text(885, 806, 'W20a heat pump 4 m: brine in/out, heating flow/return, cabinet · W20b tank room 5 m: tank top/mid/bottom, shunt supply,', 10)
    s.text(885, 820, 'free-cooling pair · W20c pool HX 15 m: pool in, HX return · W20d outdoor air 10 m. Each F/UTP CAT6: DQ+GND one pair,', 10)
    s.text(885, 834, 'VDD+GND another, screen earthed at the cabinet. X2:80–82 (a), 83–85 (b), 90–92 (c), 93–95 (d).', 10)
    s.text(885, 850, 'DS18B20 wire colours red VDD / yellow DQ / black GND: check each batch.', 10, c=COL['UNC'])

    # ---- P6: SEC611 --------------------------------------------------
    panel(30, 885, 820, 205, 'f · A3 Sanhua SEC611-R6 EEV controller')
    s.rect(330, 920, 180, 150, c='#333', fill='#f6f6f6'); s.text(420, 945, 'A3 SEC611-R6', 13, 'middle', weight='bold')
    s.text(420, 962, 'terminals: per the', 11, 'middle', c=COL['UNC']); s.text(420, 976, 'unit label/manual', 11, 'middle', c=COL['UNC'])
    left = [(940, '24 V from F11 via A4 SP02 supercap'), (975, 'relay out → A1 DI3'), (1010, 'RS485 → W09 chain'),
            (1045, 'RUN input ← KR 31-34 (reg 40077 = 1)')]
    for y, t in left:
        s.line(310, y, 330, y); s.text(305, y + 4, t, 11, 'end')
    right = [(940, 'W11 → Y5 DPF coil, 12 V unipolar (5–6 wires)'), (975, 'W12 → BP1 suction YCQB02H18 (4.9 m)'),
             (1010, 'W14 → suction NTC (NTC2A1)'), (1045, 'all three unbroken into the enclosure')]
    for y, t in right:
        s.line(510, y, 530, y); s.text(535, y + 4, t, 11)

    # ---- P7: X2 terminal map -----------------------------------------
    panel(870, 885, 800, 205, 'g · X2 terminal row (24 V half), field cables')
    s.lines(885, 925, [
        '1–6 W10 B1 HP, B2 LP, B3 discharge stat (pairs) · 7 spare',
        '10–12 W19 B4 airflow COM / NO / NC · 20–22 W17 Y1 (+23–26 end switches)',
        '30–32 W24 Y2 (+33–36) · 40–42 W18 Y3 · 45–47 W27 Y4 · 48–49 W31 B7 · 50–51 W25 B6 flow',
        '55–57 W21 B5 cut-out (+ spare contact) · 60–62 W15 · 65–67 W16',
        '70–72 W13 BP2 · 73–74 W14 discharge temp · 80–85, 90–95 W20a–d 1-wire',
        '100–106 W23 Winsen (3 pairs + screen).  X1 (400 V half): 1–6 W03, 10–21 pumps, blower, outdoor fan',
    ], 12, gap=19)
    return s


def main():
    global OUT, TR
    swedish = not sys.argv[1:]
    if sys.argv[1:] == ['--lang', 'en']:
        OUT = os.path.join(os.path.dirname(__file__), '..', 'docs', 'wiring', 'en')
    elif sys.argv[1:]:
        sys.exit('usage: wiring_diagrams.py [--lang en]')
    else:
        import wiring_diagrams_sv as words
        OUT = os.path.join(os.path.dirname(__file__), '..', 'docs', 'wiring')
        TR = words.translate
    os.makedirs(OUT, exist_ok=True)
    names = ['1-power', '2-safety-chain', '3-controller-io', '4-field-devices']
    for n, fn in zip(names, (sheet1, sheet2, sheet3, sheet4)):
        p = os.path.join(OUT, f'sheet-{n}.svg')
        open(p, 'w').write(fn().svg())
        print('wrote', os.path.normpath(p))
    if swedish and words.missing:
        sys.exit('No Swedish line in wiring_diagrams_sv.py for:\n  ' + '\n  '.join(words.missing))


if __name__ == '__main__':
    main()
