# -*- coding: utf-8 -*-
"""Plano de trabajo A3 de detectores volumétricos de intrusión (P00).

Posiciones y sentidos dados por el usuario el 01/12/2026: detectores de pared apuntando a las
puertas. Criterio CE4 I3: triple tecnología con antienmascaramiento, grado 3.
Detector de referencia (supuesto, a confirmar con el suministrador): alcance 12 m, apertura 90°,
montaje a 2,3 m. Salida: datos/salida/PTT4_Plano_volumetricos_P00.pdf/.png/.xlsx
"""
import math, sys
from pathlib import Path
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge, Arc, Polygon, Rectangle
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment

sys.path.insert(0, str(Path(__file__).parent))
from plano_camaras_exteriores import fondo, M_PT          # noqa: E402
from plano_puertas import POS as PUERTA                    # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / 'datos/salida/PTT4_Plano_volumetricos_P00'
ALCANCE_M, APERTURA, ALTURA = 12.0, 90.0, 2.3
COL = '#7b2fa0'

# Contorno interior aproximado de cada sala (puntos PDF): los conos se recortan a su sala
SALAS = {
    'Sala de bombas': (285, 538, 472, 808), 'Sala de racks': (1247, 540, 1350, 712),
    'CT': (1366, 540, 1680, 714), 'CGBT': (1366, 716, 1680, 803),
    'Alta temperatura': (1366, 805, 1680, 1320),
}
# Desplazamiento de la etiqueta (puntos) donde por defecto se pisan
ETIQ = {'VD-06': (-6, -16), 'VD-08': (-6, 16), 'VD-07': (-26, -10), 'VD-09': (-24, 14), 'VD-10': (8, 20)}

# id, sala, posición (puntos PDF, sobre la pared), puerta a la que apunta
VOLUMETRICOS = [
    ('VD-01', 'Sala de bombas', (290, 616), 'BOM-01'),
    ('VD-02', 'Sala de bombas', (467, 747), 'BOM-02'),
    ('VD-03', 'Sala de racks', (1294, 626), 'RAC-01'),
    ('VD-04', 'Sala de racks', (1354, 562), 'RAC-02'),
    ('VD-05', 'CT', (1552, 541), 'CT-02'),
    ('VD-06', 'CT', (1405, 710), 'CT-04'),
    ('VD-07', 'CT', (1664, 710), 'CT-03'),
    ('VD-08', 'CGBT', (1406, 720), 'CGBT-02'),
    ('VD-09', 'CGBT', (1645, 720), 'CT-05'),
    ('VD-10', 'CGBT', (1652, 722), 'CGBT-01'),
    ('VD-11', 'Alta temperatura', (1670, 873), 'AT-01'),
    ('VD-12', 'Alta temperatura', (1600, 1058), 'AT-02'),
    ('VD-13', 'Alta temperatura', (1672, 1236), 'AT-03'),
    ('VD-14', 'Alta temperatura', (1369, 1262), 'AT-04'),
]


def simbolo(ax, x, y, a):
    ca, sa = math.cos(a), math.sin(a)
    def rot(pts): return [(x + u * ca - v * sa, y + u * sa + v * ca) for u, v in pts]
    ax.add_patch(Polygon(rot([(-4, -6), (2, -6), (2, 6), (-4, 6)]), fc=COL, ec='black', lw=0.7, zorder=7))
    ax.add_patch(Wedge((x + 2 * ca, y + 2 * sa), 6, math.degrees(a) - 90, math.degrees(a) + 90, fc='white', ec='black', lw=0.7, zorder=7))


def dibuja(ax, salas):
    R = ALCANCE_M / M_PT
    for v in VOLUMETRICOS:
        if v[1] not in salas: continue
        (x, y), (px, py) = v[2], PUERTA[v[3]][0]
        a = math.atan2(py - y, px - x); a0 = math.degrees(a)
        x0, y0, x1, y1 = SALAS[v[1]]
        clip = Rectangle((x0, y0), x1 - x0, y1 - y0, transform=ax.transData, fc='none', ec='none')
        ax.add_patch(clip)
        w = ax.add_patch(Wedge((x, y), R, a0 - APERTURA / 2, a0 + APERTURA / 2, fc=COL, alpha=0.10, ec=COL, lw=0.7, ls='--', zorder=2))
        w.set_clip_path(clip)
        d = math.hypot(px - x, py - y)
        ax.annotate('', (x + 0.8 * d * math.cos(a), y + 0.8 * d * math.sin(a)), (x, y), zorder=6,
                    arrowprops=dict(arrowstyle='-|>,head_length=0.7,head_width=0.4', color=COL, lw=2.2))
        ax.plot([px], [py], marker='s', ms=7, mfc='none', mec='#1b7f3b', mew=1.6, zorder=6)
        simbolo(ax, x, y, a)
        ox, oy = ETIQ.get(v[0], (-20 * math.cos(a), -20 * math.sin(a)))
        ax.annotate(v[0], (x, y), (x + ox, y + oy), fontsize=6.3, fontweight='bold', color='white',
                    ha='center', va='center', zorder=8, bbox=dict(boxstyle='round,pad=0.2', fc=COL, ec='black', lw=0.5))


