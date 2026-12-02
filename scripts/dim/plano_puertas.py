# -*- coding: utf-8 -*-
"""Plano de trabajo A3 de control de accesos por puerta (P00), sobre el ICO P00-0301 del PCP.

Uso interno, para BIM. Las puertas y su equipamiento salen de build_inventario.PUERTAS;
aquí solo se fija su posición en el plano (coordenadas en puntos PDF del A1 original).
Salida: datos/salida/PTT4_Plano_puertas_accesos_P00.pdf y .png
"""
import io, sys
from pathlib import Path
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import pymupdf
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).parent))
from build_inventario import PUERTAS  # noqa: E402
from plano_camaras_exteriores import oscurecer  # noqa: E402

PDF = ROOT / 'planos/pdf_instalaciones/PTT4-AYEL-PCP-GEN-PL-INS-ICO-P00-0301-V00-DISTRIBUCION.pdf'
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / 'datos/salida/PTT4_Plano_puertas_accesos_P00'

# Posición de cada puerta (centro del hueco) y desplazamiento de la etiqueta, en puntos PDF
POS = {
    'BOM-01': ((286, 670), (-45, -35)), 'BOM-02': ((472, 702), (40, 30)),
    'RAC-01': ((1250, 612), (-50, 20)), 'RAC-02': ((1300, 537), (0, -30)),
    'CT-02': ((1487, 537), (0, -30)), 'CT-03': ((1680, 678), (32, -10)),
    'CT-04': ((1356, 700), (-50, -12)), 'CT-05': ((1598, 714), (0, -30)),
    'CGBT-01': ((1680, 746), (32, 12)), 'CGBT-02': ((1356, 742), (-50, 12)),
    'AT-01': ((1682, 932), (32, 0)), 'AT-02': ((1652, 1052), (-45, -25)),
    'AT-03': ((1682, 1188), (32, 0)), 'AT-04': ((1360, 1210), (-50, 0)),
}
VENTANAS = {  # recorte, rótulo
    'bom': ((240, 520, 540, 830), 'Sala de bombas (P00) · ejes A–D / 1–6'),
    'der': ((1210, 500, 1730, 1335), 'Sala de racks, CT, CGBT y alta temperatura (P00) · ejes K–P / 20–48'),
}
VERDE, AMBAR = '#1b7f3b', '#d98a00'
EQUIPO = {
    'A': ['Lector de tarjeta multitecnología (OSDP), exterior, a 1,20 m',
          'Cerradura electromecánica con REX integrado (sin electroimán ni pulsador)',
          'Manilla interior de salida libre UNE-EN 179 (barra UNE-EN 1125 si la exige el CTE)',
          'Contacto magnético por hoja, 2 circuitos aislados (UCA + intrusión)',
          'Cámara domo interior enfrentada a la puerta',
          'Cableado a su UCA; liberación por incendio desde el módulo de la UCA'],
    'B': ['Cilindro electrónico de llave electrónica (tipo Locken), apertura solo desde fuera',
          'Manilla interior de salida libre (antipánico)',
          'Contacto magnético por hoja (intrusión)'],
}


def recorte(box, dpi=220):
    pag = pymupdf.open(PDF)[0]
    pix = pag.get_pixmap(clip=pymupdf.Rect(*box), dpi=dpi)
    return Image.open(io.BytesIO(pix.tobytes('png')))


def ventana(ax, clave):
    (x0, y0, x1, y1), titulo = VENTANAS[clave]
    ax.imshow(oscurecer(recorte((x0, y0, x1, y1))), extent=(x0, x1, y1, y0))
    ax.set_xlim(x0, x1); ax.set_ylim(y1, y0); ax.set_xticks([]); ax.set_yticks([])
    ax.set_title(titulo, fontsize=8, loc='left', color='#1f3f78', fontweight='bold')
    for p in PUERTAS:
        if p[0] not in POS: continue
        (x, y), (dx, dy) = POS[p[0]]
        if not (x0 <= x <= x1 and y0 <= y <= y1): continue
        c = VERDE if p[7] == 'A' else AMBAR
        ax.add_patch(Rectangle((x - 7, y - 7), 14, 14, fc='none', ec=c, lw=1.8))
        etiqueta = p[0] + (f'\n{p[8]}' if p[8] else '')
        ax.annotate(etiqueta, (x, y), (x + dx, y + dy), fontsize=6.5, color='white', fontweight='bold',
                    ha='center', va='center', bbox=dict(boxstyle='round,pad=0.25', fc=c, ec='none'),
                    arrowprops=dict(arrowstyle='-', color=c, lw=1))


