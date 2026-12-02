# -*- coding: utf-8 -*-
"""Plano de trabajo A3 de bandejas: voz, datos y control 200×100 y megafonía 100×60 E90, con pasamuros.

Reutiliza el trazado de bandeja ICO del PCP: el horizontal en P10 (plano ICO P10-0302) y las
subidas y bajadas en P00 (plano ICO P00-0301). De cada par de bandejas paralelas del PCP, una pasa a
ser la de voz, datos y control y la otra la de megafonía. Tramos nuevos, en discontinua.
Pasamuros: sellado EI 60, uno por bandeja y paso, solo en límites de sector (anejo PCI del PCD:
sector de la sala CT con el CGBT, sector existente de la sala AT y edificio de bombeo; la sala de
racks no es sector). Posiciones a replantear con el anejo de estrategia de sectorización.
Salida: datos/salida/PTT4_Plano_bandejas.pdf/.png/.xlsx
"""
import sys
from pathlib import Path
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment

sys.path.insert(0, str(Path(__file__).parent))
from plano_camaras_exteriores import fondo  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'datos/salida/PTT4_Plano_bandejas'
P10 = ROOT / 'planos/pdf_instalaciones/PTT4-AYEL-PCP-GEN-PL-INS-ICO-P10-0302-V00-DISTRIBUCION.pdf'
AZUL, ROJO, GRIS = '#1f4e9c', '#c0392b', '#9e9e9e'

# (id, recorrido, puntos, nuevo, nivel)
DATOS = [
    ('D1', 'Salida de la sala de racks (y = 570) hasta el eje M', [(1300, 570), (1372, 570)], False, 'P10'),
    ('D2', 'Eje M en P10, de norte a sur', [(1372, 570), (1372, 1018)], False, 'P10'),
    ('D3', 'Derivación al CT / CGBT y bajada en O / 25', [(1372, 732), (1561, 732)], False, 'P10'),
    ('D4', 'Derivación al CGBT y bajada en P / 29', [(1372, 809), (1657, 809)], False, 'P10'),
    ('D5', 'A 3,195 m en la nave hasta alta temperatura (M / 44)', [(1299, 617), (1299, 1195), (1304, 1195)], False, 'P00'),
    ('D6', 'Entrada a alta temperatura', [(1304, 1195), (1368, 1195)], True, 'P00'),
    ('D7', 'Hacia bombas en P10 (y = 775) y bajada en D / 5', [(1306, 775), (518, 775)], False, 'P10'),
    ('D8', 'Paso entre edificios hasta bombas', [(518, 775), (472, 775)], True, 'P00'),
]
MEGAF = [
    ('M1', 'Salida de la sala de racks (y = 581) hasta el eje L', [(1300, 581), (1340, 581)], False, 'P10'),
    ('M2', 'Eje L en P10, de norte a sur hasta la derivación a alta temperatura', [(1340, 581), (1340, 1150)], False, 'P10'),
    ('M3', 'Derivación al CT', [(1340, 690), (1405, 690)], True, 'P10'),
    ('M4', 'Derivación al CGBT', [(1340, 762), (1405, 762)], True, 'P10'),
    ('M5', 'Derivación a alta temperatura', [(1340, 1150), (1405, 1150)], True, 'P10'),
    ('M6', 'Hacia bombas en P10 (y = 721) y bajada en D / 4', [(1304, 721), (520, 721)], False, 'P10'),
    ('M7', 'Paso entre edificios hasta bombas', [(518, 721), (472, 721)], True, 'P00'),
]
SIN_USO = [('Tramo del PCP al sur del eje L y hacia el suroeste (y = 1296)', [(1340, 1150), (1340, 1296), (666, 1296)])]
BAJADAS = [((1300, 600), 'Subida desde la sala de racks'), ((1561, 720), 'Bajada al CT / CGBT (3,195 m)'),
           ((1657, 809), 'Bajada al CGBT (3,200 m)'), ((1372, 1018), 'Bajada a la franja 29–38 (AT-01)'),
           ((518, 775), 'Bajada en D / 5 (datos y control)'), ((518, 721), 'Bajada en D / 4 (megafonía)')]
# id, bandeja, posición, límite
PASAMUROS = [
    ('PM-01', 'Datos y control', (1369, 575), 'Entrada al sector de la sala CT (CT + CGBT)'),
    ('PM-02', 'Megafonía', (1366, 690), 'Entrada al sector de la sala CT, derivación al CT'),
    ('PM-03', 'Megafonía', (1366, 762), 'Entrada al sector de la sala CT, derivación al CGBT'),
    ('PM-04', 'Datos y control', (1372, 806), 'Salida del sector de la sala CT hacia el sur'),
    ('PM-05', 'Datos y control', (1366, 1195), 'Entrada al sector existente de la sala AT'),
    ('PM-06', 'Megafonía', (1366, 1150), 'Entrada al sector existente de la sala AT'),
    ('PM-07', 'Datos y control', (516, 780), 'Fachada oeste del edificio existente'),
    ('PM-08', 'Megafonía', (516, 716), 'Fachada oeste del edificio existente'),
    ('PM-09', 'Datos y control', (474, 780), 'Fachada este del edificio de bombeo'),
    ('PM-10', 'Megafonía', (474, 716), 'Fachada este del edificio de bombeo'),
    ('PM-11', 'Datos y control', (1372, 1022), 'Bajada a la franja 29–38: solo si AT-01 sigue en alcance'),
]


