# -*- coding: utf-8 -*-
"""Plano conjunto de seguridad (P00) y listado de elementos para BIM.

Reúne lo cerrado con el usuario (puertas y control de accesos, cámaras exteriores, volumétricos)
y añade como PROPUESTA: minidomos interiores enfrentados a cada puerta, UCA, teclados y sirenas.

Minidomos: CE4 pide domo enfrentado a cada acceso, vista frontal y 500 px/m («validar»). Con la
cámara de referencia (5 MP, 8,5 mm) eso se consigue entre 3,0 y 8,5 m. Para cada puerta se busca en
las paredes de su sala el punto con vista más frontal (≤ 45° respecto a la normal de la puerta) a esa
distancia; si no hay, se relaja a 10 m y 60°; si tampoco, se marca para techo o soporte.
Salida: datos/salida/PTT4_Plano_seguridad_P00.pdf/.png y PTT4_Elementos_seguridad_P00.xlsx
"""
import math, sys
from pathlib import Path
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Wedge, Polygon
from matplotlib.lines import Line2D
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment

sys.path.insert(0, str(Path(__file__).parent))
from build_inventario import PUERTAS                                            # noqa: E402
from plano_puertas import POS                                                   # noqa: E402
from plano_camaras_exteriores import (CAMARAS, calc, fondo, simbolo as bullet,  # noqa: E402
                                      M_PT, EDI, PAT_E, FONDO_PATIO_M)
from plano_volumetricos import VOLUMETRICOS, simbolo as volum                   # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'datos/salida/PTT4_Plano_seguridad_P00'
XLS = ROOT / 'datos/salida/PTT4_Elementos_seguridad_P00.xlsx'

SALAS = {
    'Sala de bombas': (285, 538, 472, 808), 'Sala de racks': (1247, 540, 1350, 712),
    'CT': (1366, 540, 1680, 714), 'CGBT': (1366, 716, 1680, 803),
    'Franja 29–38': (1366, 805, 1680, 1050), 'Alta temperatura': (1366, 1054, 1680, 1320),
}
EXTRA = {'Sala de bombas': [((408, 622), (408, 690)), ((408, 690), (470, 690)), ((408, 622), (470, 622))]}  # núcleo de escalera
PILARES = {'Sala de bombas': [(380, 568), (380, 637), (380, 706), (380, 776)]}  # eje B: a confirmar
# normal hacia dentro de la sala en la que se pone la cámara
NORMAL = {'BOM-01': ((1, 0), 'Sala de bombas'), 'BOM-02': ((-1, 0), 'Sala de bombas'),
          'RAC-01': ((1, 0), 'Sala de racks'), 'RAC-02': ((0, 1), 'Sala de racks'),
          'CT-02': ((0, 1), 'CT'), 'CT-03': ((-1, 0), 'CT'), 'CT-04': ((1, 0), 'CT'), 'CT-05': ((0, 1), 'CGBT'),
          'CGBT-01': ((-1, 0), 'CGBT'), 'CGBT-02': ((1, 0), 'CGBT'),
          'AT-01': ((-1, 0), 'Franja 29–38'), 'AT-02': ((0, 1), 'Alta temperatura'),
          'AT-03': ((-1, 0), 'Alta temperatura'), 'AT-04': ((1, 0), 'Alta temperatura')}
H_PX, TAN_TELE = 2592, math.tan(math.radians(33.9 / 2))

# Propuestas de UCA, teclados y sirenas (puntos PDF)
UCAS = {'UCA-1': ((469, 732), 'Sala de bombas', 'Pared este, junto a BOM-02'),
        'UCA-2': ((1560, 542), 'CT', 'Pared norte del CT, entre RAC-02/CT-02 y CT-03/CGBT-01'),
        'UCA-3': ((1677, 1075), 'Alta temperatura', 'Pared este, entre AT-01 y AT-03')}
