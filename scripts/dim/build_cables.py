# -*- coding: utf-8 -*-
"""Listado de cables por tramo y ocupación de bandejas: voz y datos, control (BMS/SCI) y megafonía.

Criterios CE4: K1 datos 200×60 con separadores por dominio; K3 ocupación = Σ n·π·d²/4 frente a la
sección útil, Cat 6A a 7,5 mm (comprobado a 8,0 mm), FO 10 mm; K2 ocupación ≤ 60 %; K4 control
100×400 independiente; K5 megafonía 100×60 E90 dedicada con PH120.
Tramos sobre el recorrido de bandeja ICO del PCP (planos ICO P00-0301 y P10-0302).
Salida: datos/salida/PTT4_Cables_y_bandejas.xlsx
"""
import math, sys
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment

ROOT = Path(__file__).resolve().parents[2]
OUT = sys.argv[1] if len(sys.argv) > 1 else str(ROOT / 'datos/salida/PTT4_Cables_y_bandejas.xlsx')

# Tipos de cable: diámetro de cálculo (mm)
D = {'Cat6A': 7.5, 'FO': 10.0, 'Lector': 6.0, 'Cerradura': 7.0, 'Detector': 5.0, 'Sirena': 7.0, 'Bus': 7.0,
     'PH120': 8.5, 'Analógica': 7.5, 'Manguera12': 15.0}
A = lambda t: math.pi * D[t] ** 2 / 4

TRAMOS = {
    'T1': 'Salida de la sala de racks y subida a P10 (tramo común)',
    'T2': 'P10 hacia bombas (bajada a P00 en D / 4–5)',
    'T3': 'P10 eje M, desde la sala de racks hasta la derivación al CT / CGBT',
    'T4': 'Bajada al CT / CGBT (O / 25, 3,195 m) y recorrido en el CT y el CGBT',
    'T5': 'P10 eje M hacia el sur y bajada a alta temperatura (M / 38)',
    'T6': 'Fachada norte desde la sala de racks (tubo) hasta la esquina P/20',
    'T7': 'Interior del edificio de bombas, desde su armario',
}

# (descripción, tipo de cable, nº de cables, recorrido)
DATOS = [
    # Sala de racks (local, solo T1 si sale)
    ('Troncales de fibra a la RMS (IT, OT y seguridad)', 'FO', 3, ['T1']),
    ('Fibra de seguridad al armario de bombas', 'FO', 1, ['T1', 'T2']),
    ('Fibra OT a los cuadros del SCI en bombas (CCI-01A y CCI-03)', 'FO', 1, ['T1', 'T2']),
    ('Minidomos de la sala de racks (2 × toma doble)', 'Cat6A', 4, []),
    ('Toma doble IT de la sala de racks', 'Cat6A', 2, []),
    # CT / CGBT
    ('Minidomos CT y CGBT (6 × toma doble)', 'Cat6A', 12, ['T1', 'T3', 'T4']),
    ('UCA-2', 'Cat6A', 1, ['T1', 'T3', 'T4']),
    ('Tomas dobles IT del CT y del CGBT (teléfono en la 2.ª boca)', 'Cat6A', 4, ['T1', 'T3', 'T4']),
    ('Enlaces OT a CCI-02 (sala BT) y armario de control del CT', 'Cat6A', 2, ['T1', 'T3', 'T4']),
    ('Bus de intrusión al módulo de 8 entradas del CT / CGBT', 'Bus', 1, ['T1', 'T3', 'T4']),
    ('Accesos: lector + cerradura + contacto de RAC-02, CT-02, CT-03 y CGBT-01 (desde UCA-2)', 'Lector', 4, ['T4']),
    ('', 'Cerradura', 4, ['T4']),
    ('Contactos de puerta (incluidas las de llave electrónica) y volumétricos VD-04 a VD-10', 'Detector', 14, ['T4']),
    ('Sirena SI-02', 'Sirena', 1, ['T4']),
    # Alta temperatura y patio sur
    ('Minidomos de alta temperatura y franja (4 × toma doble)', 'Cat6A', 8, ['T1', 'T3', 'T5']),
    ('UCA-3', 'Cat6A', 1, ['T1', 'T3', 'T5']),
    ('Toma doble IT de alta temperatura', 'Cat6A', 2, ['T1', 'T3', 'T5']),
    ('Enlace OT a CCI-01C (sala AT)', 'Cat6A', 1, ['T1', 'T3', 'T5']),
    ('Bullet CE-11 (fachada sur)', 'Cat6A', 1, ['T1', 'T3', 'T5']),
    ('Fibras a las cajas de conversor (P/48 y báculo)', 'FO', 2, ['T1', 'T3', 'T5']),
    ('Bus de intrusión al módulo de 8 entradas de alta temperatura', 'Bus', 1, ['T1', 'T3', 'T5']),
    ('Accesos: lector + cerradura de AT-01 y AT-03 (desde UCA-3)', 'Lector', 2, ['T5']),
    ('', 'Cerradura', 2, ['T5']),
    ('Contactos de puerta y volumétricos VD-11 a VD-14, teclado TE-04', 'Detector', 10, ['T5']),
    ('Sirenas SI-03 y SE-02', 'Sirena', 2, ['T5']),
    # Fachada norte y patio norte
    ('Bullets CE-09, CE-10, CE-13 y CE-16 (báculo, por canalización enterrada)', 'Cat6A', 4, ['T1', 'T6']),
    # Bombas, desde su armario
    ('Bullets de bombas CE-01 a CE-08', 'Cat6A', 8, ['T7']),
    ('Minidomos de bombas y escalera (4 × toma doble)', 'Cat6A', 8, ['T7']),
    ('UCA-1 y módulo IP de intrusión', 'Cat6A', 2, ['T7']),
    ('Accesos: lector + cerradura de BOM-01 y BOM-02', 'Lector', 2, ['T7']),
    ('', 'Cerradura', 2, ['T7']),
    ('Contactos (3 hojas) y volumétricos VD-01 y VD-02, teclado TE-01', 'Detector', 6, ['T7']),
    ('Sirenas SI-01 y SE-01', 'Sirena', 2, ['T7']),
]

