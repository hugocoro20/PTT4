"""Hoja de dimensionado PTT4 (COM/SEG/MEG) con criterios CE4. Cálculos con fórmulas vivas."""
import math, sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.workbook.defined_name import DefinedName
from openpyxl.utils import get_column_letter

ROOT = __import__("pathlib").Path(__file__).resolve().parents[2]
OUT = sys.argv[1] if len(sys.argv) > 1 else str(ROOT / 'datos/salida/PTT4_Dimensionado_SEG_COM_MEG_calculos.xlsx')
wb = Workbook()
H = Font(bold=True, color='FFFFFF'); HF = PatternFill('solid', fgColor='1F3864')
SF = PatternFill('solid', fgColor='D9E1F2'); IN = PatternFill('solid', fgColor='FFF2CC')
RES = PatternFill('solid', fgColor='E2EFDA'); B = Font(bold=True)
thin = Side(style='thin', color='BFBFBF'); BR = Border(top=thin, bottom=thin, left=thin, right=thin)
WR = Alignment(wrap_text=True, vertical='top')
NAMES = {}


def sheet(title, widths, header):
    ws = wb.create_sheet(title)
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.append([title.replace('_', ' ')]); ws['A1'].font = Font(bold=True, size=13)
    ws.append([])
    ws.append(header)
    for c in ws[3]:
        c.font = H; c.fill = HF; c.alignment = WR; c.border = BR
    ws.freeze_panes = 'A4'
    return ws


def section(ws, text):
    ws.append([text]); r = ws.max_row
    for c in ws[r]:
        c.fill = SF
    ws.cell(r, 1).font = B
    for col in range(2, ws.max_column + 1):
        ws.cell(r, col).fill = SF


def row(ws, label, val, unit='', note='', name=None, kind='calc'):
    ws.append([label, val, unit, note]); r = ws.max_row
    c = ws.cell(r, 2)
    c.fill = IN if kind == 'in' else (RES if kind == 'res' else PatternFill())
    if kind == 'res':
        c.font = B
    for col in range(1, 5):
        ws.cell(r, col).border = BR; ws.cell(r, col).alignment = WR
    if isinstance(val, float) or (isinstance(val, str) and val.startswith('=')):
        c.number_format = '#,##0.00'
    if name:
        ref = f"'{ws.title}'!$B${r}"
        wb.defined_names[name] = DefinedName(name, attr_text=ref)
        NAMES[name] = ref
    return f'B{r}'


wb.remove(wb.active)

