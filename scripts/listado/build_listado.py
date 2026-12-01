import openpyxl, copy, sys
from openpyxl.utils import get_column_letter as L
ROOT = __import__("pathlib").Path(__file__).resolve().parents[2]
REF=str(ROOT/"teleco/PTT4S_referencia/PTT4S_Listado_de_puntos.xlsx")
SRC=str(ROOT/"teleco/PTT4_pcp/Apéndice X. Listado de puntos.xlsx")
OUT=sys.argv[1] if len(sys.argv)>1 else str(ROOT/"datos/salida/PTT4_Listado_de_puntos.xlsx")
wb=openpyxl.load_workbook(REF)
ws=wb['EDIFICIO']
NC=13
def snap(r): return [copy.copy(ws.cell(r,c)._style) for c in range(1,NC+1)], ws.row_dimensions[r].height
T={k:snap(r) for k,r in dict(sec=9,blank=10,grp=11,item=12,sub=15,toth=420,sys=421,tot=429,note=431).items()}
for m in list(ws.merged_cells.ranges):
  if m.min_row>=9: ws.unmerge_cells(str(m))
for r in range(9,ws.max_row+1):
  for c in range(1,NC+1):
    cell=ws.cell(r,c); cell.value=None; cell._style=copy.copy(ws.cell(1,1)._style)
  ws.row_dimensions[r].height=None
ws.conditional_formatting=type(ws.conditional_formatting)()
row=[9]
def put(kind,vals=None,merge=None):
  r=row[0]; st,h=T[kind]
  for c in range(1,NC+1): ws.cell(r,c)._style=copy.copy(st[c-1])
  ws.row_dimensions[r].height=h
  for c,v in (vals or {}).items(): ws.cell(r,c).value=v
  if merge: ws.merge_cells(f"{merge[0]}{r}:{merge[1]}{r}")
  row[0]+=1; return r
SECTIONS=[]
def section(title,sys_code,groups):
  put('sec',{2:title},('B','L')); put('blank')
  subs=[]
  for g in groups:
    gt,items=g[0],g[1]
    put('grp',{2:gt},('B','L'))
    r0=row[0]
    for i,it in enumerate(items,1):
      desc,ea,ed,sa,sd,intg,cu,tag=it[:8]; com=it[8] if len(it)>8 else None
      v={2:i,3:desc,9:sys_code,10:cu,11:tag,12:com}
      for col,x in zip((4,5,6,7,8),(ea,ed,sa,sd,intg)):
        if x: v[col]=x
      put('item',v)
    r1=row[0]-1
    s=put('sub',{2:"SUBTOTAL. "+gt.split(' (')[0] if '(' in gt and gt.rstrip().endswith('uds.)') else "SUBTOTAL. "+gt, **{}} if False else {2:"SUBTOTAL. "+gt, **{c:f"=SUM({L(c)}{r0}:{L(c)}{r1})" for c in range(4,9)}},('B','C'))
    subs.append(s); put('blank')
  put('blank')
  SECTIONS.append((title,sys_code,subs))