TECLADOS = [('TE-01', (469, 676), 'Sala de bombas', 'Junto a BOM-02, lado interior'),
            ('TE-02', (1318, 543), 'Sala de racks', 'Junto a RAC-02, lado interior'),
            ('TE-03', (1677, 700), 'CT', 'Junto a CT-03, lado interior'),
            ('TE-04', (1677, 1160), 'Alta temperatura', 'Junto a AT-03, lado interior')]
SIRENAS = [('SI-01', (430, 542), 'Sala de bombas', 'Interior'),
           ('SI-02', (1358, 650), 'Sala de racks / CT', 'Interior, en el muro entre la sala de racks y el CT'),
           ('SI-03', (1370, 1290), 'Alta temperatura', 'Interior'),
           ('SE-01', (480, 722), 'Sala de bombas', 'Exterior con baliza, fachada este junto a BOM-02 y la UCA-1'),
           ('SE-02', (1690, 930), 'Patio', 'Exterior con baliza, fachada este a mitad del patio vallado')]

# Minidomos de escalera (CE4: una cámara por escalera y planta; 125 px/m en circulaciones)
ESCALERAS = [('CI-ESC-01', (466, 627), (414, 686), 'Sala de bombas', 'Escalera al sótano, planta baja: desde la esquina del núcleo hacia el tramo'),
             ('CI-ESC-02', None, None, 'Sótano de bombas', 'Pie de escalera en el sótano, mirando a lo largo del foso hacia la puerta de galería BOM-S-01 (unos 10 m, ≈ 410 px/m): cubre escalera y puerta')]

EJES_X = {'A': 289, 'C': 471, 'D': 516, 'E': 631, 'F': 749, 'G': 866, 'H': 983, 'I': 1075, 'J': 1167,
          'K': 1260, 'L': 1352, 'M': 1366, 'N': 1467, 'O': 1569, 'P': 1671}
FILAS_BOM = {'1': 540, '2': 568, '3': 638, '4': 707, '5': 776, '6': 804}
FILAS = {'20': 526, '21': 558, '22': 588, '23': 620, '24': 649, '25': 681, '26': 711, '27': 743, '28': 773, '29': 805,
         '30': 834, '31': 866, '34': 896, '35': 928, '36': 958, '37': 990, '38': 1019, '39': 1051, '40': 1081, '41': 1113,
         '42': 1143, '43': 1174, '44': 1204, '45': 1236, '46': 1266, '47': 1298, '48': 1328}


def eje(x, y):
    def entre(d, v):
        k = sorted(d.items(), key=lambda kv: kv[1])
        for (a, va), (b, vb) in zip(k, k[1:]):
            if va <= v <= vb: return a if v - va < (vb - va) / 3 else (b if vb - v < (vb - va) / 3 else f'{a}–{b}')
        return k[0][0] if v < k[0][1] else k[-1][0]
    return f"{entre(EJES_X, x)} / {entre(FILAS_BOM if x < 700 else FILAS, y)}"


def candidatos(sala, puerta, n):
    x0, y0, x1, y1 = SALAS[sala]
    lados = {(1, 0): 'O', (-1, 0): 'E', (0, 1): 'N', (0, -1): 'S'}
    excl = lados[n]
    segs = []
    if excl != 'N': segs.append(((x0, y0 + 2), (x1, y0 + 2)))
    if excl != 'S': segs.append(((x0, y1 - 2), (x1, y1 - 2)))
    if excl != 'O': segs.append(((x0 + 2, y0), (x0 + 2, y1)))
    if excl != 'E': segs.append(((x1 - 2, y0), (x1 - 2, y1)))
    segs += EXTRA.get(sala, [])
    pts = []
    for (ax_, ay), (bx, by) in segs:
        L = math.hypot(bx - ax_, by - ay); k = max(1, int(L / 3))
        pts += [(ax_ + (bx - ax_) * i / k, ay + (by - ay) * i / k, 'pared') for i in range(k + 1)]
    pts += [(px, py, 'pilar') for px, py in PILARES.get(sala, [])]
    return pts