# ---------------------------------------------------------------- ENTRADAS
ws = sheet('Entradas', [62, 14, 10, 70], ['Dato de partida', 'Valor', 'Ud', 'Origen / estado'])
section(ws, 'Videovigilancia (inventario del alcance, 01/12: datos/salida/PTT4_Elementos_seguridad_P00.xlsx)')
row(ws, 'Minidomos interiores conectados al rack', 12, 'ud', 'Uno enfrentado a cada puerta fuera de bombas (racks, CT, CGBT, alta temperatura)', 'n_domo', 'in')
row(ws, 'Cámaras bullet exteriores conectadas al rack', 5, 'ud', 'CE-09, CE-10, CE-11, CE-13 y CE-16', 'n_bul_r02', 'in')
row(ws, 'Cámaras bullet con conversor de medios (fibra desde R02)', 3, 'ud', 'CE-12 y CE-14 (fachada P/48) y CE-15 (báculo): a más de 90 m del rack', 'n_bul_cs', 'in')
row(ws, 'Cámaras bullet exteriores conectadas al armario de bombas', 8, 'ud', 'CE-01 a CE-08 (criterio N5, puntos a más de 90 m)', 'n_bul_am', 'in')
row(ws, 'Minidomos conectados al armario de bombas', 4, 'ud', 'BOM-01, BOM-02 y escalera en planta baja y sótano', 'n_domo_am', 'in')
row(ws, 'Equipos de seguridad por cobre en el armario de bombas (UCA-1, módulo IP de intrusión)', 2, 'ud', '', 'n_eq_am', 'in')
section(ws, 'Control de accesos e intrusión (decisiones del 01/12)')
row(ws, 'Puertas con lector', 8, 'ud', 'Puertas exteriores del alcance', 'n_puerta_A', 'in')
row(ws, 'Hojas en puertas con lector', 9, 'ud', 'BOM-01 de dos hojas', 'n_hojas_A', 'in')
row(ws, 'UCA de 4 puertas (reparto geográfico)', 3, 'ud', 'Bombas, racks/CT/CGBT y alta temperatura', 'n_uca_in', 'in')
row(ws, 'Puertas con cilindro electrónico', 7, 'ud', 'Puertas interiores de cuartos técnicos, eléctricos y de rack, y puerta de galería del sótano', 'n_puerta_B', 'in')
row(ws, 'Hojas supervisadas por intrusión fuera de las puertas con lector', 8, 'ud', 'AT-02 de dos hojas; incluye la puerta de galería del sótano', 'n_hojas_int', 'in')
row(ws, 'Detectores volumétricos triple tecnología con antienmascaramiento', 14, 'ud', 'Uno por puerta; sin volumétrico en escalera', 'n_vol', 'in')
row(ws, 'Teclados', 4, 'ud', 'Uno por zona de armado', 'n_tecl', 'in')
row(ws, 'Avisadores interiores', 3, 'ud', 'Bombas, muro racks/CT y alta temperatura', 'n_sir_int', 'in')
row(ws, 'Avisadores exteriores con baliza', 2, 'ud', 'Bombas y patio vallado', 'n_sir_ext', 'in')
row(ws, 'Módulos de transmisión IP', 2, 'ud', 'Central y módulo remoto en el armario de bombas (criterio I8)', 'n_mod_ip', 'in')
section(ws, 'Megafonía de evacuación (proyectores de 30 W; ver hoja Megafonia_zonas)')
row(ws, 'Carga conectada (suma de tomas de potencia)', "='Megafonia_zonas'!I11", 'W', 'Cálculo por zona con ruido de fondo supuesto', 'P_meg')
row(ws, 'Zonas de megafonía', "='Megafonia_zonas'!H11", 'ud', 'Una por sala hasta tener la sectorización', 'n_zon_meg')
row(ws, 'Potencia de la zona mayor', "='Megafonia_zonas'!J11", 'W', '', 'P_zona_max')
section(ws, 'Red y tomas')
row(ws, 'Tomas dobles IT al rack (racks, CT, CGBT, alta temperatura)', 4, 'ud', 'Una por sala: mantenimiento y teléfono', 'n_toma_IT', 'in')
row(ws, 'Tomas dobles IT en bombas', 0, 'ud', 'En bombas solo seguridad (usuario, 01/12). C5 era propio de CE4', 'n_toma_IT_b', 'in')
row(ws, 'Enlaces OT a cuadros de control en bombas (fibra directa desde R01, nunca al armario de seguridad)', 0, 'ud', 'Pendiente: confirmar si hay cuadros del SCI en bombas', 'n_enl_OT_b', 'in')
row(ws, 'Tomas dobles OT (puestos de operación)', 0, 'ud', 'Sin sala de control en el alcance', 'n_toma_OT', 'in')
row(ws, 'Enlaces OT a cuadros de control del SCI nuevo', 4, 'ud', 'Provisional hasta cerrar el SCI de producción', 'n_enl_OT', 'in')
row(ws, 'Teléfonos IP en el edificio principal', 2, 'ud', 'Criterio T2: CT (MT) y CGBT (BT)', 'n_tel', 'in')
row(ws, 'Teléfonos IP en bombas', 0, 'ud', 'Sin personal habitual en el sótano (T2 se aplica por uso)', 'n_tel_b', 'in')
row(ws, 'Equipos de seguridad en el rack por cobre (UCA-2/3, central, megafonía, NVR, módulo IP)', '=2+1+1+1+1', 'ud', '', 'n_scsf_eq')
row(ws, 'Distancia R02 – armario de bombas (fibra de seguridad)', 100, 'm', 'Estimada por la bandeja de P10 con subidas y bajadas', 'L_am', 'in')
row(ws, 'Distancia R02 – caja más lejana (fibra, báculo de CE-15)', 125, 'm', 'Estimada sobre plano; un cable de fibra por caja', 'L_cs', 'in')
row(ws, 'Longitud troncal más larga a la RMS', 1200, 'm', 'Estimada; se mide en el trazado', 'L_tronc', 'in')

# ---------------------------------------------------------------- CCTV
ws = sheet('CCTV', [62, 14, 10, 70], ['Concepto', 'Valor', 'Ud', 'Criterio'])
section(ws, 'Cámara de referencia (5 MP, óptica varifocal 3,0–8,5 mm)')
row(ws, 'Resolución horizontal H', 2592, 'px', 'Sensor 1/2,7"', 'H_px', 'in')
row(ws, 'Ángulo horizontal a 3,0 mm', 81.7, 'º', '', 'th_w', 'in')
row(ws, 'Ángulo horizontal a 8,5 mm', 33.9, 'º', '', 'th_t', 'in')
section(ws, 'Distancia máxima por densidad: A = H/D ; Dmáx = A / (2·tan(θ/2))')
ws.append(['Densidad (px/m) – uso', 'A (m)', 'Dmáx 3 mm (m)', 'Dmáx 8,5 mm (m)'])
for c in ws[ws.max_row]:
    c.font = B