# ---------------- CONTENT ----------------
C3='CCI-03'; C2='CCI-02'; CT='Armario CT'
section("CLIMATIZACIÓN Y VENTILACIÓN","CLI",[
 ("CONDICIONES AMBIENTALES EXTERIORES",[
  ("Temperatura exterior",1,0,0,0,0,C3,"CE-EXT","Compensación de consignas de producción y lógica de ventilación."),
  ("Humedad relativa exterior",1,0,0,0,0,C3,"CE-EXT"),
  ("Radiación solar",1,0,0,0,0,C3,"CE-EXT")]),
 ("EXTRACTORES DE LA SALA DE EQUIPOS DE ALTA TEMPERATURA (VNT-1 y VNT-2) (2 uds.)",[
  ("Estado de marcha",0,2,0,0,0,C3,"VNT","Ventiladores centrífugos ATEX de 14.000 m³/h. Sala de máquinas específica (IF-07)."),
  ("Alarma de disparo térmico",0,2,0,0,0,C3,"VNT"),
  ("Orden de marcha / paro",0,0,0,2,0,C3,"VNT"),
  ("Selector de mando manual imperativo de la ventilación",0,1,0,0,0,C3,"VNT","Mando de emergencia exterior junto a la puerta de la sala (IF-07)."),
  ("Setas de parada de emergencia de la sala de máquinas",0,3,0,0,0,C3,"VNT"),
  ("Detector de fugas de refrigerante",0,1,0,0,0,C3,"VNT","Arranque de la ventilación forzada por fuga de refrigerante."),
  ("Señal de incendio de la central",0,1,0,0,0,C3,"VNT")]),
 ("EXTRACTOR DE LA SALA DE BOMBEO DEL EDIFICIO ANEJO (VEA-1)",[
  ("Estado de marcha",0,1,0,0,0,C3,"VEA-1","Ventilador helicoidal de tejado de 728 m³/h."),
  ("Alarma de disparo térmico",0,1,0,0,0,C3,"VEA-1"),
  ("Orden de marcha / paro",0,0,0,1,0,C3,"VEA-1")]),
 ("VENTILACIÓN EXISTENTE DE LA NAVE DE EQUIPOS DE FRÍO (supervisión a nivel de cuadro)",[
  ("Estado general de la extracción (puntos altos y bajos)",0,2,0,0,0,C3,"VNE","Instalación existente que se mantiene; cumple IF-07."),
  ("Alarma general del cuadro de ventilación",0,1,0,0,0,C3,"VNE"),
  ("Orden de marcha forzada por fuga de refrigerante",0,0,0,1,0,C3,"VNE"),
  ("Detección de fugas de refrigerante de la nave",0,1,0,0,0,C3,"VNE")]),
 ("CLIMATIZACIÓN EXISTENTE DEL EDIFICIO (supervisión a nivel de cuadro)",[
  ("Estado general de los equipos de climatización",0,1,0,0,0,C3,"CLE","Sin modificaciones en la climatización propia del edificio (Memoria)."),
  ("Alarma general de los equipos de climatización",0,1,0,0,0,C3,"CLE"),
  ("Temperatura ambiente de la sala de control",1,0,0,0,0,C3,"CLE")]),
 ("TEMPERATURA DE LAS SALAS DE TRANSFORMADORES Y DE CUADROS",[
  ("Temperatura ambiente de la sala (2 salas)",2,0,0,0,0,C2,"TA-BT")]),
])
section("ALTA TENSIÓN","AT",[
 ("CENTRO DE TRANSFORMACIÓN CT-PTT4 (SERVICIOS AUXILIARES)",[
  ("Estados de servicios auxiliares y presencia de tensión",0,4,0,0,0,CT,"CT","Solo lectura; envío a SIGIDEL 4.0."),
  ("Integración de servicios auxiliares",0,0,0,0,20,CT,"CT")]),
 ("CELDAS DE MEDIA TENSIÓN CON RELÉ (línea 2, medida 2, remonte 2, protección de trafo 8)",[
  ("Posición del interruptor",0,14,0,0,0,CT,"CELDA"),
  ("Disparo de la protección",0,14,0,0,0,CT,"CELDA"),
  ("Posición del seccionador de puesta a tierra",0,14,0,0,0,CT,"CELDA"),
  ("Selector local / remoto",0,14,0,0,0,CT,"CELDA"),
  ("Órdenes de apertura / cierre",0,0,0,28,0,CT,"CELDA","Según criterio de explotación de SIGIDEL."),
  ("Medidas y eventos del relé de protección",0,0,0,0,140,CT,"CELDA","IEC 61850 / Modbus TCP.")]),
 ("TRANSFORMADORES 2.500 kVA (TR-01 a TR-08)",[
  ("Alarma de temperatura",0,8,0,0,0,CT,"TR"),
  ("Disparo por temperatura",0,8,0,0,0,CT,"TR"),
  ("Medidas de la central de temperatura",0,0,0,0,64,CT,"TR")]),
])
cgbt={1:44,2:36,3:39,4:34}
bt=[]
for n,p in cgbt.items():
  bt.append((f"CUADRO GENERAL DE BAJA TENSIÓN CGBT-{n}",[
    ("Estado de las protecciones (1 por protección)",0,p,0,0,0,C2,f"CGBT-{n}","Contactos auxiliares de cada interruptor." if n==1 else None),
    ("Analizador de red del cuadro",0,0,0,0,15,C2,f"CGBT-{n}","Modbus TCP." if n==1 else None)]))
