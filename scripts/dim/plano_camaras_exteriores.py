# -*- coding: utf-8 -*-
"""Plano de trabajo A3 de cámaras exteriores (bullet) con posición y cono de visión.

Posiciones y sentidos dados por el usuario el 01/12/2026 (croquis en planos/alcance/).
Cámara de referencia CE4: 5 MP, H = 2.592 px, sensor 5,18 mm de anchura, varifocal 3,0–8,5 mm
(81,7° a 33,9°). Densidad objetivo en perímetro: 80 px/m. Escala del plano: 1:200 sobre A1
(1 punto PDF = 0,0706 m). El patio vallado no está en el PCP: se dibuja con el fondo indicado.
Salida: datos/salida/PTT4_Plano_camaras_exteriores.pdf/.png y tabla en .xlsx
"""
import io, math, sys
from pathlib import Path
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge, Rectangle, Circle, Polygon, Arc
import pymupdf
from PIL import Image
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment

ROOT = Path(__file__).resolve().parents[2]
PDF = ROOT / 'planos/pdf_instalaciones/PTT4-AYEL-PCP-GEN-PL-INS-ICO-P00-0301-V00-DISTRIBUCION.pdf'
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / 'datos/salida/PTT4_Plano_camaras_exteriores'

M_PT = 0.0706                     # metros por punto PDF (1:200 en A1)
H_PX, SENSOR_MM = 2592, 5.18
TH_MIN, TH_MAX = 33.9, 81.7       # grados
D_OBJ = 80                        # px/m
FRANJA_M = 8.0                    # anchura de la franja perimetral vigilada junto a la fachada (m)
FONDO_PATIO_M = 16.0              # a confirmar (medido sobre el croquis)
RACK = (1300, 580)                # rack en la sala de racks
LIM_CABLE = 90                    # m de enlace permanente (CE4 N5)

# Contorno de fachadas (puntos PDF)
BOM = dict(O=283, E=474, N=536, S=810)          # sala de bombas: A–D / 1–6
EDI = dict(K=1245, P=1685, N=534, S=1324)       # fachadas norte (fila 20), sur (fila 48) y este (P)
PAT_E = EDI['P'] + FONDO_PATIO_M / M_PT          # vallado este del patio

# id, zona, montaje, altura (m), posición, punto objetivo, normal exterior (None = sin desvío), nota
CAMARAS = [
    ('CE-01', 'Bombas', 'Fachada', 4.5, (BOM['O'], BOM['S']), (BOM['O'], BOM['N']), (-1, 0), 'Fachada oeste desde la esquina A/6'),
    ('CE-02', 'Bombas', 'Fachada', 4.5, (BOM['O'], BOM['S']), (BOM['E'], BOM['S']), (0, 1), 'Fachada sur desde la esquina A/6'),
    ('CE-03', 'Bombas', 'Fachada', 4.5, (BOM['O'], BOM['N']), (BOM['O'], BOM['S']), (-1, 0), 'Fachada oeste desde la esquina A/1'),
    ('CE-04', 'Bombas', 'Fachada', 4.5, (BOM['O'], BOM['N']), (BOM['E'], BOM['N']), (0, -1), 'Fachada norte desde la esquina A/1'),
    ('CE-05', 'Bombas', 'Fachada', 4.5, (BOM['E'], BOM['S']), (BOM['O'], BOM['S']), (0, 1), 'Fachada sur desde la esquina D/6'),
    ('CE-06', 'Bombas', 'Fachada', 4.5, (BOM['E'], BOM['S']), (BOM['E'], BOM['N']), (1, 0), 'Fachada este desde la esquina D/6'),
    ('CE-07', 'Bombas', 'Fachada', 4.5, (BOM['E'], BOM['N']), (BOM['E'], BOM['S']), (1, 0), 'Fachada este desde la esquina D/1'),
    ('CE-08', 'Bombas', 'Fachada', 4.5, (BOM['E'], BOM['N']), (BOM['O'], BOM['N']), (0, -1), 'Fachada norte desde la esquina D/1'),
    ('CE-09', 'Fachada norte', 'Fachada', 4.5, (EDI['K'], EDI['N']), (EDI['P'], EDI['N']), (0, -1), 'Fachada norte (fila 20) desde K'),
    ('CE-10', 'Fachada norte', 'Fachada', 4.5, (EDI['P'], EDI['N']), (EDI['K'], EDI['N']), (0, -1), 'Fachada norte (fila 20) desde la esquina P/20'),
    ('CE-11', 'Fachada sur', 'Fachada', 4.5, (EDI['K'], EDI['S']), (EDI['P'], EDI['S']), (0, 1), 'Fachada sur (fila 48) desde K'),
    ('CE-12', 'Fachada sur', 'Fachada', 4.5, (EDI['P'], EDI['S']), (EDI['K'], EDI['S']), (0, 1), 'Fachada sur (fila 48) desde la esquina P/48'),
    ('CE-13', 'Patio', 'Fachada', 4.5, (EDI['P'], EDI['N']), (PAT_E, EDI['S']), None, 'Patio en diagonal desde la esquina P/20'),
    ('CE-14', 'Patio', 'Fachada', 4.5, (EDI['P'], EDI['S']), (PAT_E, EDI['N']), None, 'Patio en diagonal desde la esquina P/48'),
    ('CE-15', 'Patio', 'Báculo', 6.0, (PAT_E, EDI['S']), (EDI['P'], EDI['N']), None, 'Patio en diagonal desde la esquina sureste del vallado'),
    ('CE-16', 'Patio', 'Báculo', 6.0, (PAT_E, EDI['N']), (EDI['P'], EDI['S']), None, 'Patio en diagonal desde la esquina noreste del vallado'),
]