for d, uso in [(80, 'Detectar: perímetro y viales'), (125, 'Observar: circulaciones, patios, salas de máquinas'),
               (250, 'Reconocer: salas técnicas, cuadros, CCP'), (500, 'Validar: accesos de personal y puntos críticos')]:
    ws.append([f'{d} – {uso}', f'=H_px/{d}', f'=B{ws.max_row+1}/(2*TAN(RADIANS(th_w/2)))',
               f'=B{ws.max_row+1}/(2*TAN(RADIANS(th_t/2)))'])
    for col in range(2, 5):
        ws.cell(ws.max_row, col).number_format = '0.0'
section(ws, 'Grabación (H.265, 12 ips, 4 Mbit/s, 30 días continuos)')
row(ws, 'Cámaras totales', '=n_domo+n_bul_r02+n_bul_am+n_domo_am+n_bul_cs', 'ud', '', 'n_cam', 'res')
row(ws, 'Tasa por cámara', 4, 'Mbit/s', 'Se verifica en escena real', 'tasa', 'in')
row(ws, 'Días de conservación', 30, 'd', 'Máximo admitido', 'dias', 'in')
row(ws, 'Almacenamiento por cámara', '=tasa*1E6*86400*dias/8/1E12', 'TB', 'C = 4·10⁶·86.400·30/8 = 1,296 TB', 'C_cam')
row(ws, 'Vídeo total', '=n_cam*C_cam', 'TB', '', 'C_vid')
row(ws, 'Capacidad útil mínima (×1,35)', '=1.35*C_vid', 'TB', 'Tras RAID, formato e índices', 'C_util', 'res')
row(ws, 'Caudal de grabación', '=n_cam*tasa', 'Mbit/s', '', 'Q_rec')
row(ws, 'Entrada mínima del NVR (×1,8)', '=1.8*Q_rec', 'Mbit/s', '', 'Q_nvr', 'res')
row(ws, 'Canales mínimos con reserva (×1,4 sobre cámaras, redondeo a 8)', '=CEILING(n_cam*1.4,8)', 'canales', 'La reserva de canales no es licencia', 'n_canal', 'res')
row(ws, 'Licencias del VMS corporativo de Aena', '=n_cam', 'ud', 'Igual a cámaras instaladas', None, 'res')
section(ws, 'Configuración de discos (RAID 6 + 1 hot spare, 10 % de formato)')
row(ws, 'Capacidad de disco', 8, 'TB', 'Elegir 8/12/16 TB', 'C_disk', 'in')
row(ws, 'Discos de datos necesarios', '=CEILING(C_util/(C_disk*0.9),1)', 'ud', '', 'n_ddat')
row(ws, 'Discos totales (datos + 2 paridad + 1 hot spare)', '=n_ddat+3', 'ud', '', 'n_disk', 'res')
row(ws, 'Capacidad útil resultante', '=n_ddat*C_disk*0.9', 'TB', '', None, 'res')