def main():
    fig = plt.figure(figsize=(16.54, 11.69))
    gs = fig.add_gridspec(1, 3, width_ratios=[0.8, 1.15, 0.95], wspace=0.03, left=0.015, right=0.99, top=0.92, bottom=0.03)
    a1 = fig.add_subplot(gs[0]); fondo(a1, (230, 500, 540, 840)); dibuja(a1, {'Sala de bombas'})
    a1.set_title('Sala de bombas', fontsize=8.5, loc='left', color='#1f3f78', fontweight='bold')
    a2 = fig.add_subplot(gs[1]); fondo(a2, (1220, 500, 1720, 1340))
    dibuja(a2, {'Sala de racks', 'CT', 'CGBT', 'Alta temperatura'})
    a2.set_title('Sala de racks, CT, CGBT y alta temperatura', fontsize=8.5, loc='left', color='#1f3f78', fontweight='bold')

    t = fig.add_subplot(gs[2]); t.axis('off'); y = 1.0
    def tx(s, x=0, dy=0.02, **k):
        nonlocal y
        t.text(x, y, s, transform=t.transAxes, va='top', **k); y -= dy
    tx('DETECTORES VOLUMÉTRICOS DE INTRUSIÓN', fontsize=10, fontweight='bold', color='#1f3f78', dy=0.03)
    for s in ('Triple tecnología con antienmascaramiento, grado 3 (UNE-EN 50131).',
              f'Montaje en pared a {ALTURA:.1f} m, apuntando a la puerta (recuadro verde).',
              f'Zona sombreada: cobertura del detector de referencia ({ALCANCE_M:.0f} m, {APERTURA:.0f}°) recortada a su sala.'):
        tx(s, fontsize=6.8, dy=0.018)
    y -= 0.012
    cols = (0, 0.14, 0.45, 0.62)
    for c, h in zip(cols, ('Id', 'Sala', 'Puerta vigilada', 'Distancia a la puerta')):
        t.text(c, y, h, transform=t.transAxes, va='top', fontsize=6.8, fontweight='bold')
    y -= 0.02
    filas = []
    for v in VOLUMETRICOS:
        d = math.dist(v[2], PUERTA[v[3]][0]) * M_PT
        filas.append(v + (round(d, 1),))
        for c, val in zip(cols, (v[0], v[1], v[3], f'{d:.1f} m')):
            t.text(c, y, val, transform=t.transAxes, va='top', fontsize=6.6)
        y -= 0.018
    y -= 0.015
    tx('Resumen', fontsize=8.5, fontweight='bold', dy=0.022)
    contactos = 16
    for s in (f'{len(VOLUMETRICOS)} volumétricos + {contactos} contactos de puerta (uno por hoja) = {len(VOLUMETRICOS) + contactos} zonas en P00.',
              f'Módulos de 8 entradas: {math.ceil((len(VOLUMETRICOS) + contactos) / 8)} (sin contar el sótano de bombas).',
              'VD-11 (puerta AT-01) cae en la franja tachada 29–38: confirmar.',
              'Sótano de bombas: pendiente de plano.',
              'Base: plano ICO P00-0301 del PCP. Posiciones aproximadas.'):
        tx('•  ' + s, fontsize=6.6, dy=0.02)
    fig.suptitle('PTT4 · Intrusión · Detectores volumétricos · Planta baja (P00)', x=0.015, ha='left', fontsize=13, fontweight='bold', color='#1f3f78')
    for ext in ('pdf', 'png'):
        fig.savefig(f'{OUT}.{ext}', dpi=170 if ext == 'png' else None)

    wb = Workbook(); ws = wb.active; ws.title = 'Volumétricos'
    ws.append(['Id', 'Sala', 'Posición x (pt)', 'Posición y (pt)', 'Puerta vigilada', 'Distancia a la puerta (m)'])
    for c in ws[1]: c.font = Font(bold=True, color='FFFFFF'); c.fill = PatternFill('solid', fgColor='1F3F78'); c.alignment = Alignment(wrap_text=True)
    for f in filas: ws.append([f[0], f[1], f[2][0], f[2][1], f[3], f[4]])
    wb.save(f'{OUT}.xlsx')
    print('ok', OUT)


if __name__ == '__main__':
    main()