def calc(c):
    _, zona, montaje, h, p, t, n, _ = c
    dist = math.dist(p, t) * M_PT
    # En el patio cada diagonal se vigila desde sus dos extremos: cada cámara cubre la mitad con margen
    alcance = dist * 0.55 if zona == 'Patio' else dist
    th = math.degrees(2 * math.atan(H_PX / (2 * D_OBJ * alcance)))   # el más abierto que da 80 px/m
    if n:  # fachada: basta con abrir lo necesario para la franja perimetral al final del tramo
        th = min(th, math.degrees(2 * math.atan(FRANJA_M / (2 * alcance))))
    th = max(TH_MIN, min(TH_MAX, th))
    f = (SENSOR_MM / 2) / math.tan(math.radians(th / 2))
    dens = H_PX / (2 * alcance * math.tan(math.radians(th / 2)))
    dens_fin = H_PX / (2 * dist * math.tan(math.radians(th / 2)))
    dx, dy = t[0] - p[0], t[1] - p[1]; L = math.hypot(dx, dy); d = (dx / L, dy / L)
    if n:  # gira el eje para que el borde del cono vaya pegado a la fachada, hacia fuera
        s, co = math.sin(math.radians(th / 2)), math.cos(math.radians(th / 2))
        d = (d[0] * co + n[0] * s, d[1] * co + n[1] * s)
    ang = math.degrees(math.atan2(-d[1], d[0]))  # ángulo en ejes con y hacia abajo invertido
    extra = 10 if zona == 'Bombas' else 0          # subida y bajada por la bandeja de P10
    cable = (abs(p[0] - RACK[0]) + abs(p[1] - RACK[1])) * M_PT * 1.10 + 6 + h + extra
    return dict(dist=dist, alcance=alcance, th=th, f=f, dens=dens, dens_fin=dens_fin, ang=ang, cable=cable)


def oscurecer(im, k=2.6):
    """Refuerza las líneas grises del plano: cada píxel se aleja del blanco k veces."""
    return im.convert('RGB').point(lambda v: max(0, int(255 - (255 - v) * k)))


def fondo(ax, box, dpi=200):
    x0, y0, x1, y1 = box
    pag = pymupdf.open(PDF)[0]
    xr = min(x1, 1865)  # a partir de aquí está el cajetín del plano
    pix = pag.get_pixmap(clip=pymupdf.Rect(x0, y0, xr, y1), dpi=dpi)
    ax.imshow(oscurecer(Image.open(io.BytesIO(pix.tobytes('png')))), extent=(x0, xr, y1, y0))
    ax.set_xlim(x0, x1); ax.set_ylim(y1, y0); ax.set_xticks([]); ax.set_yticks([]); ax.set_aspect('equal')


def simbolo(ax, x, y, a, col):
    """Bullet visto en planta: cuerpo rectangular + visera, orientado según el eje a (rad)."""
    ca, sa = math.cos(a), math.sin(a)
    def rot(pts): return [(x + u * ca - v * sa, y + u * sa + v * ca) for u, v in pts]
    ax.add_patch(Polygon(rot([(-9, -4.5), (7, -4.5), (7, 4.5), (-9, 4.5)]), fc=col, ec='black', lw=0.7, zorder=7))
    ax.add_patch(Polygon(rot([(7, -3), (12, -6), (12, 6), (7, 3)]), fc='black', ec='black', lw=0.5, zorder=7))
    ax.add_patch(Polygon(rot([(-12, -1.5), (-9, -1.5), (-9, 1.5), (-12, 1.5)]), fc='#555555', ec='none', zorder=7))  # soporte