# ---------------------------------------------------------------- SWITCHES
ws = sheet('Switches_PoE', [62, 14, 10, 70], ['Concepto', 'Valor', 'Ud', 'Criterio'])
section(ws, 'R02 – switch SCSF (cámaras por cobre + equipos de seguridad)')
row(ws, 'Puertos PoE de cámaras en R02', '=n_domo+n_bul_r02', 'ud', '1 boca activa por cámara; la 2.ª boca no activa puerto', 'p_cam_r02')
row(ws, 'Puertos de equipos SCSF', '=n_scsf_eq', 'ud', '', None)
row(ws, 'Puertos activos R02', '=p_cam_r02+n_scsf_eq', 'ud', '', 'p_r02', 'res')
row(ws, 'Switch R02 elegido (24p si ≤ 20 activos, si no 48p)', '=IF(p_r02<=20,24,48)', 'puertos', 'Con al menos los SFP calculados abajo (conversores, armario de bombas, troncal y reserva)', None, 'res')
row(ws, 'Presupuesto PoE R02 (clase 3, 15,4 W, +20 %)', '=p_cam_r02*15.4*1.2', 'W', '', 'poe_r02', 'res')
section(ws, 'Armario de bombas – switch de seguridad de campo')
row(ws, 'Puertos PoE armario de bombas', '=n_bul_am+n_domo_am', 'ud', '', 'p_am')
row(ws, 'Puertos activos armario de bombas (+ UCA y módulo IP)', '=p_am+n_eq_am', 'ud', '', 'p_am_t')
row(ws, 'Switch armario de bombas', '=IF(p_am_t<=6,8,16)', 'puertos', '+ 2 SFP de enlace', None, 'res')
row(ws, 'Presupuesto PoE armario de bombas (+20 %)', '=p_am*15.4*1.2', 'W', '', None, 'res')
section(ws, 'Conversores de medios (cámaras a más de 90 m sin armario de campo)')
row(ws, 'Cajas estancas IP66 con conversor de medios (1 SFP monomodo + 4 PoE+)', 2, 'ud', 'Una por punto: esquina P/48 (CE-12 y CE-14) y báculo (CE-15)', 'n_conv', 'in')
row(ws, 'Potencia de la caja más cargada (2 cámaras × 12,95 W / 0,9 + 8 W propios)', '=2*12.95/0.9+8', 'W', 'Alimentación 230 V local con continuidad, protección y sobretensiones', None, 'res')
row(ws, 'Puertos SFP necesarios en el switch de R02', '=n_conv+1+1+1', 'ud', 'Cajas + armario de bombas + troncal + reserva', 'n_sfp_r02', 'res')
section(ws, 'R01 – switches IT y OT (separados, sin parcheo cruzado)')
row(ws, 'Puertos IT activos (1 por toma doble + teléfonos en 2.ª boca)', '=n_toma_IT+n_tel', 'ud', '', 'p_it')
row(ws, 'Switch IT', '=IF(p_it<=20,24,48)', 'puertos', 'PoE+ para teléfonos clase 2', None, 'res')
row(ws, 'Puertos OT activos', '=n_toma_OT+n_enl_OT', 'ud', 'Los anillos de cuadros van por SFP', 'p_ot')
row(ws, 'Switch OT', 24, 'puertos', '24p + 4 SFP (cierre de anillos de control)', None, 'res')

# ---------------------------------------------------------------- PANELES
ws = sheet('Paneles', [62, 14, 10, 70], ['Concepto', 'Valor', 'Ud', 'Criterio'])
row(ws, 'Enlaces IT (2 por toma doble)', '=2*n_toma_IT', 'enlaces', '', 'e_it')
row(ws, 'Paneles IT 24p (×1,30)', '=CEILING(e_it*1.3/24,1)', 'ud', 'Reserva 30 %', None, 'res')
row(ws, 'Enlaces OT (2 por toma doble + enlaces a cuadros)', '=2*n_toma_OT+n_enl_OT', 'enlaces', '', 'e_ot')
row(ws, 'Paneles OT 24p (×1,30)', '=CEILING(e_ot*1.3/24,1)', 'ud', 'Panel OT independiente', None, 'res')
row(ws, 'Enlaces SCSF (2 por minidomo en R02)', '=2*n_domo', 'enlaces', 'Bullets en cable directo al switch, sin panel', 'e_scsf')
row(ws, 'Paneles SCSF 24p (×1,30)', '=CEILING(e_scsf*1.3/24,1)', 'ud', '', None, 'res')

# ---------------------------------------------------------------- ENERGÍA
ws = sheet('SAI_y_energia', [62, 14, 10, 70], ['Concepto', 'Valor', 'Ud', 'Criterio'])
section(ws, 'Armario de bombas (SAI propio 750 VA, ≥ 20 min)')
row(ws, 'Potencia cámaras (bullet 12,95 W; minidomo 6,4 W)', '=n_bul_am*12.95+n_domo_am*6.4', 'W', '', 'w_cam_am')
row(ws, 'Potencia en PSE (rendimiento PoE 0,9)', '=w_cam_am/0.9', 'W', '', 'w_pse_am')
row(ws, 'Total con switch (20 W), módulo IP de intrusión (4 W) y margen 20 %', '=(w_pse_am+20+4)*1.2', 'W', 'La UCA-1 tiene fuente y batería propias', 'w_am', 'res')
row(ws, 'Potencia aparente (FP 0,9)', '=w_am/0.9', 'VA', '', 'va_am', 'res')
row(ws, 'Carga sobre SAI 750 VA', '=va_am/750', '%', '', None, 'res')
row(ws, 'Energía útil batería 2×12 V 7 Ah (×0,6×0,85)', '=2*12*7*0.6*0.85', 'Wh', '', 'wh_am')
row(ws, 'Autonomía estimada', '=wh_am/w_am*60', 'min', 'Criterio ≥ 20 min', None, 'res')
section(ws, 'R02 (continuidad desde el SAI centralizado; megafonía fuera de SAI)')
row(ws, 'Switch SCSF + PoE entregada', '=60+poe_r02/1.2/0.9', 'W', 'Switch 48p 60 W; los conversores se alimentan en campo', 'w_sw_r02')
row(ws, 'NVR', 400, 'W', 'Valor tipo 12 discos', 'w_nvr', 'in')
row(ws, 'Central de intrusión', 33, 'W', '', 'w_int', 'in')
row(ws, 'Total R02 con margen 20 %', '=(w_sw_r02+w_nvr+w_int)*1.2', 'W', 'Las UCA van en pared con fuente propia', 'w_r02', 'res')
row(ws, 'Total R02 en VA (FP 0,9)', '=w_r02/0.9', 'VA', 'Referencia 3 kVA por armario', None, 'res')
section(ws, 'R01')
row(ws, 'Switch IT + teléfonos + switch OT + transceptores', '=60+n_tel*6+35+20', 'W', '', 'w_r01')
row(ws, 'Total R01 con margen 20 % (VA)', '=w_r01*1.2/0.9', 'VA', '', None, 'res')

