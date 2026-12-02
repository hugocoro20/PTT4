# -*- coding: utf-8 -*-
"""Plano de trabajo A3 de megafonía de evacuación (P00): proyectores, zonas y líneas A/B.

Proyectores de pared UNE-EN 54-24 de 30 W con toma por cálculo acústico (hoja Megafonia_zonas de
build_dim.py): 30 W en salas ruidosas (alcance ≈ 9,7 m), 15 / 7,5 W en las tranquilas (alcance
limitado a 15 m por inteligibilidad). Apertura horizontal supuesta 90°. Posiciones: PROPUESTA.
Una zona por sala hasta tener la sectorización. Salida: datos/salida/PTT4_Plano_megafonia_P00.*
"""
import math, sys
from pathlib import Path
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge, Polygon, Rectangle
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment

sys.path.insert(0, str(Path(__file__).parent))
from plano_camaras_exteriores import fondo, M_PT          # noqa: E402
from plano_seguridad_conjunto import eje, SALAS, SIRENAS   # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'datos/salida/PTT4_Plano_megafonia_P00'
APERTURA = 90

# zona, sala, toma (W), alcance (m), color
ZONAS = {
    'Z1': ('Sala de bombas', 30, 9.7, '#c0392b'),
    'Z3': ('Sala de racks', 7.5, 15.0, '#8e44ad'),
    'Z4': ('CT', 15, 15.0, '#1f6fb4'),
    'Z5': ('CGBT', 15, 15.0, '#16a085'),
    'Z6': ('Alta temperatura', 30, 9.7, '#d35400'),
}
# id, zona, posición (sobre la pared), dirección hacia la que emite (vector)
PROY = [
    ('MG-01', 'Z1', (287, 605), (1, 0)), ('MG-02', 'Z1', (287, 750), (1, 0)),
    ('MG-03', 'Z1', (470, 590), (-1, 0)), ('MG-04', 'Z1', (470, 765), (-1, 0)),
    ('MG-05', 'Z3', (1298, 710), (0, -1)),
    ('MG-06', 'Z4', (1440, 542), (0, 1)), ('MG-07', 'Z4', (1606, 542), (0, 1)),
    ('MG-08', 'Z5', (1368, 772), (1, 0)), ('MG-09', 'Z5', (1678, 772), (-1, 0)),
    ('MG-10', 'Z6', (1368, 1110), (1, 0)), ('MG-11', 'Z6', (1368, 1250), (1, 0)),
    ('MG-12', 'Z6', (1678, 1140), (-1, 0)), ('MG-13', 'Z6', (1678, 1285), (-1, 0)),
]


def lineas():
    """Líneas A/B intercaladas dentro de cada zona."""
    cuenta, res = {}, {}
    for p in PROY:
        cuenta[p[1]] = cuenta.get(p[1], 0) + 1
        res[p[0]] = 'A' if cuenta[p[1]] % 2 else 'B'
    return res


def simbolo(ax, x, y, a, col):
    ca, sa = math.cos(a), math.sin(a)
    def rot(pts): return [(x + u * ca - v * sa, y + u * sa + v * ca) for u, v in pts]
    ax.add_patch(Polygon(rot([(-3, -3), (2, -3), (2, 3), (-3, 3)]), fc='black', ec='black', zorder=7))
    ax.add_patch(Polygon(rot([(2, -3), (11, -8), (11, 8), (2, 3)]), fc=col, ec='black', lw=0.7, zorder=7))


