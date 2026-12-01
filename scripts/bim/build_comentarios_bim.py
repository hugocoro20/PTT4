import openpyxl, sys
ROOT = __import__("pathlib").Path(__file__).resolve().parents[2]
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
src=str(ROOT/"ayeus/01_comentarios/REVISION_PTT4_Integrado_clasificado_rev1711.xlsx")
inc=str(ROOT/"ayeus/01_comentarios/MAD_DIN260-23_PRO1349_PTT4_Incidencias.xlsx")
OUT=sys.argv[1] if len(sys.argv)>1 else str(ROOT/"datos/salida/PTT4_Comentarios_COM_SEG_SCI_para_BIM.xlsx")
m={}
for r in openpyxl.load_workbook(src,read_only=True,data_only=True)['PCP'].iter_rows(values_only=True):
    if r and r[-1] and str(r[-1]).startswith('#'): m.setdefault(str(r[-1]).split(',')[0].strip(), r)
ac={}
for r in list(openpyxl.load_workbook(inc,read_only=True,data_only=True)['Incidencias'].iter_rows(values_only=True))[1:]:
    ac[r[1]]=r
def txt(i):
    r=ac.get(i); return (r[6] or '').strip() if r else ''
def doc(i):
    r=ac.get(i); return (r[25] or r[14] or '') if r else ''
def mid(i):
    r=m.get(i); return r[0] if r else ''