# ---------------------------------------------------------------- CONTROL DE ACCESOS
ws = sheet('Control_accesos', [62, 14, 10, 70], ['Concepto', 'Valor', 'Ud', 'Criterio'])
row(ws, 'UCA de 4 puertas', '=n_uca_in', 'ud', 'Reparto geográfico; 1 módulo de incendio por UCA', 'n_uca', 'res')
row(ws, 'Lectores (OSDP Secure Channel)', '=n_puerta_A', 'ud', '', None, 'res')
row(ws, 'Cerraduras electromecánicas con REX integrado', '=n_puerta_A', 'ud', 'Sin electroimanes ni pulsadores; UNE-EN 179/1125', None, 'res')
row(ws, 'Contactos magnéticos (uno por hoja, dos circuitos aislados)', '=n_hojas_A', 'ud', 'Informan a UCA e intrusión', None, 'res')
row(ws, 'Cilindros electrónicos', '=n_puerta_B', 'ud', 'Compatibles con la llave electrónica en explotación', None, 'res')
row(ws, 'Estaciones de carga de llaves', 1, 'ud', 'Una por edificio', None, 'res')
section(ws, 'Alimentación por UCA (12 Vcc)')
row(ws, 'Corriente de reposo (0,30 + 4×0,10 + 0,02)', '=0.30+4*0.10+0.02', 'A', '', 'i_rep_ca')
row(ws, 'Corriente punta (reposo + 4 cerraduras × 0,5 A)', '=i_rep_ca+4*0.5', 'A', '', None)
row(ws, 'Batería mínima: 1,25 × (Irep × 2 h + 2,0 A × 50 × 5 s)', '=1.25*(i_rep_ca*2+2*50*5/3600)', 'Ah', 'Se instala 12 V 7 Ah', None, 'res')
row(ws, 'Fuente mínima', 3.5, 'A', 'Punta + recarga', None, 'res')
row(ws, 'Longitud máxima a cerradura, 2×1 mm² (ΔU ≤ 1,2 V a 0,5 A)', '=1.2/(0.035*0.5)', 'm', 'ΔU = 0,035·L·I', None, 'res')

# ---------------------------------------------------------------- INTRUSIÓN
ws = sheet('Intrusion', [62, 14, 10, 70], ['Concepto', 'Valor', 'Ud', 'Criterio'])
row(ws, 'Zonas (detectores + contactos)', '=n_vol+n_hojas_A+n_hojas_int', 'ud', 'Grado 3', 'n_zon', 'res')
row(ws, 'Módulos de 8 entradas', '=CEILING(n_zon/8,1)', 'ud', 'No se cuentan entradas nativas', 'n_exp', 'res')
row(ws, 'Corriente de reposo', '=0.200+n_exp*0.030+n_tecl*0.060+n_vol*0.020+n_mod_ip*0.150+n_sir_int*0.005+n_sir_ext*0.020', 'A', 'Consumos tipo CE4', 'i_rep_in')
row(ws, 'Corriente de alarma', '=0.250+n_exp*0.030+n_tecl*0.120+n_vol*0.025+n_mod_ip*0.150+n_sir_int*0.300+n_sir_ext*0.600', 'A', '', 'i_al_in')
row(ws, 'Batería mínima: 1,25 × (Irep × 30 h + Ial × 0,25 h)', '=1.25*(i_rep_in*30+i_al_in*0.25)', 'Ah', 'Repartir entre central y fuentes auxiliares 12 V/18 Ah', 'C_int', 'res')
row(ws, 'Fuentes auxiliares supervisadas 12 V/18 Ah (central con 18 Ah)', '=MAX(0,CEILING(C_int/18,1)-1)', 'ud', '', None, 'res')