def dibuja(ax, region):
    L = lineas()
    rx0, ry0, rx1, ry1 = region
    for pid, z, (x, y), (dx, dy) in PROY:
        if not (rx0 <= x <= rx1 and ry0 <= y <= ry1): continue
        sala, toma, alc, col = ZONAS[z]
        a = math.atan2(dy, dx); a0 = math.degrees(a); R = alc / M_PT
        x0, y0, x1, y1 = SALAS[sala]
        clip = Rectangle((x0, y0), x1 - x0, y1 - y0, transform=ax.transData, fc='none', ec='none'); ax.add_patch(clip)
        w = ax.add_patch(Wedge((x, y), R, a0 - APERTURA / 2, a0 + APERTURA / 2, fc=col, alpha=0.12, ec=col, lw=0.6, ls='--', zorder=2))
        w.set_clip_path(clip)
        simbolo(ax, x, y, a, col)
        ax.annotate('', (x + 30 * dx, y + 30 * dy), (x + 11 * dx, y + 11 * dy), zorder=6,
                    arrowprops=dict(arrowstyle='-|>,head_length=0.5,head_width=0.3', color=col, lw=1.5))
        ox, oy = (-dy * 16, dx * 16) if dx == 0 else (dx * 6 + 0, -14)
        ax.text(x + ox + 14 * dx, y + oy + 14 * dy, f'{pid}\n{z}·{L[pid]}·{toma:g} W', fontsize=4.6, ha='center', va='center',
                color='white', zorder=8, bbox=dict(boxstyle='round,pad=0.15', fc=col, ec='none'))
    for s_id, (x, y), sala, tp in SIRENAS:          # sirenas de intrusión (otro sistema)
        if not (rx0 <= x <= rx1 and ry0 <= y <= ry1): continue
        ext = s_id.startswith('SE')
        ax.add_patch(Polygon([(x - 8, y + 7), (x + 8, y + 7), (x, y - 8)], fc='#e74c3c' if ext else '#f1c40f', ec='black', lw=0.9, zorder=9))
        ax.text(x, y + 1.5, '!', fontsize=6, fontweight='bold', ha='center', va='center', zorder=10)
        ax.text(x, y + 11, s_id, fontsize=5, fontweight='bold', ha='center', va='top', zorder=10,
                bbox=dict(boxstyle='round,pad=0.12', fc='white', ec='black', lw=0.4))
    for z, (sala, _, _, col) in ZONAS.items():
        x0, y0, x1, y1 = SALAS[sala]
        if rx0 <= x0 <= rx1 and ry0 <= y0 <= ry1:
            ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc='none', ec=col, lw=1.6, zorder=4))
            ax.text(x0 + 4, y1 - 4, f'{z} · {sala}', fontsize=6, color=col, fontweight='bold', va='bottom', zorder=8,
                    bbox=dict(boxstyle='square,pad=0.15', fc='white', ec='none', alpha=0.8))