OK='Definido en PCD'; AC='A confirmar'
rows=[
('#663','Control de accesos','AccesorioPuerta_CerraduraElectrica, lector de tarjeta, electroimán, pulsador de salida, CuadroControl_Acceso (UCA)',
 'Quitar la UCA y la cerradura eléctrica de las puertas de cuartos técnicos y poner cilindro de llave electrónica tipo Locken con manilla antipánico interior. Lector, electroimán y pulsador solo en puertas con tarjetero (accesos exteriores y zonas de paso). Mantener la filosofía del control de accesos actual de la planta.',AC,
 'El anejo COM PCD v1 dota de lector a CT, sala BT, sala AT y CCP; se revisa para alinearlo con este criterio. Pasar a BIM el listado puerta a puerta cuando quede cerrado.'),
('#666','Control de accesos','Cilindro Locken en puertas; estación de carga de llaves (elemento nuevo)',
 'Cilindro Locken en todos los cuartos eléctricos y en el cuarto del rack (CCP). Añadir una estación de carga de llaves Locken en la planta.',AC,'Ubicación de la estación de carga a fijar (propuesta: junto al acceso del cuarto RMS P00).'),
('#664','Anti-intrusión','Sensor_DetectorPresencia (volumétricos), contactos magnéticos, teclados, sirenas, central de intrusión',
 'Contacto magnético en todos los accesos, volumétricos de triple tecnología en las zonas que lo requieren y teclados de armado/desarmado. Solución PCD: 10 volumétricos (edificio anejo 3, sótano anejo 1, CT 2, sala BT 1, sala AT 1, planta primera 1, CCP 1), 2 teclados (acceso edificio anejo y CCP), 1 sirena exterior (fachada anejo) + 2 interiores (anejo y sala BT), central en armario 2 del CCP y 2 módulos de expansión (anejo y sala BT).',OK,'Contactos magnéticos: uno por hoja en cada acceso controlado.'),
('#665','Videovigilancia','DispositivoAudiovisual_Camara',
 'Diferenciar en el modelo cámaras existentes y nuevas (fase/parámetro). Cubrir todo el perímetro. Solución PCD: 17 cámaras nuevas; 9 tipo bala exteriores (edificio anejo 4, recinto aerotermia 4, acceso exterior CT 1) y 8 minidomos interiores (anejo 2, sótano anejo 1, CT 2, sala BT 1, sala AT 1, CCP 1). Las 4 de aerotermia, fijadas a la estructura de la plataforma con 2 armarios a pie de cámara.',OK,'Si el modelo no tiene las cámaras existentes, BIM debe confirmar si las incorpora como existentes.'),
('#241','Videovigilancia','DispositivoAudiovisual_Camara (tipo)','Cámaras exteriores tipo bala (bullet), no domo.',OK,''),
('#243','Canalizaciones COM','Bandejas de comunicaciones','Corregir la dimensión 200x10. Solución PCD: bandeja de rejilla 300x100 mm en tronco con doble entrada al CCP, 200x60 mm en ramales y 100x60 mm independiente para megafonía.',OK,'Recorrido del orden de 220 m en P00 y 50 m en P10.'),
('#244','Canalizaciones COM','Bandejas de comunicaciones (trazado)','Separación mínima 40 cm a bandejas de BT y 70 cm a MT en paralelo, cruces a 90° con 20 cm, 16 cm a luminarias.',OK,'Revisar el trazado en el modelo frente a las bandejas eléctricas.'),
('#798','Canalizaciones COM','Bandejas de comunicaciones','El cableado de comunicaciones va en bandejas independientes de las eléctricas.',OK,'Comentarios #798 y #799 (duplicado).'),
('#280','Control de accesos','Cilindro Locken en puertas de cuartos técnicos','Apertura con llave Locken en los cuartos de cuadros que no son de uso específico y, en general, en todos los cuartos técnicos.',AC,'Comentario del anejo de BT; mismo criterio que #663/#666.'),
('#133','Seguridad (general)','Cámaras, lectores, contactos, detectores, teclados','La seguridad (CCTV, control de accesos e intrusión) no estaba en planos ni mediciones: modelar todos sus elementos según la solución PCD.',OK,'Ver hoja "Elementos nuevos PCD" y comentarios #663 a #666.'),
('#142','General','Todos los elementos de COM/SEG/SCI','Identificar cada elemento como nuevo, existente a mantener, a modificar o a desmontar (código de colores o parámetro de fase) y los puntos de conexión entre el edificio nuevo y el existente.',OK,'Comentarios #142 y #203.'),
('#783','Control (SCI)','CuadroControl_BMS','Modelar todos los cuadros de control. Solución PCD: 9 cuadros / 17 cajas. CCI-01A edificio anejo (1 caja), CCI-01B sala de frío (2), CCI-01C sala AT (2), CCI-01D aerotermia (3), CCI-01E planta primera, recuperación (1), CCI-01F zona de producción existente (2), CCI-02 sala de cuadros BT (4), armario de control del CT (1), CCI-03 edificio anejo (1).',OK,'Sustituye a los 10 cuadros del PCP (9 en P00 y 1 en P10).'),
('#790','Control alumbrado','Pasarelas/controladores DALI, fuentes de bus','Definir el sistema DALI o eliminarlo. En el anejo SCI PCD los controladores DALI se integran en el CCI-02.',AC,'Coordinar con Electricidad (#594: plano de control de alumbrado). Si se mantiene, modelar las pasarelas DALI.'),
('#6','Arquitectura de red','Armarios rack del CCP (cuarto RMS P00)','Segregación física IT/OT/SCSF. Solución PCD: 2 armarios nuevos de 19" 42U 800x1200 mm en el cuarto RMS P00 (43,68 m²), con pasillos libres de 1,20 m (1,60 m en acceso). Armario 1 RMS; armario 2 seguridad física y red de control. Dos entradas de bandeja 300x100 por techo.',OK,'Relacionado con #2 (PPT cap. 03).'),
('#216','Desmontajes','Elementos de control existentes asociados a equipos retirados','Retirar el cableado y los elementos de control de las instalaciones que se desmontan. Reflejar en la fase de demolición.',OK,'Relacionado con #758 (presupuesto).'),
('#817','Control de accesos','Puerta del vallado LA/LT reubicada','Aclarar si la puerta reubicada lleva control de accesos.',AC,'Proponer cilindro Locken como en los accesos al recinto de aerotermia.'),
]
extra=[
('Megafonía de evacuación','Difusores, central y amplificación','22 difusores nuevos: proyectores 30 W (anejo P00 6, sótano anejo 1, sala de frío 6, sala AT 3, planta primera 2) y 4 altavoces 6 W (sala BT y vestíbulos). Central, amplificadores y baterías en armario 2 del CCP; micrófono en el puesto de control.'),
('Control de accesos','Cilindros de llave electrónica','L01 acceso norte recinto aerotermia, L02 acceso sur recinto aerotermia, L03 paso sótano anejo a galería, L04 sala de intercambiadores P10 (a revisar junto con #663/#666).'),
('Canalizaciones enterradas','Tubos y arquetas COM','2 tubos de 160 mm con arquetas desde el edificio hasta el recinto de aerotermia y hasta el acceso exterior del CT; bandeja bajo la pasarela de mantenimiento hasta los puntos de cámaras.'),
('Acometidas','Tubos de troncales','2 troncales de fibra (48 F OS2) por trazados independientes; 2 tubos rígidos de 63 mm, uno por troncal, desde la entrada al edificio hasta el CCP.'),
('Tomas de red','Cajas de tomas','27 tomas dobles: 2 en edificio anejo y 1 en sala AT, sala de frío, sala BT, CT y planta primera, más tomas de cámaras, UCA, central de intrusión, megafonía y gestión del CCP.'),
]
aud=[('#43','Anexo B de elementos','Las familias de COM/SEG/SCI (CerraduraElectrica, Retenedor, Sensor_DetectorPresencia, CuadroControl_AlarmaPCI, CuadroControl_BMS, CuadroControl_Acceso, soportes de cableado, Camara) son necesarias: incluirlas en el Anexo B.'),
('#110','Anexo B de elementos','CuadroControl_Accesos se mantiene (UCA): incluirlo en el Anexo B.'),
('#60','Colisiones','Comprobar si los soportes de cableado que colisionan con muros son bandejas de comunicaciones.'),
('#61','Colisiones','Ídem #60.'),
('#120','Huecos de paso','Comprobar si alguna bandeja sin hueco es de comunicaciones; prever hueco y sellado EI en los pasos.')]
wb=openpyxl.Workbook()
H=Font(bold=True,color='FFFFFF'); F=PatternFill('solid',fgColor='1F3F78'); W=Alignment(wrap_text=True,vertical='top'); B=Border(*(Side('thin',color='BBBBBB'),)*4)
def sheet(ws,head,data,widths):
    ws.append(head)
    for c in ws[1]: c.font=H; c.fill=F; c.alignment=W
    for d in data: ws.append(list(d))
    for row in ws.iter_rows():
        for c in row: c.alignment=W; c.border=B
    for i,w in enumerate(widths): ws.column_dimensions[chr(65+i)].width=w
    ws.freeze_panes='A2'; ws.auto_filter.ref=ws.dimensions