# ---------------------------------------------------------------- MEGAFONÍA
ws = sheet('Megafonia', [62, 14, 10, 70], ['Concepto', 'Valor', 'Ud', 'Criterio'])
row(ws, 'Carga con reserva 20 %', '=P_meg*1.2', 'W', '', None)
row(ws, 'Potencia mínima de canal (1,25 × zona mayor)', '=1.25*P_zona_max', 'W', 'Un canal por zona', 'P_can', 'res')
row(ws, 'Canales', '=n_zon_meg', 'ud', '', None, 'res')
row(ws, 'Amplificador de reserva ≥ mayor canal', '=P_can', 'W', '', None, 'res')
row(ws, 'Corriente de reposo (0,8 + 0,25 × canal)', '=0.8+0.25*n_zon_meg', 'A', '24 V', 'i_rep_m')
row(ws, 'Corriente de alarma (carga/0,8/24 V + unidad)', '=P_meg/0.8/24+0.8', 'A', '', 'i_al_m')
row(ws, 'Batería mínima: 1,25 × (Irep × 24 h + Ial × 0,5 / 0,6)', '=1.25*(i_rep_m*24+i_al_m*0.5/0.6)', 'Ah', 'Hasta el valor comercial superior', None, 'res')
section(ws, 'Caída de tensión por línea (100 V, carga repartida)')
ws.append(['Línea – longitud (m) – potencia (W) – sección (mm²)', 'Pérdida %', '', 'R = 2Lρ/S ; Z = 100²/P ; pérdida ≈ (R/2)/Z'])
for L, P, S in [(130, 180, 1.5), (150, 180, 1.5), (70, 270, 1.5), (40, 45, 1.5)]:
    ws.append([{130: 'Bombas planta baja', 150: 'Bombas sótano', 70: 'Alta temperatura', 40: 'CT'}[L] + f' · {L} m – {P} W – {S} mm²', f'=(2*{L}*0.0175/{S}/2)/(100^2/{P})', '%', '≤ 10 %'])
    ws.cell(ws.max_row, 2).number_format = '0.0%'

# ---------------------------------------------------------------- BANDEJAS
ws = sheet('Bandejas', [40, 12, 12, 12, 14, 14, 30], ['Tramo', 'Cat6A (ud)', 'FO 24F (ud)', 'Útil (mm²)', 'Ocupación 7,5 mm', 'Ocupación 8 mm', 'Criterio'])
for t, n, f in [('Salida de la sala de racks (tramo común existente del PCP)', 44, 6), ('Ramal CT / CGBT y fachada norte', 22, 0), ('Ramal alta temperatura y patio (2 fibras a cajas)', 15, 2), ('Ramal a bombas por P10 (solo fibra de seguridad)', 0, 1)]:
    r = ws.max_row + 1
    ws.append([t, n, f, 12000, f'=(B{r}*PI()*7.5^2/4+C{r}*PI()*10^2/4)/D{r}', f'=(B{r}*PI()*8^2/4+C{r}*PI()*10^2/4)/D{r}', 'Bandeja 200×60 con separadores; ≤ 60 %'])
    for col in (2, 3, 4):
        ws.cell(r, col).fill = IN
    for col in (5, 6):
        ws.cell(r, col).number_format = '0.0%'

# ---------------------------------------------------------------- FIBRA
ws = sheet('Fibra', [62, 14, 10, 70], ['Concepto', 'Valor', 'Ud', 'Criterio'])
for nm, L in [('Troncal a la RMS', 'L_tronc'), ('Enlace R02 – armario de bombas', 'L_am'), ('Enlace R02 – caja más lejana (báculo de CE-15)', 'L_cs')]:
    section(ws, nm)
    row(ws, 'Atenuación a 1.310 nm (0,4 dB/km + 2 conectores 0,5 + 4 empalmes 0,1)', f'={L}/1000*0.4+2*0.5+4*0.1', 'dB', 'Límite NRTC 2,5 dB', None, 'res')
    row(ws, 'Atenuación a 1.550 nm (0,3 dB/km)', f'={L}/1000*0.3+2*0.5+4*0.1', 'dB', '', None, 'res')