def dibuja(ax, zonas):
    for c in CAMARAS:
        if c[1] not in zonas: continue
        k = calc(c); p, t = c[4], c[5]
        # separa del vértice las dos cámaras de una misma esquina, desplazándolas hacia lo que vigilan
        dx, dy = t[0] - p[0], t[1] - p[1]; L = math.hypot(dx, dy)
        x, y = p[0] + 9 * dx / L, p[1] + 9 * dy / L
        R = k['alcance'] / M_PT
        col = '#c0392b' if c[2] == 'Báculo' else '#1f6fb4'
        a0 = -k['ang']                      # ángulo del eje en coordenadas del plano (y hacia abajo)
        a = math.radians(a0)
        ax.add_patch(Wedge((x, y), R, a0 - k['th'] / 2, a0 + k['th'] / 2, fc=col, alpha=0.06, ec='none', zorder=2))
        for s in (-1, 1):                   # bordes del cono
            b = math.radians(a0 + s * k['th'] / 2)
            ax.plot([x, x + R * math.cos(b)], [y, y + R * math.sin(b)], color=col, lw=0.9, ls=(0, (4, 2)), zorder=3)
        ax.add_patch(Arc((x, y), 2 * R, 2 * R, theta1=a0 - k['th'] / 2, theta2=a0 + k['th'] / 2, color=col, lw=0.9, zorder=3))
        fl = 0.35 if c[6] else 0.45
        ax.annotate('', (x + fl * R * math.cos(a), y + fl * R * math.sin(a)), (x, y), zorder=6,
                    arrowprops=dict(arrowstyle='-|>,head_length=0.8,head_width=0.45', color=col, lw=2.4))
        simbolo(ax, x, y, a, col)
        ax.annotate(c[0], (x, y), (p[0] - 22 * dx / L, p[1] - 22 * dy / L), fontsize=6.3, fontweight='bold',
                    color='white', ha='center', va='center', zorder=8,
                    bbox=dict(boxstyle='round,pad=0.2', fc=col, ec='black', lw=0.5))