bt+= [
 ("CENTROS DE CONTROL DE MOTORES DE PRODUCCIÓN (CCM) (42 uds.)",[
  ("Estado de la protección general",0,42,0,0,0,C2,"CCM","Los estados y alarmas de cada motor se cuentan en la hoja PRODUCCIÓN."),
  ("Analizador de red",0,0,0,0,630,C2,"CCM","Modbus TCP.")]),
 ("CUADROS SECUNDARIOS (22 uds.)",[
  ("Estado de las protecciones (1 por protección, 320 en total)",0,320,0,0,0,C2,"CS","Contactos auxiliares de cada interruptor.")]),
 ("DESCARGADORES DE SOBRETENSIONES DE LOS CGBT (4 uds.)",[
  ("Fin de vida útil / desconexión",0,4,0,0,0,C2,"DST")]),
 ("BATERÍAS DE CONDENSADORES CON FILTRO DE ARMÓNICOS (4 uds.)",[
  ("Alarma general del regulador",0,4,0,0,0,C2,"BC")]),
 ("SISTEMA DE ALIMENTACIÓN ININTERRUMPIDA (SAI)",[
  ("Alarma general",0,1,0,0,0,C2,"SAI"),
  ("Funcionamiento en baterías",0,1,0,0,0,C2,"SAI"),
  ("Estado, carga, autonomía y alarmas",0,0,0,0,20,C2,"SAI","Modbus TCP / SNMP.")]),
 ("CUADRO DE TRANSFERENCIA AUTOMÁTICA (ATS) DEL SAI",[
  ("Fuente activa red 1 / red 2",0,2,0,0,0,C2,"ATS"),
  ("Alarma general",0,1,0,0,0,C2,"ATS"),
  ("Transferencia imposible",0,1,0,0,0,C2,"ATS"),
  ("By-pass manual",0,1,0,0,0,C2,"ATS"),
  ("Medidas y estados",0,0,0,0,10,C2,"ATS")]),
 ("RECTIFICADORES Y CUADROS DE CORRIENTE CONTINUA (48 Vcc y 24 Vcc)",[
  ("Alarma general",0,2,0,0,0,C2,"RECT"),
  ("Alarma de batería de bajo umbral",0,2,0,0,0,C2,"RECT"),
  ("Medidas del rectificador",0,0,0,0,30,C2,"RECT")]),
]
section("BAJA TENSIÓN - FUERZA","BT",bt)
section("BAJA TENSIÓN - ILUMINACIÓN","ILU",[
 ("LÍNEAS DALI, CONTROL INDIVIDUAL (salas técnicas y edificio anejo) (2 uds.)",[
  ("Estado de alimentación de la línea",0,2,0,0,0,C2,"DALI-I"),
  ("Alarma de la línea",0,2,0,0,0,C2,"DALI-I"),
  ("Orden general de encendido",0,0,0,2,0,C2,"DALI-I","Respaldo cableado del encendido."),
  ("Estados, regulación y fallos por luminaria (6 por luminaria, 50 luminarias) y generales de la línea (7)",0,0,0,0,314,C2,"DALI-I","BACnet MS/TP al controlador del CCI-02.")]),
 ("LUMINARIAS DE EMERGENCIA CON AUTODIAGNÓSTICO (17 estancas con emergencia)",[
  ("Estado, resultado de test y batería",0,0,0,0,51,C2,"EMER","Por el bus DALI.")]),
 ("CIRCUITOS DE ALUMBRADO EXTERIOR (10 proyectores y 10 apliques)",[
  ("Estado del circuito",0,2,0,0,0,C2,"ALE"),
  ("Orden de encendido / apagado",0,0,0,2,0,C2,"ALE","Por horario y sensor crepuscular.")]),
])
section("SANEAMIENTO","SAN",[
 ("POZO DE BOMBEO DE LA ENTRADA A GALERÍA (2 bombas, 1+1)",[
  ("Nivel del pozo",1,0,0,0,0,C3,"PA"),
  ("Estado de marcha de cada bomba",0,2,0,0,0,C3,"PA"),
  ("Fallo / disparo de cada bomba",0,2,0,0,0,C3,"PA"),
  ("Nivel máximo",0,1,0,0,0,C3,"PA"),
  ("Nivel de desbordamiento",0,1,0,0,0,C3,"PA"),
  ("Orden de marcha de cada bomba",0,0,0,2,0,C3,"PA")]),
])
section("PROTECCIÓN CONTRA INCENDIOS","PCI",[
 ("CENTRAL DE DETECCIÓN DE INCENDIOS (EXISTENTE, AMPLIADA)",[
  ("Alarma general, prealarma y evacuación",0,3,0,0,0,C3,"CDI","Solo lectura."),
  ("Avería, desconexión y fallo de alimentación",0,3,0,0,0,C3,"CDI"),
  ("Fallo de comunicaciones y estado del sistema",0,2,0,0,0,C3,"CDI")]),
 ("SECTORES DE INCENDIOS NUEVOS (edificio anejo y sala de transformadores y cuadros) (2 uds.)",[
  ("Alarma del sector",0,2,0,0,0,C3,"SEC"),
  ("Avería del sector",0,2,0,0,0,C3,"SEC")]),
 ("GRUPO DE BOMBEO CONTRA INCENDIOS (EXISTENTE)",[
  ("Presión de la red de extinción",1,0,0,0,0,C3,"GPCI"),
  ("Estado y alarma de la bomba eléctrica",0,2,0,0,0,C3,"GPCI"),
  ("Estado y alarma de la bomba diésel",0,2,0,0,0,C3,"GPCI"),
  ("Estado de la bomba jockey",0,1,0,0,0,C3,"GPCI"),
  ("Fallo de red",0,1,0,0,0,C3,"GPCI"),
  ("Nivel bajo de combustible",0,1,0,0,0,C3,"GPCI"),
  ("Presostatos de arranque",0,3,0,0,0,C3,"GPCI"),
  ("Interruptores de flujo del anillo de BIE",0,1,0,0,0,C3,"GPCI","Anillo existente al que se conectan las 4 BIE nuevas.")]),
])
section("SEGURIDAD","SEG",[
 ("CONTACTOS DE APERTURA DE CUADROS (CCI-02 y armario CT)",[
  ("Alarma de intrusión en cuadro",0,2,0,0,0,C2,"CAP")]),
 ("CONTACTOS DE APERTURA DE CUADROS (CCI-03 y 2 racks del cuarto RMS)",[
  ("Alarma de intrusión en cuadro",0,3,0,0,0,C3,"CAP")]),
 ("CENTRAL DE CONTROL DE ACCESOS E INTRUSIÓN",[
  ("Estados generales (alarma, avería, armado, sabotaje)",0,4,0,0,0,C3,"CAI"),
  ("Estados integrados",0,0,0,0,8,C3,"CAI")]),
 ("CENTRAL DE MEGAFONÍA DE EVACUACIÓN (EN 54-16)",[
  ("Estado de funcionamiento",0,1,0,0,0,C3,"MEG"),
  ("Avería general",0,1,0,0,0,C3,"MEG"),
  ("Evacuación en curso",0,1,0,0,0,C3,"MEG","Disparo desde la central de detección de incendios.")]),
 ("PUERTAS CON CONTROL DE ACCESOS (2 uds.)",[
  ("Estado de puerta, cerradura y alarmas",0,0,0,0,8,"Integración","PCA","Desde la plataforma de accesos; el mando no pasa por el SCI.")]),
 ("CÁMARAS DE VIDEOVIGILANCIA (4 uds.)",[
  ("Estado y avería",0,0,0,0,8,"Integración","CAM","Desde la plataforma de vídeo.")]),
 ("MONITORIZACIÓN AMBIENTAL DEL CUARTO RMS",[
  ("Temperatura, humedad, puertas, fugas y medidas",0,0,0,0,5,"Integración","RMS","SNMP.")]),
])
# totals
put('toth',{2:"TOTAL. INSTALACIONES DEL EDIFICIO (CCI-02, ARMARIO DEL CT Y CCI-03)"},('B','L'))
r0=row[0]
for title,sc,subs in SECTIONS:
  put('sys',{3:"SUBTOTAL. "+title,9:sc, **{c:"="+"+".join(f"{L(c)}{s}" for s in subs) for c in range(4,9)}})