ws=wb.active; ws.title='Comentarios que afectan a BIM'
sheet(ws,['ID ACC','Nº revisión','Documento','Sistema','Comentario (texto Aena/PM)','Elementos del modelo afectados','Cambio a reflejar en el modelo','Estado','Observaciones'],
 [(i,mid(i),doc(i),s,txt(i),e,c,st,o) for i,s,e,c,st,o in rows],[8,16,24,16,60,32,60,14,40])
for r in ws.iter_rows(min_row=2):
    if r[7].value==AC: r[7].fill=PatternFill('solid',fgColor='FDE3C8')
ws2=wb.create_sheet('Auditoría BIM (COM-SEG-SCI)')
sheet(ws2,['ID ACC','Tipo','Comentario','Indicación de COM/SEG/SCI'],[(i,t,txt(i),n) for i,t,n in aud],[8,20,70,60])
ws3=wb.create_sheet('Elementos nuevos PCD')
sheet(ws3,['Sistema','Elementos','Definición PCD (anejos SCI y COM v1)'],extra,[22,28,100])
ws4=wb.create_sheet('Fuentes revisadas')
sheet(ws4,['Fichero','Contenido','Uso'],[
 ('ACC 03_WIP/PTT4/38-IT/PCD/0. Comentarios DIC PCP/REVISION_PTT4_Integrado_clasificado_rev1711.xlsx','Maestro de comentarios PCP clasificado (rev. 17/11)','Base: comentarios de COM, seguridad y control'),
 ('ACC 03_WIP/PTT4/90_INC/01-PCD/MAD_DIN260-23_PRO1349_PTT4_Incidencias.xlsx','Exportación de incidencias ACC (880), incluida la auditoría BIM','Texto íntegro y auditoría BIM'),
 ('ACC 03_WIP/PTT4/90_INC/01-PCD/REVISION_PTT4_Integrado_disciplinas.xlsx','Versión anterior del maestro por disciplinas','Contraste'),
 ('OneDrive T4/PTT4/COMENTARIOS 16-11/Resumen de incidencias-202611161112.xlsx','Resumen ACC 16/11 (125), incluye #124-#126 de modelos NWD','Contraste'),
 ('ACC 03_WIP/PTT4/99_TEM/abernaber/ABR. Comentarios al modelo de instalaciones para PCP PTT4.xlsx','Comentarios al modelo de valvulería (climatización)','No afecta a COM/SEG/SCI'),
 ('ACC #880 Comentarios MAD SEG / #881 Comentarios MAD TIC','Comentarios en adjuntos de ACC','No revisados: los adjuntos no están en las carpetas sincronizadas'),
],[80,60,45])
wb.save(OUT)
print('ok')
