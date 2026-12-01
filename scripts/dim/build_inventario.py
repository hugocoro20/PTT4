# -*- coding: utf-8 -*-
"""Inventario de puertas y zonas del alcance PTT4 (decisiones del 01/12/2026).

Primera lectura de los planos ICO P00-0301 / P10-0302 con el alcance marcado
(planos/alcance/). Los planos son de instalaciones: no traen nombres de local ni
sentido de evacuación, así que los campos marcados «a confirmar» hay que validarlos.
Criterio: comentarios Aena #663, #666 y #280 (prevalecen sobre CE4): cuartos técnicos,
eléctricos y de rack con llave electrónica (B), salida libre con manilla antipánico; lector + UCA
solo en zonas de paso o salas con más de una salida. Tipologías: A lector + UCA · B cilindro electrónico (llave electrónica en
explotación) · C mecánica + contacto de intrusión · D mecánica.
"""
import sys
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment

ROOT = Path(__file__).resolve().parents[2]
OUT = sys.argv[1] if len(sys.argv) > 1 else str(ROOT / 'datos/salida/PTT4_Inventario_alcance.xlsx')

ZONAS = [
    # id, nombre, planta, ejes, sistemas, observaciones
    ('BOM', 'Sala de bombas', 'P00', 'A–D / 1–6', 'CCTV, accesos, intrusión, megafonía, tomas, bandejas', 'Se plantea nueva; no se parte del PCP.'),
    ('BOM-S', 'Sótano de bombas (galerías)', 'S01', 'A–D / 1–6', 'CCTV, accesos, intrusión, megafonía, tomas, bandejas', 'Sin plano. Puertas de galería tipo B con cámara interior enfrentada.'),
    ('RAC', 'Sala de racks', 'P00', 'K–L / 20–25', 'Rack(s), NVR, central de intrusión, megafonía, accesos', 'Incluye la sala inferior, entre racks y CT: arquitectura la dibuja separada por error (usuario, 01/12).'),
    ('CT', 'Centro de transformación', 'P00', 'M–P / 20–25', 'CCTV, accesos, intrusión, megafonía, tomas, bandejas', ''),
    ('CGBT', 'Cuadro general de baja tensión', 'P00', 'M–P / 25–29', 'CCTV, accesos, intrusión, megafonía, tomas, bandejas', ''),
    ('AT', 'Sala de alta temperatura', 'P00', 'M–P / 38–48', 'CCTV, accesos, intrusión, megafonía, tomas, bandejas', 'Incluye vigilancia exterior de su perímetro.'),
    ('EXT', 'Perímetro exterior de bombas y alta temperatura', 'P10 (cota)', '—', 'CCTV exterior', 'Sustituye a las 4 cámaras del PCP (miran hacia fuera).'),
]