def minidomos():
    res = []
    for p in PUERTAS:
        if p[0] not in NORMAL: continue
        (n, sala) = NORMAL[p[0]]; (dx0, dy0) = POS[p[0]][0]
        mejor = None
        for dmax, amax, nivel in ((8.5, 45, 'ok'), (10.0, 60, 'relajado')):
            for x, y, tipo in candidatos(sala, (dx0, dy0), n):
                vx, vy = x - dx0, y - dy0; d = math.hypot(vx, vy) * M_PT
                if d < 3.0 or d > dmax: continue
                ang = math.degrees(math.acos(max(-1, min(1, (vx * n[0] + vy * n[1]) / (math.hypot(vx, vy) or 1)))))
                if ang > amax: continue
                cost = abs(d - 5.5) + ang / 15 + (1 if tipo == 'pilar' else 0)
                if mejor is None or cost < mejor[0]: mejor = (cost, x, y, d, ang, tipo, nivel)
            if mejor: break
        if mejor:
            _, x, y, d, ang, tipo, nivel = mejor
        else:
            x, y = dx0 + n[0] * 5.5 / M_PT, dy0 + n[1] * 5.5 / M_PT; d, ang, tipo, nivel = 5.5, 0, 'techo', 'techo'
        dens = min(H_PX / (2 * d * TAN_TELE), 9999) if d > 8.5 else 500
        res.append(dict(id='CI-' + p[0], puerta=p[0], sala=sala, x=x, y=y, d=d, ang=ang, montaje=tipo, nivel=nivel,
                        dens=round(dens), door=(dx0, dy0)))
    return res


VERDE, AMBAR, AZUL, ROJO, MORADO, CIAN, NEGRO = '#1b7f3b', '#d98a00', '#1f6fb4', '#c0392b', '#7b2fa0', '#00838f', '#222222'