# ---------------------------------------------------------------- RACKS
ws = sheet('Alzados', [10, 48, 10, 48], ['U', 'R01 – IT + OT (42U 800×800)', 'U', 'R02 – SCSF (42U 800×800)'])
r01 = [(1, 'Repartidor FO IT 24 LC'), (1, 'Panel IT 24p Cat6A'), (1, 'Organizador'), (1, 'Panel IT 24p Cat6A (reserva)'),
       (1, 'Organizador'), (1, 'Switch IT 24/48p PoE+ 4 SFP'), (2, 'Reserva'), (1, 'Repartidor FO OT 24 LC'),
       (1, 'Panel OT 24p Cat6A'), (1, 'Organizador'), (1, 'Switch OT 24p 4 SFP'), (2, 'Reserva'),
       (2, 'Regletas: 2 ininterrumpidas + 1 normal'), (1, 'Bandeja de ventilación')]
r02 = [(1, 'Repartidor FO SCSF 24 LC (enlace al armario de bombas y troncal)'), (1, 'Panel SCSF 24p Cat6A'), (1, 'Organizador'), (1, 'Switch SCSF 24/48p PoE+ 4 SFP (según cálculo)'),
       (1, 'Organizador'), (4, 'Grabador NVR (RAID 6 + hot spare)'), (3, 'Central de intrusión en bandeja'),
       (19, 'Megafonía UNE-EN 54-16: control, amplificadores, reserva y baterías'),
       (2, 'Regletas: 2 ininterrumpidas + 1 normal; megafonía en circuito fuera de SAI'), (1, 'Bandeja de ventilación')]
n = max(len(r01), len(r02))
for i in range(n):
    a = r01[i] if i < len(r01) else ('', '')
    b = r02[i] if i < len(r02) else ('', '')
    ws.append([a[0], a[1], b[0], b[1]])
ws.append(['=SUM(A4:A%d)' % (3 + n), 'U ocupadas R01', '=SUM(C4:C%d)' % (3 + n), 'U ocupadas R02'])
for c in ws[ws.max_row]:
    c.font = B

# ---------------------------------------------------------------- MEGAFONÍA POR ZONAS
ws = sheet('Megafonia_zonas', [30, 10, 12, 12, 10, 12, 12, 12, 12, 40, 14, 14],
           ['Zona', 'Área (m²)', 'Ruido supuesto dB(A)', 'Nivel exigido dB(A)', 'Toma (W)', 'Nivel a 1 m dB', 'Alcance (m)', 'Proyectores', 'Potencia (W)', 'Observaciones', 'Proyectores por distribución', 'Referencia por área (0,75 × alcance²)'])
ws.append(['Sensibilidad del proyector (1 W / 1 m)', 100, 'dB', 'Supuesto; se ajusta al modelo UNE-EN 54-24 elegido'])
ws.cell(ws.max_row, 2).fill = IN
r0 = ws.max_row + 1
for z, a, n, p, obs, mn in [('Bombas planta baja', 256, 85, 30, 'Bombas en marcha; dos por pared larga', 4), ('Bombas sótano', 31, 85, 15, 'Foso de 3,00 × 10,35 m (plano EST PS1-0101)', 1),
                        ('Sala de racks', 88, 60, 7.5, 'K–L / 20–25: unos 7,3 × 12,1 m', 1), ('CT', 273, 70, 15, 'Dos en la pared norte', 2),
                        ('CGBT', 135, 65, 15, 'Uno en cada extremo (22 m de largo)', 2),
                        ('Alta temperatura', 417, 93, 30, '3 bombas de calor AT, Lw 101–107 dB(A) cada una: 90–96 dB(A) en sala. Dos por pared larga, alternados; reforzar con aviso óptico', 4)]:
    r = ws.max_row + 1
    ws.append([z, a, n, f'=MAX(65,C{r}+10)', p, f'=$B$4+10*LOG10(E{r})', f'=MIN(15,10^((F{r}-D{r})/20))',
               f'=K{r}', f'=H{r}*E{r}', obs, mn, f'=CEILING(B{r}/(0.75*G{r}^2),1)'])
    for c in (2, 3, 5, 11): ws.cell(r, c).fill = IN
    for c in (6, 7): ws.cell(r, c).number_format = '0.0'
r1 = ws.max_row
ws.append(['TOTAL', f'=SUM(B{r0}:B{r1})', '', '', '', '', '', f'=COUNTA(A{r0}:A{r1})', f'=SUM(I{r0}:I{r1})', f'=MAX(I{r0}:I{r1})'])
for c in ws[ws.max_row]: c.font = B
ws.append([]); ws.append(['Criterio: nivel ≥ 65 dB(A) y ≥ ruido + 10 dB (UNE 23007-32); alcance limitado a 15 m por inteligibilidad (STI ≥ 0,50).'])
ws.append(['Proyectores = distribución adoptada (columna K). Salas cerradas y reverberantes: el eco cubre el nivel; el número lo fija la cobertura directa desde las paredes largas. La columna L (área / 0,75 × alcance²) queda como referencia de campo libre, más conservadora.'])
ws.append(['Ruidos supuestos: se sustituyen por medida o dato de equipos. El estudio acústico (STI ≥ 0,50, UNE 23007-32) confirma el número final.'])
ws.append(['H11 = zonas · I11 = carga conectada · J11 = zona mayor (se usan en la hoja Entradas).'])