def tabla(ax):
    ax.axis('off')
    y = 1.0
    def txt(s, dy=0.022, **k):
        nonlocal y
        ax.text(0, y, s, transform=ax.transAxes, va='top', **k); y -= dy
    txt('CONTROL DE ACCESOS POR PUERTA · P00', fontsize=10, fontweight='bold', color='#1f3f78', dy=0.035)
    for tipo, color, nombre in (('A', VERDE, 'Puerta exterior · con lector'), ('B', AMBAR, 'Puerta interior · con llave electrónica')):
        ax.add_patch(Rectangle((0, y - 0.016), 0.03, 0.016, transform=ax.transAxes, fc=color))
        ax.text(0.045, y, nombre, transform=ax.transAxes, va='top', fontsize=8, fontweight='bold', color=color)
        y -= 0.026
        for e in EQUIPO[tipo]:
            txt('•  ' + e, fontsize=6.6, dy=0.019)
        y -= 0.012
    txt('Puertas', fontsize=8.5, fontweight='bold', dy=0.024)
    cols = (0, 0.13, 0.36, 0.47, 0.57)
    for c, h in zip(cols, ('Puerta', 'Comunica con', 'Hojas', 'Tipo', 'UCA')):
        ax.text(c, y, h, transform=ax.transAxes, va='top', fontsize=6.8, fontweight='bold')
    y -= 0.02
    for p in PUERTAS:
        if p[0] not in POS: continue
        color = VERDE if p[7] == 'A' else AMBAR
        vals = (p[0], p[3].split(' (')[0][:22], str(p[4] or ''), 'Lector' if p[7] == 'A' else 'Llave elec.', p[8] or '—')
        for c, v in zip(cols, vals):
            ax.text(c, y, v, transform=ax.transAxes, va='top', fontsize=6.6, color=color if c == 0 else 'black')
        y -= 0.018
    y -= 0.012
    a = [p for p in PUERTAS if p[7] == 'A' and p[0] in POS]
    b = [p for p in PUERTAS if p[7] == 'B' and p[0] in POS]
    ucas = sorted({p[8] for p in a})
    hojas = sum((p[4] or 1) for p in a + b)
    txt('Resumen', fontsize=8.5, fontweight='bold', dy=0.024)
    for s in (f'{len(a)} puertas con lector · {len(ucas)} UCA de 4 puertas ({", ".join(ucas)}), en pared junto a sus puertas',
              f'{len(b)} puertas con llave electrónica · estación de carga de llaves en la sala de racks',
              f'{hojas} contactos magnéticos (uno por hoja) · {len(a)} cámaras enfrentadas a puertas con lector',
              'Sótano de bombas: puertas de galería con llave electrónica y cámara interior enfrentada (sin plano)',
              'Base: plano ICO P00-0301 del PCP. Posiciones aproximadas; arquitectura dibuja separada la sala de racks.',
              'Los símbolos de seguridad del PCP que se ven de fondo (UCA, cerraduras, contactos) quedan anulados por este plano.'):
        txt('•  ' + s, fontsize=6.6, dy=0.02)


def main():
    fig = plt.figure(figsize=(16.54, 11.69))  # A3 apaisado
    gs = fig.add_gridspec(2, 3, width_ratios=[0.9, 1.15, 1.25], height_ratios=[1, 0.62], wspace=0.04, hspace=0.06,
                          left=0.02, right=0.99, top=0.95, bottom=0.03)
    ventana(fig.add_subplot(gs[0, 0]), 'bom')
    ventana(fig.add_subplot(gs[:, 1]), 'der')
    tabla(fig.add_subplot(gs[:, 2]))
    nota = fig.add_subplot(gs[1, 0]); nota.axis('off')
    nota.text(0, 0.95, 'Nueva Planta Térmica T4 · PCD Comunicaciones y Seguridad\nPlano de trabajo para BIM: equipamiento de control de accesos e intrusión por puerta.\n'
              'Recuadro verde: puerta con lector. Recuadro ámbar: puerta con llave electrónica.\nEtiqueta: identificador de puerta y UCA a la que se cablea.',
              fontsize=7.5, va='top', color='#333333')
    fig.suptitle('PTT4 · Control de accesos por puerta · Planta baja (P00)', x=0.02, ha='left', fontsize=13, fontweight='bold', color='#1f3f78')
    for ext in ('pdf', 'png'):
        fig.savefig(f'{OUT}.{ext}', dpi=170 if ext == 'png' else None)
    print('ok', OUT)


if __name__ == '__main__':
    main()