r1=row[0]-1
put('tot',{2:"TOTAL. INSTALACIONES DEL EDIFICIO", **{c:f"=SUM({L(c)}{r0}:{L(c)}{r1})" for c in range(4,9)}},('B','C'))
put('blank')
put('note',{3:"EA: entradas analógicas; ED: entradas digitales; SA: salidas analógicas; SD: salidas digitales; INT: señales integradas por comunicaciones (sin borna). Cantidades totales por fila. Las señales de producción (CCI-01A a CCI-01H) se recogen en la hoja PRODUCCIÓN."})
last=row[0]-1
ws.print_area=f"A1:M{last}"
# header
def sethdr(w,proj,doc,anejo):
  for r in range(2,6):
    for c in range(1,14):
      v=w.cell(r,c).value
      if v=='PROYECTO:': w.cell(r,c+4).value=proj if c+4<=13 else None
  for r in range(2,6):
    lab=[w.cell(r,c).value for c in range(1,14)]
    for c,v in enumerate(lab,1):
      if v in ('PROYECTO:','UBICACIÓN:','DOCUMENTO:','ANEJO:'):
        # value is the next non-empty cell to the right
        for cc in range(c+1,14):
          if w.cell(r,cc).value not in (None,''):
            w.cell(r,cc).value={'PROYECTO:':proj,'UBICACIÓN:':'Aeropuerto Adolfo Suárez Madrid-Barajas','DOCUMENTO:':doc,'ANEJO:':anejo}[v]; break