# ---------------------------------------------------------------- ARMARIO DE BOMBAS
ws = sheet('Alzado_armario_bombas', [10, 70], ['U', 'Armario mural de seguridad del edificio de bombas (12U 600×600)'])
for u, d in [(1, 'Repartidor FO de seguridad 12 LC (enlace con R02)'), (1, 'Panel 24p Cat6A (minidomos)'), (1, 'Organizador'),
             (1, 'Switch de seguridad 16p PoE+ y 2 SFP'), (1, 'Organizador'), (2, 'Módulo IP de intrusión y fuente supervisada en bandeja'),
             (1, 'PDU'), (2, 'SAI 750 VA'), (2, 'Reserva')]:
    ws.append([u, d])
ws.append([f'=SUM(A2:A{ws.max_row})', 'U ocupadas de 12']); ws.cell(ws.max_row, 1).font = B

# ---------------------------------------------------------------- CRITERIOS
ws = wb.create_sheet('Criterios', 0)
ws.column_dimensions['A'].width = 18; ws.column_dimensions['B'].width = 120
ws.append(['Criterios de diseño adoptados (base CE4, nivel de detalle PTT4S)']); ws['A1'].font = Font(bold=True, size=13)
ws.append([])
for k, v in [
    ('Redes', 'Tres dominios físicamente separados IT / OT / SCSF. R01 42U 800×800 con IT y OT separados; R02 42U 800×800 solo SCSF + NVR + intrusión + megafonía; AM-01 12U para puntos a más de 90 m. Electrónica suministrada por el proyecto, configuración según la Dirección TIC.'),
    ('CCTV', 'Requisitos operativos por emplazamiento; densidades 80/125/250/500 px/m; minidomo interior con toma doble, bullet exterior en cable directo S/FTP; un domo enfrentado a cada acceso exterior y uno por escalera y planta; campos de ~170° con dos minidomos.'),
    ('Grabación', 'H.265, 12 ips, 4 Mbit/s, 30 días; NVR local en R02, RAID 6 + hot spare, capacidad útil ≥ 1,35 × vídeo, entrada ≥ 1,8 × caudal; licencias = cámaras.'),
    ('Accesos', 'Tipología A (lector + UCA): accesos de personal y salas críticas. B (cilindro electrónico): salas técnicas de uso esporádico. C (cerradura mecánica + contacto de intrusión): puertas exteriores de recintos sin personal. D: resto mecánico. Cerradura electromecánica con REX integrado y salida mecánica libre; sin electroimanes ni pulsadores; OSDP; estación de carga de llaves por edificio.'),
    ('Intrusión', 'Grado 3; central en R02; volumétricos triple tecnología con antienmascaramiento; contacto por hoja; módulos de 8 entradas; avisador exterior ≤ 90 s; batería 30 h reposo + 15 min alarma.'),
    ('Megafonía', 'UNE-EN 54-16/24; difusores de 30 W (empotrados en falso techo, proyector en el resto); líneas 100 V; canal ≥ 1,25 × zona; amplificador de reserva; caída ≤ 10 %; bandeja 100×60 E90 con cable PH120; STI ≥ 0,50.'),
    ('Cableado', 'S/FTP Cat6A clase EA, Cca-s1b,d1,a1; todas las tomas dobles con 2 tubos de 25 mm; sin mezclar dominios; paneles +30 %.'),
    ('Bandejas', 'Datos: 200×60 perforada con separadores por dominio, ocupación ≤ 60 % (cálculo a 7,5 mm, comprobado a 8 mm). Control: 100×400 independiente. Megafonía: 100×60 E90. Separaciones con energía según NRTC.'),
    ('Fibra', 'OS2, LC/UPC, fusión con pigtails; balance ≤ 2,5 dB; asignación de fibras por la Dirección TIC.'),
]:
    ws.append([k, v])
    ws.cell(ws.max_row, 1).font = B; ws.cell(ws.max_row, 2).alignment = WR
ws.append([])
ws.append(['Leyenda', 'Celdas amarillas: datos de partida editables (hoja Entradas). Celdas verdes: resultados.'])

wb.save(OUT)
print('ok', OUT)