def main():
    L = lineas()
    fig = plt.figure(figsize=(16.54, 11.69))
    gs = fig.add_gridspec(1, 3, width_ratios=[0.8, 1.05, 0.95], wspace=0.03, left=0.012, right=0.995, top=0.93, bottom=0.03)
    r1 = (240, 500, 520, 850); a1 = fig.add_subplot(gs[0]); fondo(a1, r1); dibuja(a1, r1)
    a1.set_title('Sala de bombas (planta baja)', fontsize=8.5, loc='left', color='#1f3f78', fontweight='bold')
    r2 = (1220, 500, 1720, 1345); a2 = fig.add_subplot(gs[1]); fondo(a2, r2); dibuja(a2, r2)
    a2.add_patch(Rectangle((1366, 805), 314, 245, fc='#eeeeee', ec='#999999', lw=0.8, hatch='//', alpha=0.6, zorder=3))
    a2.text(1523, 928, 'Franja 29–38\nfuera de alcance', ha='center', va='center', fontsize=6.5, color='#666666', zorder=4)
    a2.set_title('Sala de racks, CT, CGBT y alta temperatura', fontsize=8.5, loc='left', color='#1f3f78', fontweight='bold')

    t = fig.add_subplot(gs[2]); t.axis('off'); y = 1.0
    def tx(s, x=0, dy=0.019, **k):
        nonlocal y
        t.text(x, y, s, transform=t.transAxes, va='top', **k); y -= dy
    tx('MEGAFONÍA DE EVACUACIÓN · P00', fontsize=10, fontweight='bold', color='#1f3f78', dy=0.03)
    for s in ('Proyectores de pared de 30 W UNE-EN 54-24 en líneas de 100 V; toma ajustada por cálculo acústico.',
              'Nivel ≥ 65 dB(A) y ≥ ruido + 10 dB; STI ≥ 0,50. Zona sombreada: cobertura (90°) recortada a la sala.',
              'Etiqueta: proyector · zona · línea A/B · toma. Posiciones: propuesta.'):
        tx(s, fontsize=6.6, dy=0.018)
    y -= 0.012
    cols = (0, 0.2, 0.45, 0.6, 0.72, 0.86)
    for c, h in zip(cols, ('Zona', 'Sala', 'Proyect.', 'Toma', 'Alcance', 'Potencia')):
        t.text(c, y, h, transform=t.transAxes, va='top', fontsize=6.8, fontweight='bold')
    y -= 0.02
    tot_n = tot_p = 0
    for z, (sala, toma, alc, col) in ZONAS.items():
        n = sum(1 for p in PROY if p[1] == z); tot_n += n; tot_p += n * toma
        for c, v in zip(cols, (z, sala, str(n), f'{toma:g} W', f'{alc:g} m', f'{n * toma:g} W')):
            t.text(c, y, v, transform=t.transAxes, va='top', fontsize=6.6, color=col if c == 0 else 'black')
        y -= 0.018
    for c, v in zip(cols, ('Z2', 'Bombas sótano (foso)', '1', '15 W', '15 m', '15 W')):
        t.text(c, y, v, transform=t.transAxes, va='top', fontsize=6.6, color='#777777')
    y -= 0.022
    tx(f'Total P00: {tot_n} proyectores · {tot_p:g} W. Con el sótano: {tot_n + 1} proyectores · {tot_p + 15:g} W.', fontsize=7, fontweight='bold', dy=0.03)
    tx('Equipo (en R02)', fontsize=8.5, fontweight='bold', dy=0.022)
    for s in ('Central UNE-EN 54-16, 6 canales (uno por zona) ≥ 150 W + amplificador de reserva ≥ 150 W.',
              'Baterías 24 V 100 Ah (≥ 93 Ah); circuito 230 V propio fuera del SAI. Activación por interfaz cableada supervisada.',
              'Cable PH120 2 × 1,5 mm² en bandeja propia 100 × 60 E90; tubo de 25 mm a cada proyector.',
              'Líneas A/B intercaladas en cada zona: una avería no deja la sala sin aviso.',
              'Sala cerrada y reverberante: el eco cubre el nivel; el número lo fija la cobertura directa (inteligibilidad).'):
        tx('•  ' + s, fontsize=6.4, dy=0.019)
    y -= 0.01
    tx('Sirenas de intrusión (sistema distinto)', fontsize=8.5, fontweight='bold', dy=0.022)
    for s in ('Triángulo amarillo SI: sirena interior ≥ 100 dB(A) a 1 m, a unos 2,5 m: bombas, muro racks/CT y alta temperatura.',
              'Triángulo rojo SE: sirena exterior con baliza y batería propia, ≥ 3 m, visible desde el acceso.',
              'Gobernadas por la central de intrusión (exterior ≤ 90 s por activación); cableado propio, no la línea de megafonía.',
              'Posiciones: propuesta, separadas de los proyectores.'):
        tx('•  ' + s, fontsize=6.4, dy=0.019)
    y -= 0.01
    tx('Supuestos a confirmar', fontsize=8.5, fontweight='bold', dy=0.022)
    for s in ('Ruido: alta temperatura 90–96 dB(A) (fichas de las 3 bombas de calor); bombas 85 supuesto; CT 70, CGBT 65, racks 60.',
              'Sensibilidad del proyector 100 dB (1 W / 1 m); apertura 90°.',
              'Zonas por sala hasta tener la sectorización. Montaje a unos 3 m, libre de equipos y bandejas.',
              'Base: ICO P00-0301 del PCP; posiciones aproximadas.'):
        tx('•  ' + s, fontsize=6.4, dy=0.019)
    fig.suptitle('PTT4 · Megafonía de evacuación y sirenas de intrusión · Planta baja (P00)', x=0.012, ha='left', fontsize=13, fontweight='bold', color='#1f3f78')
    for ext in ('pdf', 'png'):
        fig.savefig(f'{OUT}.{ext}', dpi=170 if ext == 'png' else None)

    wb = Workbook(); ws = wb.active; ws.title = 'Proyectores'
    ws.append(['Id', 'Zona', 'Sala', 'Eje aprox.', 'Línea', 'Toma (W)', 'Alcance (m)', 'Montaje', 'Estado'])
    for c in ws[1]: c.font = Font(bold=True, color='FFFFFF'); c.fill = PatternFill('solid', fgColor='1F3F78'); c.alignment = Alignment(wrap_text=True)
    for pid, z, (x, yy), _ in PROY:
        sala, toma, alc, _ = ZONAS[z]
        ws.append([pid, z, sala, eje(x, yy), L[pid], toma, alc, 'Pared, ≈ 3 m', 'Propuesta'])
    for col, w in zip('ABCDEFGHI', (8, 6, 18, 12, 7, 9, 10, 12, 10)): ws.column_dimensions[col].width = w
    wb.save(f'{OUT}.xlsx')
    print('ok', OUT, tot_n, tot_p)


if __name__ == '__main__':
    main()