sethdr(ws,"Nueva Planta Térmica Terminal 4 (PTT4)","Apéndice. Listado de puntos de las instalaciones del edificio","Anejo XX.XX. Sistema de Control de Instalaciones (SCI)")

# ---------------- PRODUCCIÓN ----------------
wp=wb['PRODUCCIÓN']
src=openpyxl.load_workbook(SRC)['Hoja1']
NCP=11
for m in list(wp.merged_cells.ranges):
  if m.min_row>=7: wp.unmerge_cells(str(m))
for r in range(7,wp.max_row+1):
  for c in range(1,NCP+2):
    cell=wp.cell(r,c); cell.value=None; cell._style=copy.copy(wp.cell(1,1)._style)
  wp.row_dimensions[r].height=None
wp.conditional_formatting=type(wp.conditional_formatting)()
LAST=408
for r in range(7,LAST+1):
  for c in range(1,NCP+1):
    s=src.cell(r,c); d=wp.cell(r,c)
    d.value=s.value; d._style=copy.copy(s._style)
  wp.row_dimensions[r].height=src.row_dimensions[r].height
for m in src.merged_cells.ranges:
  if 7<=m.min_row<=LAST and m.max_col<=NCP: wp.merge_cells(str(m))
wp.cell(408,2).value="TOTAL. PLANTA TÉRMICA TERMINAL 4"
wp.cell(8,11).value="UBICACIÓN"; wp.cell(8,11)._style=copy.copy(wp.cell(8,10)._style)
wp.column_dimensions['K'].width=22
wp.print_area=f"A1:L{LAST}"
sethdr(wp,"Nueva Planta Térmica Terminal 4 (PTT4)","Apéndice. Listado de puntos de producción","Anejo XX.XX. Sistema de Control de Instalaciones (SCI)")
wb.save(OUT)
print("ok",last)
