# -*- coding: utf-8 -*-
"""Inventario de puertas y zonas del alcance PTT4 (decisiones del 01/12/2026).

Primera lectura de los planos ICO P00-0301 / P10-0302 con el alcance marcado
(planos/alcance/). Los planos son de instalaciones: no traen nombres de local ni
sentido de evacuación, así que los campos marcados «a confirmar» hay que validarlos.
Criterio de cierre (usuario, 01/12; compatible con los comentarios Aena #663, #666 y #280):
puertas exteriores con lector + UCA (salas con más de una salida, #663); puertas interiores
de cuartos técnicos, eléctricos y de rack con cilindro de llave electrónica. Salida libre en
todas (manilla UNE-EN 179, barra UNE-EN 1125 donde lo exija el Código Técnico).
Tipologías: A lector + UCA · B cilindro electrónico · C mecánica + contacto · D mecánica.
UCA de 4 puertas agrupadas por proximidad (CE4 A6).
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
    ('BOM-S', 'Sótano de bombas (galerías)', 'S01', 'A–D / 1–6', 'CCTV, accesos, intrusión, megafonía, tomas, bandejas', 'Foso de 3,00 × 10,35 m a −4,79 m (plano EST PS1-0101), conectado a la galería enterrada por su extremo norte.'),
    ('RAC', 'Sala de racks', 'P00', 'K–L / 20–25', 'Rack(s), NVR, central de intrusión, megafonía, accesos', 'Incluye la sala inferior, entre racks y CT: arquitectura la dibuja separada por error (usuario, 01/12).'),
    ('CT', 'Centro de transformación', 'P00', 'M–P / 20–25', 'CCTV, accesos, intrusión, megafonía, tomas, bandejas', ''),
    ('CGBT', 'Cuadro general de baja tensión', 'P00', 'M–P / 25–29', 'CCTV, accesos, intrusión, megafonía, tomas, bandejas', ''),
    ('AT', 'Sala de alta temperatura', 'P00', 'M–P / 38–48', 'CCTV, accesos, intrusión, megafonía, tomas, bandejas', 'Incluye vigilancia exterior de su perímetro.'),
    ('EXT', 'Perímetro exterior de bombas y alta temperatura', 'P10 (cota)', '—', 'CCTV exterior', 'Sustituye a las 4 cámaras del PCP (miran hacia fuera).'),
]

PUERTAS = [
    # id, zona, eje, comunica con, hojas, ext/int, en PCP, tipología, grupo UCA, cámara enfrentada, observaciones
    ('BOM-01', 'BOM', 'A / 3–4', 'Exterior (fachada oeste)', 2, 'Exterior', 'Cerradura electrónica + 2 contactos', 'A', 'UCA-1', 1, 'El símbolo de cerradura electrónica del PCP no vale: lleva lector. A confirmar si es salida de evacuación.'),
    ('BOM-02', 'BOM', 'D / 4', 'Exterior (fachada este, paso entre edificios)', 1, 'Exterior', 'UCA + cerradura electrónica + contacto', 'A', 'UCA-1', 1, 'Da al exterior (usuario, 01/12). El símbolo de cerradura electrónica del PCP no vale: lleva lector.'),
    ('BOM-S-01', 'BOM-S', 'B–C / 1 (sótano, −4,79 m)', 'Galería enterrada', 1, 'Interior', '—', 'B', '', 1, 'Única puerta del foso del sótano. Llave electrónica, contacto y cámara enfrentada: la de la escalera (ESC-02) mira hacia ella.'),
    ('RAC-01', 'RAC', 'K / 23', 'Nave central', 1, 'Interior', '—', 'B', '', 0, 'Cuarto de rack (Aena #666).'),
    ('RAC-02', 'RAC', 'K–L / 20', 'Exterior (fachada norte)', 1, 'Exterior', '—', 'A', 'UCA-2', 1, 'Puerta exterior de la sala de racks.'),
    ('CT-02', 'CT', 'N–O / 20', 'Exterior (fachada norte)', 1, 'Exterior', '—', 'A', 'UCA-2', 1, ''),
    ('CT-03', 'CT', 'P / 24', 'Exterior (fachada este)', 1, 'Exterior', '—', 'A', 'UCA-2', 1, ''),
    ('CT-04', 'CT', 'M / 25', 'Nave central', 1, 'Interior', '—', 'B', '', 0, 'Cuarto eléctrico (Aena #666).'),
    ('CT-05', 'CT', 'O / 25', 'CGBT', 1, 'Interior', 'UCA + cerradura + contacto', 'B', '', 0, 'Cuarto eléctrico (Aena #666).'),
    ('CGBT-01', 'CGBT', 'P / 26', 'Exterior (fachada este)', 1, 'Exterior', '—', 'A', 'UCA-2', 1, ''),
    ('CGBT-02', 'CGBT', 'M / 26', 'Nave central', 1, 'Interior', '—', 'B', '', 0, 'Cuarto eléctrico (Aena #666).'),
    ('AT-01', 'AT', 'P / 34', 'Exterior (fachada este)', 1, 'Exterior', '—', 'A', 'UCA-3', 1, 'Cae en la franja tachada (29–38): a confirmar si es de alta temperatura.'),
    ('AT-02', 'AT', 'O–P / 38', 'Zona tachada', 2, 'Interior', '—', 'B', '', 0, 'Doble hoja: a confirmar.'),
    ('AT-03', 'AT', 'P / 43', 'Exterior (fachada este)', 1, 'Exterior', '—', 'A', 'UCA-3', 1, ''),
    ('AT-04', 'AT', 'M / 43', 'Nave central', 1, 'Interior', '—', 'B', '', 0, ''),
]

# Elementos por tipología (CE4 A2–A5 e intrusión). La UCA se cuenta por grupo, no por puerta.
POR_TIPO = {
    'A': dict(lector=1, cerradura=1, contacto=1),
    'B': dict(cilindro=1, contacto=1),
    'C': dict(contacto=1),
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

def main():
    wb = Workbook()
    hoja(wb.active, ['Id', 'Zona', 'Planta', 'Ejes', 'Sistemas', 'Observaciones'], ZONAS, [8, 40, 10, 14, 50, 60])
    wb.active.title = 'Zonas'

    filas = []
    for p in PUERTAS:
        hojas = p[4] or 1
        e = POR_TIPO[p[7]]
        filas.append(list(p) + [e.get('lector', 0), e.get('cerradura', 0), e.get('cilindro', 0),
                                e.get('contacto', 0) * hojas, p[9]])
    cab = ['Id', 'Zona', 'Eje', 'Comunica con', 'Hojas', 'Ext./int.', 'En PCP', 'Tipología', 'Grupo UCA', 'Cámara enfrentada', 'Observaciones',
           'Lectores', 'Cerraduras electromecánicas', 'Cilindros electrónicos', 'Contactos', 'Cámaras']
    hoja(wb.create_sheet('Puertas'), cab, filas, [10, 8, 10, 24, 7, 10, 24, 10, 10, 10, 46, 9, 13, 13, 10, 9])
    ws = wb['Puertas']; n = ws.max_row
    ws.append(['TOTAL'] + [None] * 10 + [f'=SUM({c}2:{c}{n})' for c in 'LMNOP'])
    for c in ws[ws.max_row]: c.font = Font(bold=True)
    ucas = sorted({p[8] for p in PUERTAS if p[8]})
    ws.append(['UCA (4 puertas, por proximidad)', None, None, None, None, None, None, None, len(ucas), None, ', '.join(ucas)])
    ws.append(['Estación de carga de llaves electrónicas', None, None, None, None, None, None, None, 1, None, 'En la sala de racks (usuario, 01/12).'])
    for c in ws[ws.max_row]: c.font = Font(bold=True)

    wb.save(OUT)
    print('ok', OUT)


if __name__ == '__main__':
    main()