PUERTAS = [
    # id, zona, eje, comunica con, hojas, ext/int, en PCP, tipología propuesta, observaciones
    ('BOM-01', 'BOM', 'A / 3–4', 'Exterior (fachada oeste)', 2, 'Exterior', 'Cerradura + 2 contactos', 'B', 'A confirmar si es salida de evacuación.'),
    ('BOM-02', 'BOM', 'D / 3–4', 'Nave central', 1, 'Interior', 'UCA + cerradura + contacto', 'B', 'Cuarto técnico (Aena #663/#280). Lector + UCA solo si se confirma como paso o acceso principal.'),
    ('BOM-03', 'BOM', 'D / 4', 'Escalera al sótano', 1, 'Interior', '—', 'D', 'Trazo discontinuo en plano: a confirmar si es puerta.'),
    ('BOM-S-xx', 'BOM-S', '—', 'Galerías', None, 'Interior', '—', 'B', 'Número de puertas a la espera del plano del sótano.'),
    ('RAC-01', 'RAC', 'K / 23', 'Nave central', 1, 'Interior', '—', 'B', 'Cuarto de rack: llave electrónica (comentario Aena #666).'),
    ('RAC-02', 'RAC', 'K–L / 24–25', 'A confirmar', 1, 'Interior', '—', 'B', 'Puerta de la antigua sala inferior: a confirmar si se mantiene.'),
    ('CT-01', 'CT', 'N / 20', 'Exterior (fachada norte)', 1, 'Exterior', '—', 'B', 'A confirmar acceso principal del CT.'),
    ('CT-02', 'CT', 'P / 24', 'Exterior (fachada este)', 1, 'Exterior', '—', 'B', 'A confirmar.'),
    ('CT-03', 'CT', 'O / 25', 'CGBT', 1, 'Interior', 'UCA + cerradura + contacto', 'B', 'Cuarto eléctrico: llave electrónica (Aena #666).'),
    ('CT-04', 'CT/CGBT', 'M / 25', 'Nave central', 1, 'Interior', '—', 'B', 'A confirmar a qué sala pertenece.'),
    ('CGBT-01', 'CGBT', 'P / 26', 'Exterior (fachada este)', 1, 'Exterior', '—', 'B', 'A confirmar.'),
    ('AT-01', 'AT', 'P / 38', 'Exterior', 2, 'Exterior', '—', 'B', 'Puede pertenecer a la zona tachada: a confirmar.'),
    ('AT-02', 'AT', 'P / 43', 'Exterior (fachada este)', 1, 'Exterior', '—', 'B', 'A confirmar.'),
    ('AT-03', 'AT', 'M / 43', 'Nave central', 1, 'Interior', '—', 'B', 'Cuarto técnico (Aena #663/#280).'),
]

# Elementos por tipología (criterios CE4 A2–A5, intrusión I1–I3, CCTV: domo enfrentado a cada acceso)
POR_TIPO = {
    'A': dict(lector=1, uca=1, cerradura=1, contacto=1, camara=1),
    'B': dict(cilindro=1, contacto=1, camara=1),
    'C': dict(contacto=1, camara=1),
    'D': dict(),
}

H = Font(bold=True, color='FFFFFF'); HF = PatternFill('solid', fgColor='1F3F78')
Y = PatternFill('solid', fgColor='FFF2CC'); WR = Alignment(wrap_text=True, vertical='top')

def hoja(ws, cab, filas, anchos):
    ws.append(cab)
    for c in ws[1]: c.font = H; c.fill = HF; c.alignment = WR
    for f in filas: ws.append(list(f))
    for i, w in enumerate(anchos):
        ws.column_dimensions[chr(65 + i)].width = w
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = WR
            if isinstance(c.value, str) and 'confirmar' in c.value: c.fill = Y
    ws.freeze_panes = 'A2'

wb = Workbook()
hoja(wb.active, ['Id', 'Zona', 'Planta', 'Ejes', 'Sistemas', 'Observaciones'], ZONAS, [8, 40, 10, 14, 50, 60])
wb.active.title = 'Zonas'

filas = []
for p in PUERTAS:
    hojas = p[4] or 1
    e = POR_TIPO[p[7]]
    filas.append(list(p) + [e.get('lector', 0), e.get('uca', 0), e.get('cerradura', 0), e.get('cilindro', 0),
                            e.get('contacto', 0) * hojas, e.get('camara', 0)])
cab = ['Id', 'Zona', 'Eje', 'Comunica con', 'Hojas', 'Ext./int.', 'En PCP', 'Tipología', 'Observaciones',
       'Lectores', 'UCA', 'Cerraduras electromecánicas', 'Cilindros electrónicos', 'Contactos', 'Cámaras enfrentadas']
hoja(wb.create_sheet('Puertas'), cab, filas, [10, 8, 10, 26, 7, 10, 26, 10, 46, 9, 6, 13, 13, 10, 12])
ws = wb['Puertas']; n = ws.max_row
ws.append(['TOTAL'] + [None] * 8 + [f'=SUM({c}2:{c}{n})' for c in 'JKLMNO'])
for c in ws[ws.max_row]: c.font = Font(bold=True)

wb.save(OUT)
print('ok', OUT)