def capa(ax, region, MD):
    rx0, ry0, rx1, ry1 = region
    dentro = lambda x, y: rx0 <= x <= rx1 and ry0 <= y <= ry1
    tipo = {p[0]: p[7] for p in PUERTAS}
    # cámaras exteriores (cono suave + flecha corta)
    for c in CAMARAS:
        k = calc(c); p, t = c[4], c[5]
        if not dentro(*p): continue
        dx, dy = t[0] - p[0], t[1] - p[1]; L = math.hypot(dx, dy); x, y = p[0] + 9 * dx / L, p[1] + 9 * dy / L
        a0 = -k['ang']; a = math.radians(a0); R = k['alcance'] / M_PT; col = ROJO if c[2] == 'Báculo' else AZUL
        ax.add_patch(Wedge((x, y), R, a0 - k['th'] / 2, a0 + k['th'] / 2, fc=col, alpha=0.04, ec='none', zorder=2))
        ax.annotate('', (x + 0.25 * R * math.cos(a), y + 0.25 * R * math.sin(a)), (x, y), zorder=6,
                    arrowprops=dict(arrowstyle='-|>,head_length=0.6,head_width=0.35', color=col, lw=1.8))
        bullet(ax, x, y, a, col)
        ax.annotate(c[0], (x, y), (p[0] - 20 * dx / L, p[1] - 20 * dy / L), fontsize=5, color='white', fontweight='bold',
                    ha='center', va='center', zorder=8, bbox=dict(boxstyle='round,pad=0.15', fc=col, ec='none'))
    # puertas
    for pid, ((x, y), _) in POS.items():
        if not dentro(x, y): continue
        col = VERDE if tipo.get(pid) == 'A' else AMBAR
        ax.add_patch(Rectangle((x - 6, y - 6), 12, 12, fc=col, alpha=0.25, ec=col, lw=1.6, zorder=5))
        ax.text(x, y - 10, pid, fontsize=4.8, color=col, ha='center', va='bottom', fontweight='bold', zorder=8)
    # volumétricos
    for v in VOLUMETRICOS:
        (x, y), (px, py) = v[2], POS[v[3]][0]
        if not dentro(x, y): continue
        a = math.atan2(py - y, px - x)
        ax.annotate('', (x + 0.6 * (px - x), y + 0.6 * (py - y)), (x, y), zorder=6,
                    arrowprops=dict(arrowstyle='-|>,head_length=0.5,head_width=0.3', color=MORADO, lw=1.3))
        volum(ax, x, y, a)
    # minidomos (propuesta)
    for m in MD:
        if not dentro(m['x'], m['y']): continue
        x, y = m['x'], m['y']; px, py = m['door']
        col = CIAN if m['nivel'] == 'ok' else ROJO
        a0 = math.degrees(math.atan2(py - y, px - x))
        ax.add_patch(Wedge((x, y), math.hypot(px - x, py - y) * 1.1, a0 - 17, a0 + 17, fc=col, alpha=0.10, ec=col, lw=0.5, ls=':', zorder=3))
        ax.add_patch(Circle((x, y), 5.5, fc='white', ec=col, lw=1.6, zorder=7))
        ax.add_patch(Circle((x, y), 2.2, fc=col, ec='none', zorder=8))
        ax.text(x, y + 8, m['id'][3:] if m['nivel'] == 'ok' else m['id'][3:] + ' (' + m['montaje'] + ')',
                fontsize=4.5, color=col, ha='center', va='top', zorder=8)
    # minidomos de escalera
    for e_id, pos, mira, _, _ in ESCALERAS:
        if not pos or not dentro(*pos): continue
        (x, y), (px, py) = pos, mira
        a0 = math.degrees(math.atan2(py - y, px - x))
        ax.add_patch(Wedge((x, y), math.hypot(px - x, py - y), a0 - 30, a0 + 30, fc=CIAN, alpha=0.12, ec=CIAN, lw=0.5, ls=':', zorder=3))
        ax.add_patch(Circle((x, y), 5.5, fc='white', ec=CIAN, lw=1.6, zorder=7)); ax.add_patch(Circle((x, y), 2.2, fc=CIAN, ec='none', zorder=8))
        ax.text(x + 8, y - 6, e_id[3:], fontsize=4.5, color=CIAN, ha='left', va='bottom', zorder=8)
    # UCA y sus puertas
    for u, ((x, y), sala, _) in UCAS.items():
        if not dentro(x, y): continue
        for p in PUERTAS:
            if p[8] == u: ax.plot([x, POS[p[0]][0][0]], [y, POS[p[0]][0][1]], color=VERDE, lw=0.7, ls='--', zorder=4)
        ax.text(x, y, u, fontsize=5.5, fontweight='bold', color=VERDE, ha='center', va='center', zorder=9,
                bbox=dict(boxstyle='square,pad=0.25', fc='white', ec=VERDE, lw=1.4))
    for t_id, (x, y), _, _ in TECLADOS:
        if not dentro(x, y): continue
        ax.text(x, y, 'T', fontsize=6, fontweight='bold', color='white', ha='center', va='center', zorder=9,
                bbox=dict(boxstyle='square,pad=0.2', fc=NEGRO, ec='none'))
        ax.text(x, y + 9, t_id, fontsize=4.5, ha='center', va='top', zorder=9)
    for s_id, (x, y), _, tp in SIRENAS:
        if not dentro(x, y): continue
        ext = s_id.startswith('SE')
        ax.add_patch(Polygon([(x - 6, y + 5), (x + 6, y + 5), (x, y - 6)], fc=ROJO if ext else '#f39c12', ec='black', lw=0.6, zorder=9))
        ax.text(x, y + 8, s_id, fontsize=4.5, ha='center', va='top', zorder=9)