# Megafonía: líneas A/B por zona (PH120 2 × 1,5)
MEG = [('Z1 Bombas planta baja, líneas A y B', 2, ['T1', 'T2', 'T7']), ('Z2 Bombas sótano, líneas A y B', 2, ['T1', 'T2', 'T7']),
       ('Z3 Sala de racks, línea A', 1, []), ('Z4 CT, líneas A y B', 2, ['T1', 'T3', 'T4']),
       ('Z5 CGBT, líneas A y B', 2, ['T1', 'T3', 'T4']), ('Z6 Alta temperatura, líneas A y B', 2, ['T1', 'T3', 'T5'])]

# Control (SCI): señales físicas por cuadro según el anejo SCI v1 (pendiente de re-recuento con el Apéndice 8)
# cuadro, zona, EA, ED, SA, SD, equipos integrados por comunicaciones (estimado)
SCI = [('CCI-01A', 'Edificio anejo (sala de bombas)', 20, 10, 1, 10, 10),
       ('CCI-01B', 'Sala de frío', 55, 46, 20, 41, 11),
       ('CCI-01C', 'Sala de alta temperatura', 93, 39, 6, 32, 13),
       ('CCI-01D', 'Aerotermia', 42, 126, 0, 126, 70),
       ('CCI-01E', 'Planta primera', 16, 16, 4, 12, 6),
       ('CCI-01F', 'Producción existente', 90, 69, 20, 48, 24)]

H = Font(bold=True, color='FFFFFF'); HF = PatternFill('solid', fgColor='1F3F78'); B = Font(bold=True)
Y = PatternFill('solid', fgColor='FFF2CC'); WR = Alignment(wrap_text=True, vertical='top')
ROJO = PatternFill('solid', fgColor='F8CBAD'); VERDE = PatternFill('solid', fgColor='E2EFDA')


def cab(ws, cols, anchos):
    ws.append(cols)
    for c in ws[ws.max_row]: c.font = H; c.fill = HF; c.alignment = WR
    for i, w in enumerate(anchos): ws.column_dimensions[chr(65 + i)].width = w


def ocupacion(lista, util):
    filas = []
    for t, nombre in TRAMOS.items():
        sel = [(d, ty, n) for d, ty, n, rec in lista if t in rec]
        if not sel: continue
        area = sum(n * A(ty) for _, ty, n in sel)
        area8 = sum(n * (math.pi * 8 ** 2 / 4 if ty == 'Cat6A' else A(ty)) for _, ty, n in sel)
        ncab = sum(n for _, _, n in sel)
        filas.append((t, nombre, ncab, area, area / util, area8 / util))
    return filas