def main():
    fig = plt.figure(figsize=(16.54, 11.69))
    gs = fig.add_gridspec(1, 3, width_ratios=[0.95, 1.05, 1.0], wspace=0.03, left=0.015, right=0.99, top=0.92, bottom=0.03)
    a1 = fig.add_subplot(gs[0]); fondo(a1, (40, 330, 720, 1020)); dibuja(a1, {'Bombas'})
    a1.set_title('Sala de bombas · 8 bullets en fachada', fontsize=8.5, loc='left', color='#1f3f78', fontweight='bold')
    a2 = fig.add_subplot(gs[1]); fondo(a2, (1150, 440, 1990, 1400))
    a2.add_patch(Rectangle((EDI['P'], EDI['N']), PAT_E - EDI['P'], EDI['S'] - EDI['N'], fc='#fff6e5', ec='#c0392b', lw=1.2, ls='--', zorder=0.5))
    a2.text((EDI['P'] + PAT_E) / 2, (EDI['N'] + EDI['S']) / 2, f'PATIO DE INSTALACIONES\nVALLADO\n(fondo ≈ {FONDO_PATIO_M:.0f} m,\na confirmar)',
            rotation=90, ha='center', va='center', fontsize=7, color='#c0392b')
    dibuja(a2, {'Fachada norte', 'Fachada sur', 'Patio'})
    a2.set_title('Racks, CT, CGBT, alta temperatura y patio · 8 bullets', fontsize=8.5, loc='left', color='#1f3f78', fontweight='bold')

    t = fig.add_subplot(gs[2]); t.axis('off')
    y = 1.0
    def tx(s, x=0, dy=0.02, **k):
        nonlocal y
        t.text(x, y, s, transform=t.transAxes, va='top', **k); y -= dy
    tx('CÁMARAS EXTERIORES (BULLET)', fontsize=10, fontweight='bold', color='#1f3f78', dy=0.03)
    tx('Cámara de referencia: 5 MP, varifocal 3,0–8,5 mm, IR. Objetivo 80 px/m (perímetro y fachadas).', fontsize=6.6, dy=0.017)
    tx('Flecha: eje de visión. Cono: ángulo y alcance. Fachadas: franja perimetral de 8 m, vista desde los dos extremos. Azul: fachada · Rojo: báculo.', fontsize=6.6, dy=0.03)
    cols = (0, 0.1, 0.25, 0.34, 0.44, 0.53, 0.62, 0.73, 0.85)
    for c, h in zip(cols, ('Id', 'Montaje', 'Alt. m', 'Dist. m', 'Ángulo', 'Focal', 'px/m', 'px/m fin', 'Cable m')):
        t.text(c, y, h, transform=t.transAxes, va='top', fontsize=6.4, fontweight='bold')
    y -= 0.019
    filas = []
    for c in CAMARAS:
        k = calc(c); filas.append((c, k))
        alerta = k['cable'] > LIM_CABLE
        vals = (c[0], c[2], f"{c[3]:.1f}", f"{k['dist']:.0f}", f"{k['th']:.0f}°", f"{k['f']:.1f} mm",
                f"{k['dens']:.0f}", f"{k['dens_fin']:.0f}", f"{k['cable']:.0f}" + (' !' if alerta else ''))
        for cc, v in zip(cols, vals):
            t.text(cc, y, v, transform=t.transAxes, va='top', fontsize=6.3,
                   color='#c0392b' if (alerta and cc == cols[-1]) else 'black')
        y -= 0.0165
    y -= 0.015
    largas = [c[0] for c, k in filas if k['cable'] > LIM_CABLE]
    tx('Notas', fontsize=8.5, fontweight='bold', dy=0.022)
    for s in ('«Dist.»: distancia al punto que cubre. En el patio cada diagonal se vigila desde sus dos extremos,',
              '   así que cada cámara garantiza 80 px/m hasta algo más de la mitad; «px/m fin» es la densidad en la esquina opuesta.',
              '«Cable»: estimación hasta el rack por recorrido ortogonal +10 %, con subidas y bajadas.',
              f'!  Superan los {LIM_CABLE} m de enlace permanente: {", ".join(largas) if largas else "ninguna"}.',
              '   Solución: CE-01 a CE-08 al armario de seguridad de bombas; CE-12, CE-14 y CE-15 con conversor de medios y fibra desde R02.',
              'Alturas por defecto (fachada 4,5 m, báculo 6 m) a confirmar con arquitectura.',
              'Los equipos del patio pueden tapar visuales: revisar con su implantación.',
              'Patio sin dibujar en el PCP: posición y fondo según croquis del usuario.'):
        tx('•  ' + s if not s.startswith(('   ', '!')) else s, fontsize=6.5, dy=0.0185)
    fig.suptitle('PTT4 · Cámaras exteriores · Posición y cono de visión · Planta baja (P00)', x=0.015, ha='left',
                 fontsize=13, fontweight='bold', color='#1f3f78')
    for ext in ('pdf', 'png'):
        fig.savefig(f'{OUT}.{ext}', dpi=170 if ext == 'png' else None)

    wb = Workbook(); ws = wb.active; ws.title = 'Cámaras exteriores'
    ws.append(['Id', 'Zona', 'Montaje', 'Altura (m)', 'Descripción', 'Distancia al punto cubierto (m)', 'Alcance a 80 px/m (m)',
               'Ángulo horizontal (°)', 'Focal (mm)', 'Densidad en alcance (px/m)', 'Densidad en punto final (px/m)',
               'Cable estimado al rack (m)', f'> {LIM_CABLE} m'])
    for c in ws[1]: c.font = Font(bold=True, color='FFFFFF'); c.fill = PatternFill('solid', fgColor='1F3F78'); c.alignment = Alignment(wrap_text=True)
    for c, k in filas:
        ws.append([c[0], c[1], c[2], c[3], c[7], round(k['dist'], 1), round(k['alcance'], 1), round(k['th'], 1), round(k['f'], 1),
                   round(k['dens']), round(k['dens_fin']), round(k['cable']), 'Sí' if k['cable'] > LIM_CABLE else ''])
    for col, w in zip('ABCDEFGHIJKLM', (8, 14, 10, 9, 44, 14, 12, 11, 9, 13, 13, 13, 8)): ws.column_dimensions[col].width = w
    wb.save(f'{OUT}.xlsx')
    print('ok', OUT, 'largas:', largas)


if __name__ == '__main__':
    main()