def main():
    MD = minidomos()
    fig = plt.figure(figsize=(16.54, 11.69))
    gs = fig.add_gridspec(1, 3, width_ratios=[0.85, 1.25, 0.8], wspace=0.03, left=0.012, right=0.995, top=0.93, bottom=0.03)
    r1 = (150, 420, 620, 920); a1 = fig.add_subplot(gs[0]); fondo(a1, r1); capa(a1, r1, MD)
    a1.set_title('Sala de bombas', fontsize=8.5, loc='left', color='#1f3f78', fontweight='bold')
    r2 = (1200, 470, 1960, 1380); a2 = fig.add_subplot(gs[1]); fondo(a2, r2)
    a2.add_patch(Rectangle((EDI['P'], EDI['N']), PAT_E - EDI['P'], EDI['S'] - EDI['N'], fc='#fff6e5', ec=ROJO, lw=1, ls='--', zorder=0.5))
    a2.text((EDI['P'] + PAT_E) / 2, 930, f'PATIO VALLADO (fondo ≈ {FONDO_PATIO_M:.0f} m)', rotation=90, ha='center', va='center', fontsize=6.5, color=ROJO)
    a2.add_patch(Rectangle((1255, 560), 40, 22, fc='#dddddd', ec=NEGRO, lw=1, zorder=6))
    a2.text(1275, 571, 'RACK\nNVR · central\nintrusión · carga llaves', fontsize=3.8, ha='center', va='center', zorder=7)
    capa(a2, r2, MD)
    a2.set_title('Sala de racks, CT, CGBT, alta temperatura y patio', fontsize=8.5, loc='left', color='#1f3f78', fontweight='bold')

    lg = fig.add_subplot(gs[2]); lg.axis('off'); y = 1.0
    def tx(s, x=0, dy=0.019, **k):
        nonlocal y
        lg.text(x, y, s, transform=lg.transAxes, va='top', **k); y -= dy
    tx('SEGURIDAD · P00 · PLANO CONJUNTO', fontsize=10, fontweight='bold', color='#1f3f78', dy=0.03)
    items = [(Rectangle((0, 0), 1, 1, fc=VERDE, alpha=.4, ec=VERDE), 'Puerta con lector (lector, cerradura con REX, salida libre, contacto)'),
             (Rectangle((0, 0), 1, 1, fc=AMBAR, alpha=.4, ec=AMBAR), 'Puerta con llave electrónica (cilindro, salida libre, contacto)'),
             (Line2D([0], [0], color=AZUL, lw=2), 'Bullet exterior en fachada'),
             (Line2D([0], [0], color=ROJO, lw=2), 'Bullet exterior en báculo'),
             (Line2D([0], [0], color=MORADO, lw=2), 'Volumétrico triple tecnología (apunta a su puerta)'),
             (Line2D([0], [0], marker='o', color=CIAN, mfc='white', lw=0), 'PROPUESTA · Minidomo interior enfrentado a la puerta'),
             (Line2D([0], [0], marker='s', color=VERDE, mfc='white', lw=0), 'PROPUESTA · UCA (línea discontinua: sus puertas)'),
             (Line2D([0], [0], marker='s', color=NEGRO, lw=0), 'PROPUESTA · Teclado a 1,40 m'),
             (Line2D([0], [0], marker='^', color='#f39c12', mec='black', lw=0), 'PROPUESTA · Sirena interior ≥ 100 dB'),
             (Line2D([0], [0], marker='^', color=ROJO, mec='black', lw=0), 'PROPUESTA · Sirena exterior con baliza (≤ 90 s)')]
    lg.legend([i[0] for i in items], [i[1] for i in items], loc='upper left', bbox_to_anchor=(0, 0.965), fontsize=6.4, frameon=False, handlelength=1.6)
    y = 0.68
    tx('Recuento P00', fontsize=8.5, fontweight='bold', dy=0.022)
    nA = sum(1 for p in PUERTAS if p[7] == 'A' and p[0] in POS); nB = sum(1 for p in PUERTAS if p[7] == 'B' and p[0] in POS)
    hojas = sum((p[4] or 1) for p in PUERTAS if p[0] in POS)
    ok = [m for m in MD if m['nivel'] == 'ok']; rev = [m for m in MD if m['nivel'] != 'ok']
    for s in (f'Puertas: {nA} con lector, {nB} con llave electrónica · {hojas} contactos · {len(UCAS)} UCA · 1 estación de carga',
              f'Cámaras: {len(CAMARAS)} bullet exteriores + {len(MD)} minidomos en puertas + {len(ESCALERAS)} en escalera (P00 y sótano) = {len(CAMARAS) + len(MD) + len(ESCALERAS)}',
              f'Intrusión: {len(VOLUMETRICOS)} volumétricos + {hojas} contactos = {len(VOLUMETRICOS) + hojas} zonas → {math.ceil((len(VOLUMETRICOS) + hojas) / 8)} módulos de 8',
              f'{len(TECLADOS)} teclados · {sum(1 for s in SIRENAS if s[0].startswith("SI"))} sirenas interiores · {sum(1 for s in SIRENAS if s[0].startswith("SE"))} exteriores'):
        tx('•  ' + s, fontsize=6.5, dy=0.02)
    y -= 0.01
    tx('Minidomos: posición propuesta', fontsize=8.5, fontweight='bold', dy=0.022)
    tx(f'{len(ok)} con vista frontal a 3–8,5 m (500 px/m).', fontsize=6.5, dy=0.018)
    for m in rev:
        txt = (f"{m['id'][3:]}: sin pared válida → techo o soporte a 5,5 m frente a la puerta" if m['nivel'] == 'techo'
               else f"{m['id'][3:]}: {m['d']:.1f} m y {m['ang']:.0f}° ({m['dens']} px/m) → revisar")
        tx('•  ' + txt, fontsize=6.3, dy=0.017, color=ROJO)
    if any(m['montaje'] == 'pilar' for m in MD):
        tx('•  En bombas se usa un pilar del eje B: confirmar que existe.', fontsize=6.3, dy=0.017)
    y -= 0.01
    tx('Pendiente', fontsize=8.5, fontweight='bold', dy=0.022)
    for s in ('Megafonía de evacuación (falta la sectorización), tomas y teléfonos IP, bandejas.',
              'Sótano de bombas (sin plano). Armarios de campo para cámaras a más de 90 m (sin decidir).',
              'Franja tachada 29–38: AT-01 y lo asociado sobran si queda fuera.',
              'Base: ICO P00-0301 del PCP; posiciones aproximadas. Patio según croquis.'):
        tx('•  ' + s, fontsize=6.3, dy=0.018)
    fig.suptitle('PTT4 · Seguridad · Plano conjunto · Planta baja (P00)', x=0.012, ha='left', fontsize=13, fontweight='bold', color='#1f3f78')
    for ext in ('pdf', 'png'):
        fig.savefig(f'{OUT}.{ext}', dpi=170 if ext == 'png' else None)

    # Listado de elementos para BIM
    wb = Workbook(); ws = wb.active; ws.title = 'Elementos'
    cab = ['Id', 'Sistema', 'Elemento', 'Sala / zona', 'Eje aprox.', 'Montaje', 'Altura (m)', 'Conexión', 'Estado', 'Observaciones']
    ws.append(cab)
    tipo = {p[0]: p for p in PUERTAS}
    for pid, ((x, y), _) in POS.items():
        p = tipo[pid]
        el = 'Lector + cerradura electromecánica con REX + contacto' if p[7] == 'A' else 'Cilindro electrónico + contacto'
        ws.append([pid, 'Control de accesos', el, p[1], eje(x, y), 'Puerta', 1.2 if p[7] == 'A' else None, p[8] or 'Central de intrusión', 'Cerrado', p[10]])
    for u, ((x, y), sala, obs) in UCAS.items():
        ws.append([u, 'Control de accesos', 'UCA de 4 puertas con módulo de incendio', sala, eje(x, y), 'Pared', 1.8, 'Red de seguridad física', 'Propuesta', obs])
    ws.append(['EC-01', 'Control de accesos', 'Estación de carga de llaves electrónicas', 'Sala de racks', eje(1300, 600), 'Pared', 1.2, 'Red de seguridad física', 'Cerrado', ''])
    for c in CAMARAS:
        k = calc(c)
        ws.append([c[0], 'CCTV', 'Bullet exterior 5 MP', c[1], eje(*c[4]), c[2], c[3], 'Switch de seguridad (PoE)',
                   'Cerrado', f"{c[7]}; {k['th']:.0f}°, {k['f']:.1f} mm; cable ≈ {k['cable']:.0f} m"])
    for m in MD:
        ws.append([m['id'], 'CCTV', 'Minidomo interior 5 MP', m['sala'], eje(m['x'], m['y']), m['montaje'].capitalize(), 2.7,
                   'Switch de seguridad (PoE)', 'Propuesta', f"Enfrentado a {m['puerta']}; {m['d']:.1f} m, {m['ang']:.0f}°, {m['dens']} px/m"])
    for e_id, pos, _, sala, obs in ESCALERAS:
        ws.append([e_id, 'CCTV', 'Minidomo interior 5 MP', sala, eje(*pos) if pos else 'Sin plano', 'Pared', 2.7,
                   'Switch de seguridad (PoE)', 'Propuesta', obs])
    for v in VOLUMETRICOS:
        ws.append([v[0], 'Intrusión', 'Volumétrico triple tecnología con antienmascaramiento', v[1], eje(*v[2]), 'Pared', 2.3,
                   'Módulo de 8 entradas', 'Cerrado', f'Apunta a {v[3]}'])
    for t_id, (x, y), sala, obs in TECLADOS:
        ws.append([t_id, 'Intrusión', 'Teclado', sala, eje(x, y), 'Pared', 1.4, 'Bus de la central', 'Propuesta', obs])
    for s_id, (x, y), sala, tp in SIRENAS:
        ws.append([s_id, 'Intrusión', 'Sirena ' + tp.lower(), sala, eje(x, y), 'Pared', 3.0 if s_id.startswith('SE') else 2.5,
                   'Central de intrusión', 'Propuesta', ''])
    ws.append(['CI-01', 'Intrusión', 'Central de intrusión grado 3 con baterías', 'Sala de racks', eje(1275, 571), 'Rack', None, 'Red de seguridad física', 'Cerrado', ''])
    ws.append(['NVR-01', 'CCTV', 'Grabador de vídeo en red', 'Sala de racks', eje(1275, 571), 'Rack', None, 'Switch de seguridad', 'Cerrado', ''])
    for c in ws[1]: c.font = Font(bold=True, color='FFFFFF'); c.fill = PatternFill('solid', fgColor='1F3F78'); c.alignment = Alignment(wrap_text=True)
    for col, w in zip('ABCDEFGHIJ', (12, 18, 44, 18, 12, 10, 9, 24, 10, 60)): ws.column_dimensions[col].width = w
    amarillo = PatternFill('solid', fgColor='FFF2CC')
    for row in ws.iter_rows(min_row=2):
        if row[8].value == 'Propuesta':
            for c in row: c.fill = amarillo
    ws.freeze_panes = 'A2'; ws.auto_filter.ref = ws.dimensions
    wb.save(XLS)
    print('ok', OUT, '| minidomos a revisar:', [(m['id'], m['nivel'], round(m['d'], 1), round(m['ang'])) for m in rev])


if __name__ == '__main__':
    main()