def main():
    wb = Workbook()
    # ------------------------------------------------------------ DATOS
    ws = wb.active; ws.title = 'Datos_cables'
    cab(ws, ['Cables', 'Tipo', 'Ø cálculo (mm)', 'Nº', 'Sección (mm²)'] + list(TRAMOS), [62, 11, 10, 6, 11] + [6] * len(TRAMOS))
    for d, ty, n, rec in DATOS:
        ws.append([d, ty, D[ty], n, round(n * A(ty))] + ['●' if t in rec else '' for t in TRAMOS])
    ws.append([]); ws.append(['Los cables de accesos e intrusión van en la sección de seguridad de la bandeja, con separador.'])
    ws2 = wb.create_sheet('Datos_ocupacion')
    cab(ws2, ['Tramo', 'Recorrido', 'Cables', 'Sección ocupada (mm²)', 'Ocupación 200×60 (Cat 6A a 7,5 mm)', 'Ocupación (Cat 6A a 8 mm)', 'Cumple ≤ 60 %'], [7, 60, 8, 14, 16, 16, 10])
    for t, nombre, ncab, area, oc, oc8 in ocupacion(DATOS, 200 * 60):
        ws2.append([t, nombre, ncab, round(area), oc, oc8, 'Sí' if oc8 <= 0.6 else 'No'])
        for c in (5, 6): ws2.cell(ws2.max_row, c).number_format = '0.0%'
        ws2.cell(ws2.max_row, 7).fill = VERDE if oc8 <= 0.6 else ROJO
    ws2.append([]); ws2.append(['Bandeja metálica perforada 200 × 60 con separadores por dominio (IT, OT, seguridad). Sección útil 12.000 mm².'])
    ws2.append(['Fuera del alcance de la bandeja: tramos de fachada y patio en tubo (T6) y canalización enterrada al báculo.'])
    # ------------------------------------------------------------ MEGAFONÍA
    ws3 = wb.create_sheet('Megafonia_bandeja')
    cab(ws3, ['Línea', 'Cables PH120 2 × 1,5', 'Ø cálculo (mm)'] + list(TRAMOS), [44, 12, 10] + [6] * len(TRAMOS))
    for d, n, rec in MEG:
        ws3.append([d, n, D['PH120']] + ['●' if t in rec else '' for t in TRAMOS])
    ws3.append([])
    ws3.append(['Tramo', 'Recorrido', 'Cables', 'Sección ocupada (mm²)', 'Ocupación 100 × 60 E90', 'Cumple ≤ 60 %'])
    for c in ws3[ws3.max_row]: c.font = B
    lista = [(d, 'PH120', n, rec) for d, n, rec in MEG]
    for t, nombre, ncab, area, oc, _ in ocupacion(lista, 100 * 60):
        ws3.append([t, nombre, ncab, round(area), oc, 'Sí' if oc <= 0.6 else 'No'])
        ws3.cell(ws3.max_row, 5).number_format = '0.0%'
    ws3.append([]); ws3.append(['Bandeja 100 × 60 con sistema E90 acreditado (bandeja, soportes y anclajes), independiente de la de datos y de la de control. Tubo de 25 mm a cada proyector.'])
    ws3.append(['La ocupación es baja: el tamaño lo fija el mínimo comercial del sistema E90, no el número de cables.'])
    # ------------------------------------------------------------ CONTROL
    ws4 = wb.create_sheet('Control_SCI')
    cab(ws4, ['Cuadro', 'Zona', 'EA', 'ED', 'SA', 'SD', 'Equipos por comunicaciones', 'Cables analógicos (EA + SA)',
              'Mangueras 12 × 1,5 (ED + SD, 10 señales c/u)', 'Cables de bus', 'Sección (mm²)', 'Ocupación 100 × 400', 'Cumple ≤ 60 %'],
        [10, 30, 6, 6, 6, 6, 12, 12, 14, 10, 12, 12, 10])
    for q, z, ea, ed, sa, sd, eq in SCI:
        an = ea + sa; mg = math.ceil((ed + sd) / 10); area = an * A('Analógica') + mg * A('Manguera12') + eq * A('Bus')
        oc = area / (100 * 400)
        ws4.append([q, z, ea, ed, sa, sd, eq, an, mg, eq, round(area), oc, 'Sí' if oc <= 0.6 else 'No'])
        ws4.cell(ws4.max_row, 12).number_format = '0.0%'
        ws4.cell(ws4.max_row, 13).fill = VERDE if oc <= 0.6 else ROJO
    for r in ws4.iter_rows(min_row=2, max_row=ws4.max_row):
        r[6].fill = Y
    ws4.append([])
    for s in ('Tramo más cargado de cada zona: la llegada al cuadro, por donde pasan todos sus cables de campo.',
              'Señales físicas por cuadro del anejo SCI v1 (942 en total). El Apéndice 8 recibido el 01/12 da más señales: hay que re-contar con los mismos criterios.',
              'Equipos integrados por comunicaciones: estimación (variadores y paneles de máquina), a confirmar con el re-recuento.',
              'Entre cuadros y R01 la red de control va por fibra (anillo), sin carga apreciable en bandeja.',
              'La bandeja de control 100 × 400 es independiente de la de datos y no comparte soporte con cables de 0,6/1 kV.'):
        ws4.append([s])
    # ------------------------------------------------------------ OPCIÓN 2 BANDEJAS
    ws6 = wb.create_sheet('Datos_y_control_200x100')
    cab(ws6, ['Tramo / zona', 'Datos (mm²)', 'Control (mm²)', 'Total (mm²)', 'Bandeja', 'Ocupación', 'Observaciones'], [52, 12, 12, 12, 14, 11, 60])
    ctl = {}
    for q, z, ea, ed, sa, sd, eq in SCI:
        an = ea + sa; mg = math.ceil((ed + sd) / 10); ctl[q] = an * A('Analógica') + mg * A('Manguera12') + eq * A('Bus')
    dat = {f[0]: f[3] for f in ocupacion(DATOS, 200 * 60)}
    filas = []
    for t, nombre in TRAMOS.items():
        c = ctl['CCI-01C'] if t == 'T5' else ctl['CCI-01A'] if t == 'T7' else 0
        if t in dat: filas.append((f'{t} · {nombre}', dat[t], c, 'Con control del cuadro ' + ('CCI-01C' if t == 'T5' else 'CCI-01A') if c else 'Solo datos'))
    for q, z, *_ in SCI:
        if q not in ('CCI-01A', 'CCI-01C'): filas.append((f'{q} · {z} (solo control)', 0, ctl[q], 'Zona de producción sin cables de datos del proyecto'))
    for nombre, d_, c, obs in filas:
        tot = d_ + c
        ws6.append([nombre, round(d_), round(c), round(tot), '200 × 100', tot / 20000, obs])
        ws6.cell(ws6.max_row, 6).number_format = '0.0%'
        ws6.cell(ws6.max_row, 6).fill = VERDE if tot / 20000 <= 0.6 else ROJO
    ws6.append([])
    for s in ('Solución adoptada (02/12): una bandeja 200 × 100 en todo el recorrido para voz, datos y control, con separador metálico continuo, más la de megafonía 100 × 60 E90. Se mantiene el ancho de 200 mm de las bandejas del PCP.',
              'Condición: las mangueras de control van en muy baja tensión de seguridad (24 Vcc, 4–20 mA y buses). Las órdenes a 230 Vca se resuelven con relés en el cuadro y no entran en esta bandeja.',
              'Separaciones respecto a energía según UNE-EN 50174-2 y NRTC; ocupación ≤ 60 % (CE4 K2).',
              'Riesgo: el comentario de Aena MED-CNC-GEN-006-016 pide «bandejas independientes» para comunicaciones. Se justifica con el separador y con que el control es de muy baja tensión, no energía.'):
        ws6.append([s])
    # ------------------------------------------------------------ RESUMEN
    ws5 = wb.create_sheet('Resumen', 0)
    cab(ws5, ['Bandeja', 'Tamaño', 'Tramo más cargado', 'Ocupación máxima', 'Conclusión'], [26, 18, 50, 14, 60])
    od = max(ocupacion(DATOS, 200 * 60), key=lambda f: f[5])
    om = max(ocupacion(lista, 100 * 60), key=lambda f: f[4])
    occ = []
    for q, z, ea, ed, sa, sd, eq in SCI:
        an = ea + sa; mg = math.ceil((ed + sd) / 10); occ.append((q + ' ' + z, (an * A('Analógica') + mg * A('Manguera12') + eq * A('Bus')) / 40000))
    oc_max = max(occ, key=lambda x: x[1])
    tot_max = max([dat.get('T5', 0) + ctl['CCI-01C'], dat.get('T7', 0) + ctl['CCI-01A']] + [ctl[q] for q in ctl])
    ws5.append(['Voz, datos y control (IT, OT, seguridad y SCI)', '200 × 100 con separador', 'Alta temperatura o aerotermia (lo más cargado)', tot_max / 20000, 'Misma dimensión en todo el recorrido; reutiliza el trazado del PCP.'])
    ws5.append(['Megafonía', '100 × 60 E90', f'{om[0]} · {om[1]}', om[4], 'Bandeja propia; tamaño mínimo del sistema E90.'])
    ws5.append(['Pasamuros', 'EI 60, uno por bandeja y paso', 'Límites de sector (CT, AT, edificio de bombeo)', None, 'Ver hoja Pasamuros.'])
    for r in range(2, 4): ws5.cell(r, 4).number_format = '0.0%'
    wb.save(OUT)
    print('ok', OUT)
    print('datos', [(f[0], f'{f[5]:.0%}') for f in ocupacion(DATOS, 200 * 60)])
    print('meg', [(f[0], f'{f[4]:.0%}') for f in ocupacion(lista, 100 * 60)])
    print('sci', [(q, f'{o:.0%}') for q, o in occ])


if __name__ == '__main__':
    main()