def traza(ax, tramos, col, lw):
    for tid, _, pts, nuevo, nivel in tramos:
        xs, ys = zip(*pts)
        ax.plot(xs, ys, color=col, lw=lw, ls=(0, (3, 1.5)) if nuevo else '-', solid_capstyle='butt', zorder=5, alpha=0.9)
        mx, my = pts[0] if len(pts) == 2 else pts[1]
        mx, my = (pts[0][0] + pts[-1][0]) / 2, (pts[0][1] + pts[-1][1]) / 2
        ax.text(mx, my, tid, fontsize=5.5, color='white', fontweight='bold', ha='center', va='center', zorder=7,
                bbox=dict(boxstyle='round,pad=0.15', fc=col, ec='none'))


def main():
    fig = plt.figure(figsize=(16.54, 11.69))
    gs = fig.add_gridspec(1, 2, width_ratios=[2.25, 1], wspace=0.02, left=0.01, right=0.995, top=0.93, bottom=0.03)
    ax = fig.add_subplot(gs[0])
    import pymupdf, io
    from PIL import Image
    from plano_camaras_exteriores import oscurecer
    reg = (250, 500, 1730, 1340)
    pix = pymupdf.open(P10)[0].get_pixmap(clip=pymupdf.Rect(*reg), dpi=150)
    ax.imshow(oscurecer(Image.open(io.BytesIO(pix.tobytes('png'))), 1.8), extent=(reg[0], reg[2], reg[3], reg[1]), alpha=0.55)
    ax.set_xlim(reg[0], reg[2]); ax.set_ylim(reg[3], reg[1]); ax.set_xticks([]); ax.set_yticks([]); ax.set_aspect('equal')
    for _, pts in SIN_USO:
        xs, ys = zip(*pts); ax.plot(xs, ys, color=GRIS, lw=3, ls=':', zorder=4)
    traza(ax, DATOS, AZUL, 4.5)
    traza(ax, MEGAF, ROJO, 2.6)
    for (x, y), _ in BAJADAS:
        ax.plot(x, y, marker='o', ms=7, mfc='white', mec='black', mew=1.3, zorder=8)
        ax.plot(x, y, marker='v', ms=3.5, color='black', zorder=9)
    for pid, b, (x, y), _ in PASAMUROS:
        conf = pid == 'PM-11'
        ax.plot(x, y, marker='s', ms=6, mfc='#ffd400' if not conf else 'white', mec='black', mew=1.1, zorder=9)
        ax.text(x + 8, y - 8, pid, fontsize=4.8, fontweight='bold', zorder=10, bbox=dict(boxstyle='round,pad=0.1', fc='white', ec='none', alpha=0.85))
    ax.text(395, 560, 'EDIFICIO\nDE BOMBEO', ha='center', fontsize=7, color='#444444', fontweight='bold')
    ax.text(1295, 530, 'SALA DE\nRACKS', ha='center', fontsize=6, color='#444444', fontweight='bold')
    for x, y, t in ((1520, 640, 'CT'), (1520, 780, 'CGBT'), (1520, 930, 'Franja 29–38'), (1520, 1250, 'ALTA TEMPERATURA')):
        ax.text(x, y, t, ha='center', fontsize=7, color='#444444', fontweight='bold')
    ax.set_title('Recorridos sobre el trazado ICO del PCP (horizontal en P10, subidas y bajadas en P00)', fontsize=8.5, loc='left', color='#1f3f78', fontweight='bold')

    t = fig.add_subplot(gs[1]); t.axis('off'); y = 1.0
    def tx(s, dy=0.019, **k):
        nonlocal y
        t.text(0, y, s, transform=t.transAxes, va='top', **k); y -= dy
    tx('BANDEJAS · COMUNICACIONES Y MEGAFONÍA', fontsize=10, fontweight='bold', color='#1f3f78', dy=0.03)
    t.legend([Line2D([0], [0], color=AZUL, lw=4.5), Line2D([0], [0], color=AZUL, lw=4.5, ls=(0, (3, 1.5))),
              Line2D([0], [0], color=ROJO, lw=2.6), Line2D([0], [0], color=ROJO, lw=2.6, ls=(0, (3, 1.5))),
              Line2D([0], [0], color=GRIS, lw=3, ls=':'),
              Line2D([0], [0], marker='o', mfc='white', mec='black', lw=0, ms=7),
              Line2D([0], [0], marker='s', mfc='#ffd400', mec='black', lw=0, ms=6)],
             ['Voz, datos y control 200 × 100 con separador (reutiliza PCP)', 'Voz, datos y control · tramo nuevo',
              'Megafonía 100 × 60 E90 (reutiliza la bandeja paralela del PCP)', 'Megafonía · tramo nuevo',
              'Tramo del PCP sin uso para estos sistemas', 'Subida / bajada entre P00 y P10', 'Pasamuros EI 60 (uno por bandeja y paso)'],
             loc='upper left', bbox_to_anchor=(0, 0.965), fontsize=6.4, frameon=False, handlelength=2.6)
    y = 0.70
    tx('Criterios', fontsize=8.5, fontweight='bold', dy=0.022)
    for s in ('Voz, datos y control: una bandeja 200 × 100 en todo el recorrido, con separador metálico continuo entre comunicaciones (IT / OT / seguridad) y mangueras de control a muy baja tensión. Ocupación máxima ≈ 46 % (≤ 60 %).',
              'Megafonía: bandeja propia 100 × 60 con sistema E90 acreditado y cable PH120. Ocupación ≤ 10 %.',
              'Separaciones con energía según NRTC y UNE-EN 50174-2: 40 cm a BT y 70 cm a MT en paralelo; 20 cm en cruces.',
              'Pasamuros solo en límites de sector (anejo PCI): sala CT (CT + CGBT, EI 60), sala AT (existente) y edificio de bombeo. La sala de racks no es sector.'):
        for line in _wrap(s, 88): tx(line, fontsize=6.3, dy=0.016)
        y -= 0.006
    y -= 0.01
    tx('Pasamuros', fontsize=8.5, fontweight='bold', dy=0.022)
    for pid, b, _, lim in PASAMUROS:
        tx(f'{pid}  {b}: {lim}', fontsize=6.1, dy=0.0165, color='#777777' if pid == 'PM-11' else 'black')
    y -= 0.01
    tx('A confirmar', fontsize=8.5, fontweight='bold', dy=0.022)
    for s in ('Límites de sector exactos y resistencia de los existentes: anejo de estrategia de sectorización.',
              'Tramo del PCP hacia el suroeste: se puede aprovechar para el control de producción si hace falta.',
              'Posiciones aproximadas sobre el plano ICO del PCP.'):
        tx('•  ' + s, fontsize=6.2, dy=0.017)
    fig.suptitle('PTT4 · Bandejas de voz, datos y control y de megafonía · Recorridos y pasamuros', x=0.01, ha='left', fontsize=13, fontweight='bold', color='#1f3f78')
    for ext in ('pdf', 'png'):
        fig.savefig(f'{OUT}.{ext}', dpi=170 if ext == 'png' else None)

    wb = Workbook(); ws = wb.active; ws.title = 'Tramos'
    ws.append(['Id', 'Bandeja', 'Recorrido', 'Nivel', 'Origen', 'Longitud aprox. (m)'])
    for c in ws[1]: c.font = Font(bold=True, color='FFFFFF'); c.fill = PatternFill('solid', fgColor='1F3F78')
    for lista, nombre in ((DATOS, 'Voz, datos y control 200 × 100'), (MEGAF, 'Megafonía 100 × 60 E90')):
        for tid, rec, pts, nuevo, nivel in lista:
            L = sum(((pts[i + 1][0] - pts[i][0]) ** 2 + (pts[i + 1][1] - pts[i][1]) ** 2) ** 0.5 for i in range(len(pts) - 1)) * 0.0706
            ws.append([tid, nombre, rec, nivel, 'Nuevo' if nuevo else 'Trazado del PCP', round(L, 1)])
    ws2 = wb.create_sheet('Pasamuros')
    ws2.append(['Id', 'Bandeja', 'Límite atravesado', 'Resistencia'])
    for c in ws2[1]: c.font = Font(bold=True, color='FFFFFF'); c.fill = PatternFill('solid', fgColor='1F3F78')
    for pid, b, _, lim in PASAMUROS:
        ws2.append([pid, b, lim, 'EI 60 (a confirmar en límites existentes)'])
    for w_, ws_ in ((None, ws), (None, ws2)):
        for col, wd in zip('ABCDEF', (7, 30, 60, 10, 18, 14)): ws_.column_dimensions[col].width = wd
    wb.save(f'{OUT}.xlsx')
    print('ok', OUT)


def _wrap(s, n):
    out, line = [], ''
    for w in s.split():
        if len(line) + len(w) + 1 > n: out.append(line); line = w
        else: line = (line + ' ' + w).strip()
    return out + [line]


if __name__ == '__main__':
    main()
