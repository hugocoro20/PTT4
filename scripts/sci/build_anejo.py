# -*- coding: utf-8 -*-
"""Genera el Anejo SCI de PTT4 a partir del ANEJOBMS de PTT4S (python-docx)."""
import copy, sys, re
from docx import Document
from PIL import Image

ROOT = __import__("pathlib").Path(__file__).resolve().parents[2]
A = sys.argv[1:] + [None] * 3
SRC = A[0] or str(ROOT / 'teleco/PTT4S_referencia/PTT4S-AYEL-PCD-GEN-ANE-INS-BMS-GEN-0000-V00-ANEJOBMS.docx')
OUT = A[1] or str(ROOT / 'datos/salida/PTT4-AYEL-PCD-GEN-ANE-INS-BMS-GEN-0000-V00-ANEJOBMS.docx')
FIG = A[2] or str(ROOT / 'datos/salida/fig_sci')
d = Document(SRC)
body = d.element.body

# ---------------------------------------------------------------- utilidades
def runs_text(p): return ''.join(r.text for r in p.runs)

def set_text(p, text):
    """Sustituye el texto conservando el formato del primer run; si el primer run es
    un prefijo en negrita (p. ej. 'Modelo 1:') y el nuevo texto empieza igual, lo conserva."""
    rs = p.runs
    if not rs:
        p.add_run(text); return
    keep = 0
    if len(rs) > 1 and rs[0].bold and text.startswith(rs[0].text) and rs[0].text.strip():
        keep = 1
        rest = text[len(rs[0].text):]
        rs[1].text = rest
        for r in rs[2:]: r._r.getparent().remove(r._r)
        return
    rs[0].text = text
    for r in rs[1:]: r._r.getparent().remove(r._r)

def find(start, nth=0):
    hits = [p for p in d.paragraphs if p.text.startswith(start)]
    if len(hits) <= nth: raise KeyError(start)
    return hits[nth]

def rw(start, text): set_text(find(start), text)

def delete(start):
    p = find(start); p._p.getparent().remove(p._p)

def insert_after(p, text):
    new = copy.deepcopy(p._p); p._p.addnext(new)
    from docx.text.paragraph import Paragraph
    np_ = Paragraph(new, p._parent); set_text(np_, text); return np_

def fill_table(t, rows):
    """rows: lista de listas para las filas de datos (la fila 0 es cabecera)."""
    need = len(rows) + 1
    while len(t.rows) > need: t._tbl.remove(t.rows[-1]._tr)
    while len(t.rows) < need: t._tbl.append(copy.deepcopy(t.rows[-1]._tr))
    for i, row in enumerate(rows, start=1):
        for j, val in enumerate(row):
            cell = t.rows[i].cells[j]
            ps = cell.paragraphs
            set_text(ps[0], val)
            for extra in ps[1:]: extra._p.getparent().remove(extra._p)

def all_paragraphs():
    for p in d.paragraphs: yield p
    for t in d.tables:
        for r in t.rows:
            for c in r.cells:
                for p in c.paragraphs: yield p
    for s in d.sections:
        for part in (s.header, s.first_page_header, s.footer, s.first_page_footer):
            for p in part.paragraphs: yield p
            for t in part.tables:
                for r in t.rows:
                    for c in r.cells:
                        for p in c.paragraphs: yield p

# ------------------------------------------------- 1. sustituciones globales
GLOBAL = [
    (', situado en la Terminal 4 Satélite,', ','),
    ('centro de proceso de datos de la Terminal 4 Satélite', 'centro de proceso de datos del aeropuerto'),
    ('CPD de la T4S', 'CPD del aeropuerto'),
    ('Nueva Planta Térmica T4S', 'Nueva Planta Térmica T4'),
    ('Planta Térmica T4S', 'Planta Térmica T4'),
    ('anejos 06.02 a 06.06 de Baja Tensión e Iluminación, Protección Contraincendios, Climatización, Fontanería y Producción de Frío y Calor',
     'anejos 06.02, 06.03, 06.05, 06.06 y 06.09 de Baja Tensión e Iluminación, Protección Contraincendios, Fontanería, Producción de Frío y Calor y Alta Tensión'),
    ('Anejo 06.04 de Climatización', 'Anejo 06.06 de Instalación de Producción de Frío y Calor'),
    ('Anejo de Protección Contra Incendios', 'Anejo 06.03 de Instalación de Protección Contraincendios'),
    ('ANEJO 06.11', 'ANEJO XX.XX'), ('Anejo 06.11', 'Anejo XX.XX'),
    ('PTT4S', 'PTT4'), ('Terminal 4 Satélite', 'Terminal 4'),
    ('la T4S', 'la T4'), ('T4S', 'T4'),
    ('20/10/2025', '27/11/2026'), ('Septiembre 2026', 'Noviembre 2026'),
]
for p in all_paragraphs():
    for r in p.runs:
        t = r.text
        for a, b in GLOBAL:
            if a in t: t = t.replace(a, b)
        if t != r.text: r.text = t
    # frases partidas entre runs
    full = p.text
    if any(a in full for a, _ in GLOBAL) and not p._p.xpath('.//w:drawing') and not p._p.xpath('.//w:fldChar'):
        for a, b in GLOBAL: full = full.replace(a, b)
        set_text(p, full)

# ------------------------------------------------------------- 2. capítulos 1 y 4
rw('La Nueva Planta Térmica de la Terminal 4 (PTT4)' if any(p.text.startswith('La Nueva Planta Térmica de la Terminal 4 (PTT4)') for p in d.paragraphs) else 'La nueva Planta Térmica de la Terminal 4',
   'La Nueva Planta Térmica de la Terminal 4 (PTT4) del Aeropuerto Adolfo Suárez Madrid-Barajas constituye una infraestructura crítica para la operación del aeropuerto: de ella depende la producción centralizada de agua fría y caliente que climatiza los edificios de la T4, esto es, el Dique, el Facturador y el Procesador. El proyecto transforma la actual central de cogeneración en una planta electrificada de bombas de calor que trabaja de forma conjunta con las enfriadoras centrífugas existentes, y amplía el edificio con un edificio anejo, un recinto de aerotermia y un nuevo centro de transformación. Una instalación de esta naturaleza no puede explotarse de forma manual ni local; requiere un sistema de control y supervisión que gobierne de manera automática la producción térmica, vigile de forma continua el resto de instalaciones del edificio y traslade toda esa información a las plataformas de supervisión centralizada del gestor aeroportuario.')

rw('Este anejo es transversal',
   'Este anejo es transversal por naturaleza. Cada disciplina define en su propio anejo los equipos que instala y sus prestaciones; este documento define qué se supervisa de cada uno de ellos, cómo se conecta, con qué protocolo se integra y en qué cuadro de control se concentra. Para este proyecto, el recuento asciende a 942 señales físicas y 2.736 señales integradas por comunicaciones en la producción de frío y calor, y a 721 señales físicas y 1.368 integradas en las instalaciones propias del edificio, y se resume en el apéndice de este documento.')

rw('Integración Transversal (Subsistemas):',
   'Integración Transversal (Subsistemas): El sistema orquestará la monitorización y control de la producción térmica (unidades de aerotermia, bombas de calor de media y alta temperatura, enfriadoras centrífugas existentes, intercambiadores de recuperación de calor, torres de refrigeración existentes y grupos de bombeo primario y secundario), de los circuitos hidráulicos de frío, intermedio, media temperatura, alta temperatura y condensación, de la ventilación del edificio, de la red de distribución eléctrica en alta y baja tensión, del alumbrado, de los servicios de agua y el saneamiento, y de la supervisión de la protección contra incendios.')

rw('La nomenclatura de las instancias adoptará',
   'La nomenclatura de las instancias adoptará el formato <nombreNormalizado>_<tipoEquipo>_<idEquipo>, empleando como raíz los códigos de control ya definidos en el listado de puntos de producción del proyecto: PC-AE para los paneles de las unidades de aerotermia, PC-MT y PC-AT para las bombas de calor de media y alta temperatura, PC-EI y PC-EX para las enfriadoras existentes, y los formatos CBP para el bombeo primario de cada equipo, BS para el bombeo secundario y BR para el bombeo de recuperación, seguidos del circuito (CF, CI, CMT, CAT o CT) y del equipo. De este modo existe trazabilidad directa entre la documentación de proyecto, los esquemas de principio y la base de datos de supervisión.')

p = find('Módulo de CPU:')
set_text(p, p.text.replace('la producción se reparte en seis cuadros independientes, uno por subsistema,', 'la producción se reparte en seis cuadros independientes, uno por zona de producción,'))

t5 = [t for t in d.tables if t.rows[0].cells[0].text.strip() == 'Cuadro' and 'Ubicación' in t.rows[0].cells[1].text][0]
fill_table(t5, [
 ['CCI-01A a CCI-01F. Control de producción térmica (11 cajas)', 'Edificio anejo, sala de frío, sala AT, sala de transformadores, planta primera y zona de producción existente',
  'Seis cuadros, uno por zona de producción: secundarios de frío en el edificio anejo (01A), bombas de calor de media temperatura en la sala de frío (01B), bombas de calor de alta temperatura, circuito intermedio y secundarios de media y alta temperatura en la sala AT (01C), aerotermia y su bombeo primario (01D), recuperación de calor en la planta primera (01E) y enfriadoras y torres existentes con el circuito de condensación (01F). Concentran el mayor volumen de señales cableadas y los buses de campo de los variadores y contadores de energía térmica. Su composición y recuento se detallan en el apartado de producción de frío y calor.'],
 ['CCI-02. Control eléctrico (4 cajas)', 'Sala de cuadros de baja tensión',
  'Función eminentemente integradora. Recoge por comunicaciones Modbus TCP los analizadores de red de los cuatro CGBT y de los centros de control de motores, el SAI y su cuadro de transferencia automática y los rectificadores, y por cableado los estados y disparos de las protecciones de los CGBT, de los centros de control de motores y de los cuadros secundarios, los descargadores de sobretensiones y las baterías de condensadores. Integra asimismo los controladores DALI del alumbrado, los circuitos de alumbrado exterior y los contactos magnéticos de apertura de los cuadros de su zona.'],
 ['Armario de control del CT (1 caja)', 'Centro de transformación CT-PTT4',
  'Interfaz de campo de SIGIDEL 4.0 para las catorce celdas de media tensión y los ocho transformadores, con pasarela IEC 61850, selector local/remoto y sinóptico. Se describe en el apartado de alta tensión.'],
 ['CCI-03. Control de ventilación, saneamiento, protección contra incendios y seguridad (1 caja)', 'Edificio anejo',
  'Ventilación de la sala de bombas de calor de alta temperatura y extracción del edificio anejo, setas de parada y detección de fugas de refrigerante, supervisión a nivel de cuadro de la climatización y ventilación existentes del edificio, condiciones exteriores, pozo de bombeo de saneamiento, supervisión de la central de detección y del grupo de presión contra incendios existentes, centrales de control de accesos e intrusión y megafonía de evacuación.'],
])
rw('Además de los cuadros anteriores, se instalará',
   'Además de los cuadros anteriores, se instalará un armario de control y comunicaciones en el nuevo centro de transformación, conforme a lo descrito en el apartado correspondiente a la disciplina de alta tensión.')
rw('En total, la planta dispone de',
   'En total, la planta dispone de nueve cuadros con diecisiete cajas: once en los seis cuadros de producción, cuatro en el CCI-02, una en el armario del centro de transformación y una en el CCI-03. El recuento de señales de los cuadros del edificio se recoge en el Apéndice. Listado de puntos del Anejo XX.XX.')
rw('La climatización de los locales del edificio es hidráulica',
   'La climatización y la ventilación propias del edificio existente no se modifican en el proyecto y conservan su control actual. El sistema de control de instalaciones las supervisa a nivel de cuadro desde el CCI-03, con su estado de funcionamiento, su alarma general y la temperatura de la sala de control, de modo que su integración completa queda abierta a una renovación futura de esas instalaciones sin modificar la arquitectura de control.')

p = find('Sistema de producción: pruebas de arranque secuencial')
set_text(p, 'Sistema de producción: pruebas de arranque secuencial de las bombas de calor y de las enfriadoras, modulación de válvulas según demanda térmica, control de bombas primarias y secundarias de forma local en los PLCs, y verificación de la coordinación con las torres de refrigeración existentes y con el sistema de recuperación de calor.')

rw('La integración de las instalaciones de la PTT4 en la plataforma',
   'La integración de las instalaciones de la PTT4 en la plataforma de supervisión central del aeropuerto permitirá una visibilidad operacional unificada, control remoto, gestión de alarmas y generación de informes agregados. Los autómatas de los cuadros de control de instalaciones actuarán como puntos de agregación de datos. La conexión física de subida hacia los servidores se realizará a través de la red de control de la planta y de la red OT del aeropuerto, atravesando los cortafuegos de frontera del centro de cableado principal (CCP), conforme a la segmentación definida en el apartado 4.2, y en ningún caso a través de la Red Multiservicio corporativa.')

rw('La PTT4 no es un sistema aislado',
   'La PTT4 no es un sistema aislado: su información debe alcanzar los sistemas centrales del aeropuerto y coordinarse con el resto de centrales térmicas, en particular con la @@SAT@@, con la que comparte el anillo de fibra óptica de control entre centrales. Los entronques físicos de las nuevas redes de control con las existentes quedan definidos como se detalla:')
rw('Entronque de la red de control con la RMS',
   'Entronque de la red de control con la red OT del aeropuerto: se materializa en el rack principal del CCP de la planta, situado en el cuarto RMS de la planta baja, de 43,68 m², donde los conmutadores industriales de los cuadros de control cierran su anillo. El elemento de frontera no es un enrutador, sino una pareja de cortafuegos industriales en alta disponibilidad con inspección del protocolo industrial, que interconecta la red de control de la planta con el cortafuegos de la red de operación del aeropuerto conforme a la figura de arquitectura de seguridad facilitada por la División TIC. La subida se realiza por dos troncales de fibra óptica redundantes, con trazados independientes y rematadas en repartidores distintos, conforme al Anejo 06.01 de Instalaciones de Comunicaciones.')
rw('Entronque con el sistema eléctrico central',
   'Entronque con el sistema eléctrico central: la señalización del centro de transformación CT-PTT4 se envía a SIGIDEL 4.0 a través del anillo de fibra óptica redundante de la red OT, mediante el conmutador industrial gestionado de nivel 2/3 de su armario de control.')
rw('Frontera con la central eléctrica CE4',
   'Frontera con la central eléctrica CE1: la alimentación en media tensión del nuevo centro de transformación procede de la central eléctrica CE1 adyacente, mediante doble acometida que reaprovecha las líneas de los antiguos motogeneradores MG5 y MG6, conforme al Anejo 06.09 de Alta Tensión. La frontera se sitúa en las celdas de llegada del CT-PTT4: el presente proyecto integra la señalización de dichas celdas y de los transformadores, mientras que las celdas de salida de la CE1, sus enclavamientos y su maniobra permanecen en el ámbito de la propia central eléctrica y de SIGIDEL 4.0.')
p = find('Frontera con la T4:')
set_text(p, 'Frontera con la T4: la planta alimenta a la terminal mediante los circuitos de frío (7-13 °C), media temperatura (43-63 °C) y alta temperatura (63-83 °C), con grupos secundarios independientes hacia el Dique y hacia el Facturador y el Procesador. El sistema de control de la PTT4 gobierna la producción y el bombeo secundario y supervisa la impulsión y el retorno a la salida de la planta. El gobierno de las estaciones terciarias, del bombeo intermedio de media temperatura situado en el Procesador y de las unidades de tratamiento de aire de la terminal permanece en el sistema de edificio terminal existente y en los proyectos de ampliación del Procesador y del Dique Norte, con los que se intercambian por comunicaciones las demandas térmicas y las consignas de impulsión; no existen enclavamientos cableados entre la planta y las unidades terminales de la T4.')
insert_after(p, 'Frontera con las instalaciones existentes de la planta: las enfriadoras centrífugas EI-1 a EI-6 y EX-1 a EX-4 y las torres de refrigeración híbridas se mantienen con sus paneles de control propios; el sistema de control de instalaciones asume su secuenciación y su supervisión a través del cuadro CCI-01F, con la renovación de la instrumentación de campo (interruptores de flujo y sondas de temperatura) prevista en el Anejo 06.06 de Instalación de Producción de Frío y Calor. La climatización y la ventilación propias del edificio existente conservan su control y se supervisan a nivel de cuadro desde el CCI-03.')

rw('El CCP de la planta se acomete mediante',
   'El CCP de la planta, situado en el cuarto RMS de la planta baja, se acomete mediante dos troncales de fibra óptica redundantes rematadas en repartidores distintos, con trazados independientes, conforme al Anejo 06.01 de Instalaciones de Comunicaciones. Los puntos de red se resuelven en cobre de categoría 6A o mediante roseta de fibra óptica en función de su distancia al repartidor, conforme a la normativa de telecomunicaciones del aeropuerto.')

ti = [t for t in d.tables if t.rows[0].cells[0].text.strip() == 'Interfaz'][0]
for r in ti.rows[1:]:
    c0 = r.cells[0].text
    if c0.startswith('Detección de fugas de refrigerante'):
        set_text(r.cells[1].paragraphs[0], 'Puesta en marcha de la ventilación de la sala de máquinas afectada')
        set_text(r.cells[2].paragraphs[0], 'Cuadro CCI-03')
    if c0.startswith('Red de control contra la red multiservicio'):
        set_text(r.cells[0].paragraphs[0], 'Red de control contra la red OT del aeropuerto')
        set_text(r.cells[2].paragraphs[0], 'Servidores de supervisión en el CPD del aeropuerto, a través de los cortafuegos de frontera')
    if c0.startswith('Detección de incendios contra ventilación'):
        set_text(r.cells[1].paragraphs[0], 'Paro de la ventilación de las salas afectadas y liberación de puertas')

# ------------------------------------------------------------- 3. producción (6.1)
rw('Bloque A. Control del proceso',
   'Bloque A. Control del proceso de producción térmica destinado a la T4. El apartado de producción de frío y calor desarrolla el control del proceso cuyo producto, agua fría y agua a media y alta temperatura, se destina a la climatización del Dique, el Facturador y el Procesador de la Terminal 4. Comprende los equipos de producción nuevos y existentes, los circuitos hidráulicos, el bombeo primario y secundario y la impulsión hasta la salida de la planta, frontera a partir de la cual la distribución interior de la terminal y sus estaciones terciarias quedan bajo el sistema de supervisión de Edificio Terminal existente.')
rw('Regulación automática de los equipos de producción:',
   'Regulación automática de los equipos de producción: catorce bombas de calor aire-agua de aerotermia (AE-1 a AE-14, una de ellas en reserva), cinco bombas de calor agua-agua de media temperatura (MT-1 a MT-5), tres bombas de calor agua-agua de alta temperatura (AT-1 a AT-3) y las diez enfriadoras centrífugas existentes (EI-1 a EI-6 en el interior y EX-1 a EX-4 en el exterior), en función de consignas de temperatura, caudal o demanda térmica.')
rw('Gestión de las torres de refrigeración',
   'Coordinación con las torres de refrigeración híbridas existentes (seis ventiladores y dos balsas): marcha y paro de los ventiladores, temperatura de salida de torre y estado del llenado y del tratamiento de agua, conforme a las exigencias de prevención de la legionelosis del Real Decreto 487/2022, sin modificar su equipamiento propio.')
rw('Gestión del sistema de recuperación de calor',
   'Gestión del sistema de recuperación de calor (INT-1 e INT-2), que transfiere el calor residual del circuito de condensación al circuito intermedio cuando coexisten demandas de frío y de calor.')
p = find('Cada equipo de producción dispone de panel de control propio')
set_text(p, p.text.replace('Los cuadros de producción CCI-01A a CCI-01F se cablean', 'Los cuadros de producción CCI-01A a CCI-01F se cablean') + ' Las enfriadoras existentes se integran a través de la pasarela de comunicaciones de su panel, sin modificar su control frigorífico.')
rw('La ilustración siguiente resume el esquema de principio',
   'La ilustración siguiente resume el esquema de principio de la producción y la distribución: cada familia de equipos se conecta a sus circuitos a través de su bombeo primario, los cinco colectores reparten el agua a los grupos secundarios y éstos la entregan al Dique y al Facturador y Procesador de la terminal.')
rw('El sistema de control se dimensiona para cinco bombas',
   'El sistema de control se dimensiona para la totalidad de los equipos de producción: catorce unidades de aerotermia, cinco bombas de calor de media temperatura, tres de alta temperatura y diez enfriadoras existentes. El bombeo se agrupa del modo siguiente: cincuenta y seis bombas de aerotermia, dos por unidad sobre el circuito de frío y dos sobre el intermedio; veintitrés bombas de media temperatura en cuatro grupos sobre los circuitos de frío, intermedio, media temperatura y condensación; ocho bombas de alta temperatura en dos grupos 3+1 sobre los circuitos intermedio y de alta temperatura; doce bombas de recuperación de calor en dos grupos 5+1, sobre los circuitos de condensación e intermedio; los grupos primarios existentes de las enfriadoras, con veinte bombas; y los grupos secundarios, con cuatro bombas (3+1) de frío al Dique, seis (5+1) de frío al Facturador y Procesador, tres (2+1) y cuatro (3+1) de media temperatura y dos (1+1) y tres (2+1) de alta temperatura hacia esos mismos destinos.')
rw('El conjunto asciende a ciento veintidós bombas',
   'El conjunto asciende a ciento cuarenta y una bombas, de las que ciento veintiuna son nuevas y disponen de variador de frecuencia conforme al Anejo 06.06 de Instalación de Producción de Frío y Calor. Cada bomba aporta al sistema la orden de marcha y paro y el estado de funcionamiento cableados, y las nuevas, además, las variables del variador integradas por comunicaciones. La nomenclatura de cada equipo se toma del listado de puntos de producción del proyecto.')
p = find('La guía de control del proyecto describe')
set_text(p, p.text.replace('el autómata maestro del cuadro CCI-01A ejecuta', 'el autómata maestro del cuadro CCI-01C ejecuta'))
rw('Con la marcha de un equipo refrigerado por agua se pone en servicio',
   'Las torres de refrigeración híbridas existentes se mantienen con su equipamiento y su control propio de ventiladores, balsas y tratamiento. Con la marcha de un equipo refrigerado por agua, el autómata habilita la torre y el bombeo de condensación asociado, supervisa la temperatura de salida de torre, el estado de los ventiladores y las alarmas del tratamiento de agua, y registra los parámetros exigidos por el Real Decreto 487/2022, rotando las torres para igualar sus horas de uso.')
rw('El sistema de recuperación está formado por dos intercambiadores',
   'El sistema de recuperación está formado por dos intercambiadores de placas (INT-1 e INT-2) de 5,4 MW de potencia de intercambio cada uno, situados en la planta primera, en el espacio que ocupaban las calderas eléctricas, con una capacidad máxima de recuperación de 10,8 MW, equivalente al caudal de las unidades de aerotermia trabajando al 100 %. Transfieren el calor residual del circuito de condensación al circuito intermedio, del que toman su foco las bombas de calor agua-agua de media y alta temperatura. Cada intercambiador dispone de bombeo de recuperación en el lado de condensación y en el lado intermedio, controlado por temperatura, de válvulas de regulación, de sondas de temperatura de entrada y salida, de interruptores de flujo y de contadores de energía térmica.')

t11 = [t for t in d.tables if t.rows[0].cells[0].text.strip() == 'Equipo tipo' and 'AE-1' in t.rows[1].cells[0].text][0]
fill_table(t11, [
 ['Bombas de calor aire-agua de aerotermia (AE-1 a AE-14) y su bombeo primario', '28 EA · 126 ED · 126 SD · 1.344 INT'],
 ['Bombas de calor agua-agua de media temperatura (MT-1 a MT-5) y su bombeo primario', '40 EA · 73 ED · 20 SA · 68 SD · 378 INT'],
 ['Bombas de calor agua-agua de alta temperatura (AT-1 a AT-3) y su bombeo primario', '18 EA · 14 ED · 6 SA · 8 SD · 192 INT'],
 ['Enfriadoras centrífugas interiores existentes (EI-1 a EI-6)', '36 EA · 24 ED · 12 SA · 12 SD · 324 INT'],
 ['Enfriadoras centrífugas exteriores existentes (EX-1 a EX-4)', '24 EA · 16 ED · 8 SA · 8 SD · 216 INT'],
 ['Recuperación de calor (INT-1 e INT-2) y su bombeo', '16 EA · 16 ED · 4 SA · 12 SD · 96 INT'],
 ['Circuito de frío: colectores, secundarios al Dique y al Facturador y Procesador', '32 EA · 10 ED · 10 SD · 84 INT'],
 ['Circuito intermedio: colector y depósito de inercia', '18 EA'],
 ['Circuito de media temperatura: colectores y secundarios', '10 EA · 7 ED · 7 SD · 54 INT'],
 ['Circuito de alta temperatura: colectores y secundarios', '10 EA · 6 ED · 5 SD · 48 INT'],
 ['Circuito de condensación: regulación de recuperación', '3 EA · 1 SA'],
 ['Torres de refrigeración existentes (TR-1 a TR-3)', '26 EA · 14 ED · 13 SD'],
 ['Llenado, expansión y tratamiento de los cuatro circuitos cerrados', '55 EA'],
])
for p in d.paragraphs:
    if p.style.name in ('Caption',) or 'Descrip' in p.style.style_id if p.style is not None else False:
        for r in p.runs:
            if 'Señales por unidad de equipo de producción de frío y calor' in r.text:
                r.text = r.text.replace('Señales por unidad de equipo de producción de frío y calor', 'Señales por equipo y circuito de producción de frío y calor')
for p in d.paragraphs:
    if p.style.name == 'table of figures' and 'Señales por unidad de equipo de producción' in p.text:
        for r in p.runs:
            r.text = r.text.replace('Señales por unidad de equipo de producción de frío y calor', 'Señales por equipo y circuito de producción de frío y calor')
rw('Las señales que aporta cada tipo de equipo de esta disciplina son las siguientes, expresadas por unidad. El total del proyecto resulta de multiplicar cada bloque por el número de unidades instaladas, conforme a la metodología del apéndice.',
   'Las señales que aporta cada familia de equipos y cada circuito de esta disciplina son las siguientes, expresadas para el conjunto de unidades instaladas conforme al listado de puntos de producción del proyecto.')
rw('Los tipos anteriores se componen del modo siguiente.',
   'Los bloques anteriores proceden del listado de puntos de producción del proyecto, depurado con tres criterios para el dimensionado del hardware. En primer lugar, las alarmas que el autómata genera por lógica, como la discrepancia entre orden y estado, la temperatura fuera de rango o la incoherencia entre contador e interruptor de flujo, no ocupan canal físico y se tratan como variables internas del autómata, con 525 variables de este tipo. En segundo lugar, las órdenes y estados de marcha de las bombas se tipifican como salidas y entradas digitales, y los contadores de energía térmica como señales integradas por comunicaciones. Y en tercer lugar, la señalización de las bombas primarias, que el listado recoge tanto en el bloque del equipo como en el del circuito, se contabiliza una sola vez. Cada bomba de calor aporta, cableadas, la orden de marcha y paro, la orden de modo, los estados y órdenes de las válvulas de compuerta todo o nada de cada circuito, la consigna y la posición de la válvula de regulación, y las sondas de temperatura y los interruptores de flujo de sus intercambiadores. Por comunicaciones se integran las variables del panel del fabricante, del variador de cada bomba y del contador de energía térmica. Los servicios auxiliares de cada circuito (llenado, vasos de expansión y tratamiento químico) se gobiernan desde el cuadro de producción de la sala en la que se ubican.')
rw('Aplicando cada tipo al número de unidades instaladas',
   'Con los criterios anteriores, la producción suma 316 EA, 306 ED, 51 SA y 269 SD, esto es, 942 señales físicas, y 2.736 señales integradas por comunicaciones. Con el criterio de cajas fijado en el apartado 4.4, las señales se reparten en seis cuadros de control, uno por zona de producción, cada uno con su autómata y los armarios de ampliación de entradas y salidas necesarios:')
t12 = [t for t in d.tables if t.rows[0].cells[0].text.strip() == 'Cuadro' and 'Señales físicas' in t.rows[0].cells[2].text][0]
fill_table(t12, [
 ['CCI-01A. Edificio anejo', 'Grupos secundarios de frío al Dique (3+1) y al Facturador y Procesador (5+1), contadores y temperaturas de impulsión y retorno a la terminal.', '20 · 10 · 1 · 10 = 41 / 108 / 1'],
 ['CCI-01B. Sala de frío', 'Bombas de calor de media temperatura MT-1 a MT-5 (paneles, válvulas y sondas), su bombeo primario y servicios auxiliares del circuito de frío.', '55 · 46 · 20 · 41 = 162 / 276 / 2'],
 ['CCI-01C. Sala AT', 'Bombas de calor de alta temperatura AT-1 a AT-3, circuito intermedio, secundarios de media y alta temperatura y servicios auxiliares de los circuitos intermedio, de media y de alta temperatura. Autómata maestro de la central.', '93 · 39 · 6 · 32 = 170 / 342 / 2'],
 ['CCI-01D. Aerotermia', 'Unidades de aerotermia AE-1 a AE-14 y sus cincuenta y seis bombas primarias sobre los circuitos de frío e intermedio.', '42 · 126 · 0 · 126 = 294 / 1.344 / 3'],
 ['CCI-01E. Planta primera', 'Intercambiadores de recuperación INT-1 e INT-2, válvulas de regulación y bombeo de recuperación.', '16 · 16 · 4 · 12 = 48 / 96 / 1'],
 ['CCI-01F. Producción existente', 'Enfriadoras EI-1 a EI-6 y EX-1 a EX-4 con su bombeo primario, torres de refrigeración y circuito de condensación.', '90 · 69 · 20 · 48 = 227 / 570 / 2'],
])
rw('El total de la producción asciende, por tanto,',
   'El total de la producción asciende, por tanto, a 942 señales físicas y 2.736 integradas, repartidas en once cajas. El recuento incorpora los criterios del proyecto: la supervisión de los dos estados de cada válvula de compuerta motorizada, la integración del variador de cada bomba nueva además de su orden y estado cableados, la inclusión del sistema de recuperación de calor y de los grupos secundarios, y la integración completa de las variables de los paneles de los equipos nuevos y existentes.')

# ------------------------------------------------------------- 4. climatización (6.2)
rw('Frente a la producción térmica, destinada al servicio de la terminal',
   'Frente a la producción térmica, destinada al servicio de la terminal, las instalaciones de climatización y ventilación propias del edificio se limitan en este proyecto a la ventilación de los locales afectados por la reforma y a la supervisión de las instalaciones existentes, que el proyecto no modifica. El nodo de control de esta disciplina es el cuadro CCI-03.')
rw('La climatización de las estancias es hidráulica', 'La supervisión se articula como sigue:')
rw('Grupo de bombeo de climatización:',
   'Ventilación de la sala de bombas de calor de alta temperatura: dos cajas de ventilación centrífugas de catorce mil metros cúbicos por hora en ejecución ATEX, que aseguran como mínimo seis renovaciones por hora y la extracción por puntos bajos exigida a la sala de máquinas por el Reglamento de seguridad para instalaciones frigoríficas. Se cablean a borna su estado, su disparo térmico y su orden de marcha, junto con el selector de mando y las tres setas de parada de emergencia.')
rw('Climatizador y unidad de recuperación de calor:',
   'Extracción del edificio anejo: extractor de techo de la sala de bombeo, con su estado, su alarma y su orden de marcha cableados al cuadro CCI-03.')
rw('Fancoils de cuatro tubos:',
   'Climatización y ventilación existentes del edificio: se mantienen con su control propio. El sistema recoge a nivel de cuadro su estado de funcionamiento y su alarma general, la temperatura de la sala de control y la de las salas de transformadores y de cuadros, de modo que el operador dispone de la supervisión completa del edificio sin intervenir en instalaciones que el proyecto no modifica.')
rw('Ventiladores y extractores de cubierta',
   'Ventilación existente de la nave de producción de frío: la sala ya cumple los requisitos de ventilación del reglamento de instalaciones frigoríficas, con extracción por puntos altos y bajos. Se supervisan a nivel de cuadro su estado y su alarma, y se dispone de una orden de marcha forzada asociada a la detección de fugas de refrigerante.')
rw('Compuertas motorizadas de aire exterior',
   'Detección de fugas de refrigerante: dado que la carga de refrigerante de la instalación supera los 500 kg, los equipos incorporan detectores propios; su alarma se integra en el CCI-03 y actúa sobre la ventilación de la sala afectada.')
rw('El esquema de principio de ventilación del proyecto fija',
   'El censo de equipos de esta disciplina procede de los anejos de producción de frío y calor y de baja tensión: dos cajas de ventilación centrífugas ATEX en la sala de bombas de calor de alta temperatura, un extractor de techo en el edificio anejo, tres setas de parada de emergencia, un selector de mando, la detección de fugas de refrigerante y la supervisión a nivel de cuadro de la ventilación de la nave de frío y de la climatización existente. Ningún ventilador de este alcance lleva variador de frecuencia.')
t13 = [t for t in d.tables if t.rows[0].cells[0].text.strip() == 'Equipo tipo' and 'Condiciones ambientales' in t.rows[1].cells[0].text][0]
fill_table(t13, [
 ['Condiciones ambientales exteriores (T, HR y radiación solar)', '3 EA'],
 ['Caja de ventilación ATEX de arranque directo', '2 ED · 1 SD'],
 ['Extractor de techo de arranque directo', '2 ED · 1 SD'],
 ['Selector de mando de la ventilación', '1 ED'],
 ['Seta de parada de emergencia de la ventilación', '1 ED'],
 ['Detector de fuga de refrigerante con enclavamiento de ventilación', '1 ED'],
 ['Señal de incendio a la ventilación (enclavamiento)', '1 ED'],
 ['Ventilación existente de la nave de frío (supervisión de cuadro y marcha forzada)', '4 ED · 1 SD'],
 ['Climatización existente del edificio (supervisión de cuadro y temperatura de la sala de control)', '1 EA · 2 ED'],
 ['Sonda de temperatura ambiente de sala técnica', '1 EA'],
])
rw('Ante alarma de incendio confirmada, la actuación sobre esta disciplina',
   'Ante alarma de incendio confirmada, la actuación sobre esta disciplina se resuelve por enclavamiento cableado punto a punto, con la parada de la ventilación de las salas afectadas, sin que dicha maniobra dependa de la disponibilidad del bus ni de la plataforma de supervisión. Del mismo modo, la alarma de fuga de refrigerante pone en marcha la extracción de la sala de máquinas afectada. Este enclavamiento se cablea desde la detección de fugas al circuito de mando de los ventiladores y se replica en el autómata, que registra la maniobra.')

# ------------------------------------------------------------- 5. AT, ILU, BT
p = find('El PLC de cada armario de control concentrará')
set_text(p, 'El PLC del armario de control concentrará las señales de estado, alarmas y medidas de los relés de protección y de las celdas del CT-PTT4, así como la señalización de los transformadores asociados. La instalación proyectada comprende un nuevo centro de transformación con catorce celdas, alimentado desde la central eléctrica CE1 mediante doble acometida, y ocho transformadores de 2.500 kVA que alimentan, dos a dos, los cuatro cuadros generales de baja tensión de la planta.')
p = find('El control de la iluminación interior se realizará')
set_text(p, p.text.replace('se instalarán dos controladores DALI-2 de cuatro canales, uno por cada cuatro líneas DALI,', 'se instalarán dos pasarelas DALI-2, una por cada línea DALI,'))
rw('La totalidad de las luminarias interiores del edificio incorpora',
   'La nueva instalación de alumbrado se limita a las zonas reformadas, esto es, la sala de transformadores, la sala de cuadros de baja tensión y el edificio anejo, además del alumbrado exterior, conforme al Anejo 06.02 de Baja Tensión e Iluminación. La totalidad de las nuevas luminarias interiores incorpora equipo direccionable. El alcance de regulación previsto es el siguiente.')
rw('El pasillo de circulación se regula',
   'Las salas de transformadores y de cuadros y el edificio anejo se gobiernan a través del bus DALI, con encendido, apagado y regulación desde el sistema de control según la programación horaria y el mando local que corresponda a cada uso.')
rw('Las luminarias situadas en estancias con aporte de luz natural',
   'Las luminarias de emergencia incorporan autodiagnóstico, cuyo resultado se integra en el sistema por el mismo bus.')
rw('El resto de estancias del edificio, esto es,',
   'El alumbrado de las zonas no reformadas del edificio existente conserva su mando actual y no se integra en el sistema.')
delete('La totalidad del alumbrado interior del edificio, incluido el de emergencia')
delete('La extracción de aseos y vestuarios se gobierna')
rw('La granularidad del control es la decisión',
   'La granularidad del control es la decisión que mayor efecto tiene sobre el recuento de señales de esta disciplina. El control por grupo mediante un canal supone del orden de 87 señales integradas por línea; con dos canales, del orden de 167; y el control individual por luminaria, del orden de seis señales por luminaria, si bien este último habilita el conocimiento del estado de cada balasto y con él el mantenimiento predictivo del alumbrado. Dado el número reducido de luminarias nuevas, se adopta control individual en todas ellas: cincuenta luminarias estancas en dos líneas DALI, de las que diecisiete incorporan batería de emergencia con autodiagnóstico, lo que supone 365 señales integradas.')
rw('La instalación comprende cuatro Cuadros Generales de Baja Tensión',
   'La instalación comprende cuatro Cuadros Generales de Baja Tensión (CGBT), alimentados cada uno desde dos de los ocho transformadores de 2.500 kVA, cuarenta y dos centros de control de motores de los equipos de producción y bombeo y veintidós cuadros secundarios, conforme al listado de cuadros del Anejo 06.02 de Baja Tensión e Iluminación. Todos los interruptores de máxima corriente dispondrán de contactos auxiliares, uno abierto y otro cerrado, para su tratamiento por la gestión técnica centralizada, e irán provistos de relés electrónicos.')
rw('El respaldo por grupo electrógeno se resuelve en media tensión',
   'El respaldo de la alimentación se resuelve en media tensión, en el ámbito de la central eléctrica CE1 y de SIGIDEL 4.0, por lo que la conmutación entre fuentes queda fuera del alcance de la supervisión de baja tensión de la planta; el sistema de control registra únicamente la presencia de tensión en barras de cada cuadro general.')
p = find('Dada la criticidad de la instalación, los Sistemas de Alimentación Ininterrumpida')
set_text(p, p.text + ' Los equipos rectificador-cargador de baterías de 48 Vcc y 24 Vcc, que alimentan los servicios de control y señalización, se integran igualmente por comunicaciones con su estado y sus alarmas de red, de batería y de defecto a tierra.')
tb = [t for t in d.tables if t.rows[0].cells[0].text.strip() == 'Equipo tipo' and 'Cuadro general de baja tensión' in t.rows[1].cells[0].text][0]
for r in tb.rows[1:]:
    c0 = r.cells[0].text
    if c0.startswith('Cuadro general de distribución'):
        set_text(r.cells[0].paragraphs[0], 'Centro de control de motores con analizador')
        set_text(r.cells[1].paragraphs[0], '1 ED · 15 INT')
    if c0.startswith('Variador de frecuencia'):
        set_text(r.cells[0].paragraphs[0], 'Rectificador-cargador de baterías (48 Vcc y 24 Vcc)')
        set_text(r.cells[1].paragraphs[0], '2 ED · 15 INT')

# ------------------------------------------------------------- 6. FON y SAN
hp = [p for p in d.paragraphs if p.text.startswith('Sistema de control de Fontanería (FON)')][0]
set_text(hp, 'Sistema de control de llenado y tratamiento de circuitos (FON)')
rw('El sistema de control de fontanería se encarga',
   'El proyecto no modifica las instalaciones de fontanería del edificio existente, por lo que el alcance de esta disciplina en el sistema de control se limita a los servicios de agua asociados a los circuitos de producción, gobernados desde el cuadro de producción de la sala en la que se ubican e integrados en la red OT bajo el estándar Modbus TCP.')
rw('El abastecimiento procede de la red del aeropuerto',
   'Cada circuito cerrado, de frío, intermedio, media y alta temperatura, dispone de sistema de llenado con filtro, contador, válvula de retención, desconector hidráulico, válvula de llenado automático y válvulas de corte, con diámetro DN40 conforme al RITE, y de vasos de expansión dimensionados según UNE 100155. El sistema de control supervisa el caudal de llenado, el estado de la válvula solenoide y la presión de los vasos de expansión, y genera alarma ante un consumo de reposición anómalo, indicativo de fuga.')
rw('Los equipos de tratamiento de agua (descalcificadores',
   'El tratamiento anticorrosión y biocida se aplica mediante inyectores vinculados a la válvula solenoide del sistema de llenado de cada circuito, con control continuo de los parámetros de calidad del agua y regulación de pH. El sistema registra de forma segregada los consumos de reposición siguientes:')
rw('Consumo humano (Aseos y vestuarios).', 'Reposición del circuito de frío.')
rw('Consumo de reposición para climatización', 'Reposición del circuito intermedio.')
rw('Consumo para baldeo y limpieza.', 'Reposición de los circuitos de media y alta temperatura.')
rw('Consumo de la red de protección contra incendios, según se detalla', 'Reposición de las torres de refrigeración existentes, conforme al Real Decreto 487/2022.')
for s in ('El grupo de presión se integra como esclavo', 'Las salas de agua fría sanitaria y de agua caliente sanitaria', 'La producción de agua caliente sanitaria se resuelve'):
    delete(s)
tf = [t for t in d.tables if t.rows[0].cells[0].text.strip() == 'Equipo tipo' and 'Aljibe de agua potable' in t.rows[1].cells[0].text][0]
fill_table(tf, [
 ['Llenado, expansión y tratamiento de circuito cerrado de frío, media o alta temperatura (caudal de llenado, válvula solenoide, vasos de expansión y tratamiento químico)', '14 EA', ''],
 ['Llenado, expansión y tratamiento del circuito intermedio', '13 EA', ''],
])
# mover la ilustración 11 al apartado de saneamiento
cap11 = [p for p in d.paragraphs if p.text.startswith('Ilustración') and 'fontanería, saneamiento y bombeo' in p.text and p.style.name != 'table of figures'][0]
img11 = cap11._p.getprevious()
san_tab_cap = [p for p in d.paragraphs if 'Señales por unidad de equipo de saneamiento' in p.text and p.style.name != 'table of figures'][0]
intro_san = san_tab_cap._p.getprevious()   # párrafo «Las señales que aporta...»
intro_san.addprevious(img11); intro_san.addprevious(cap11._p)
for p in all_paragraphs():
    for r in p.runs:
        if 'Conexión de los equipos de fontanería, saneamiento y bombeo' in r.text:
            r.text = r.text.replace('Conexión de los equipos de fontanería, saneamiento y bombeo', 'Conexión del pozo de bombeo de saneamiento')
rw('El sótano de la planta dispone de un sistema de bombas de achique',
   'En el tramo de entrada a la galería, en el edificio anejo, se dispone un pozo de achique para la recogida de las aguas residuales y de las posibles fugas de la instalación de producción, con dos bombas en configuración 1+1 de caudal unitario superior al 125 % del caudal de aportación, conforme al Anejo 06.05 de Fontanería. Su inundación comprometería el acceso a la galería y la continuidad del servicio, por lo que el sistema de control de instalaciones lo supervisa y controla desde el cuadro CCI-03, conforme a los criterios siguientes.')
rw('Cada cuadro de control de los pozos de bombeo dispondrá',
   'El cuadro de maniobra del pozo se cablea a borna al cuadro CCI-03, que lo gobierna desde la red de control. El SCADA supervisará:')

# ------------------------------------------------------------- 7. PCI
rw('Extinción (PCI-EXT)', 'Extinción y abastecimiento (PCI-EXT)')
rw('Debido a la naturaleza crítica y la normativa específica de seguridad (RIPCI)',
   'Debido a la naturaleza crítica y a la normativa específica de seguridad (RIPCI), el equipamiento de protección contra incendios opera con su propio control autónomo. El SCADA de instalaciones realiza su monitorización, sin capacidad de mando (solo lectura), para garantizar la supervisión desde el Centro de Control.')
rw('La reserva de agua contra incendios está constituida',
   'La protección por agua de la planta se apoya en la red existente: las cuatro nuevas bocas de incendio equipadas de 25 mm, una en el edificio anejo y tres en el edificio existente, se conectan al anillo de BIE actual, abastecido por el grupo de bombeo contra incendios existente, que se integra en el sistema de control en modo de supervisión, sin capacidad de mando, a partir de las señales disponibles en su cuadro de control. Las salas de transformadores y de cuadros se protegen con extintores portátiles de dióxido de carbono, sin instalación automática de extinción, conforme al Anejo 06.03 de Instalación de Protección Contraincendios.')
delete('Los dos conjuntos de depósitos se comunican')
rw('Nivel analógico del depósito de reserva', 'Presión del colector de impulsión del grupo de presión.')
delete('Presión de la red de extinción (bloop)')
rw('Estado, marcha y alarma de cada uno de los tres equipos de bombeo',
   'Estado, marcha y alarma de cada uno de los equipos de bombeo del grupo existente, junto con el fallo de red y la señalización de los presostatos de arranque.')
for s in ('Posición supervisada de la totalidad de las válvulas', 'Consumo de agua de la red de extinción', 'Estado del sistema de tratamiento y renovación del agua de la reserva',
          'Estado y disparo por zona de la instalación automática de extinción', 'El agente extintor de las salas técnicas'):
    delete(s)
rw('La central analógica de detección de incendios será del modelo homologado',
   'La detección de incendios se resuelve sobre la central analógica existente del edificio, que se reaprovecha y se amplía con los nuevos dispositivos, en coherencia con el parque instalado y con los repuestos y la formación del servicio de mantenimiento. La central se conecta al sistema de control mediante contactos libres de potencial y, en su caso, mediante pasarela de comunicaciones certificada.')
rw('El sistema de detección se organiza, conforme al esquema de principio, en dos centrales',
   'Los nuevos dispositivos de campo, conforme al Anejo 06.03 de Instalación de Protección Contraincendios, son ocho detectores ópticos analógicos, siete pulsadores de alarma y cuatro sirenas de notificación, situados en el edificio anejo y en la antigua nave de motogeneradores que alberga los nuevos transformadores. Se incorporan a la central existente formando dos nuevos sectores de supervisión: el edificio anejo y las salas de transformadores y de cuadros.')
rw('Los dispositivos de campo son detectores de humo y temperatura',
   'El sistema de control de instalaciones recibe de la central el estado, la alarma y la avería generales y, para los nuevos sectores, la alarma y la avería por sector, sin capacidad de mando sobre el equipamiento de protección contra incendios.')
rw('Interacción con Climatización (CLI):',
   'Interacción con Ventilación (CLI): paro inmediato de la ventilación forzada de las salas afectadas, salvo la que la sectorización requiera mantener en servicio.')
delete('Las compuertas cortafuegos objeto de supervisión y mando')
tp = [t for t in d.tables if t.rows[0].cells[0].text.strip() == 'Equipo tipo' and 'Central de detección' in t.rows[1].cells[0].text][0]
fill_table(tp, [
 ['Central de detección existente (interfaz general)', '8 ED', ''],
 ['Sector de incendios nuevo (alarma y avería)', '2 ED', ''],
 ['Grupo de presión contra incendios (existente, solo supervisión)', '1 EA · 11 ED', ''],
 ['Módulo de entrada y salida direccionable de la central de detección (interfaz con el sistema de control)', '1 ED · 1 SD', ''],
])
tm = [t for t in d.tables if t.rows[0].cells[0].text.strip() == 'Causa'][0]
fill_table(tm, [
 ['Alarma de incendio confirmada en el sector', 'Ventilación forzada de las salas afectadas', 'Paro inmediato', 'Contacto libre de potencial desde módulo de salida de la central, cableado al cuadro de mando del ventilador', 'Ventilador parado'],
 ['Alarma de incendio confirmada en el sector', 'Ventiladores de extracción de las salas afectadas (Anejo 06.06)', 'Arranque, si la sectorización lo requiere', 'Contacto desde módulo de salida de la central, cableado al cuadro del ventilador', 'Según el Anejo 06.06'],
 ['Alarma de incendio confirmada en el sector', 'Cerraduras electromagnéticas de las puertas de evacuación', 'Liberación', 'Contacto cableado desde la central, sin depender de la red ni del sistema de control de accesos', 'Puerta desbloqueada'],
 ['Alarma de incendio confirmada en el sector', 'Central de megafonía de evacuación', 'Mensaje de evacuación en la zona afectada y de alerta en el resto', 'Contacto cableado desde la central a la entrada de disparo de la megafonía', 'Mensaje activo hasta el rearme'],
 ['Alarma o avería en el sector', 'Sistema de control de instalaciones', 'Señalización en la plataforma de supervisión', 'Integración por sector: una señal de alarma y una de avería', '—'],
 ['Alarma de incendio confirmada', 'Central de bomberos del aeropuerto', 'Comunicación de la incidencia', 'Red de seguridad', '—'],
])

# ------------------------------------------------------------- 8. SEG
rw('Salas y Cuartos Técnicos:',
   'Salas y Cuartos Técnicos: Se instalarán lectoras de tarjetas (RFID de proximidad), cerraduras electrónicas y pulsadores de salida en los accesos al edificio anejo, al centro de transformación, al cuarto RMS y a las salas de transformadores y de cuadros de baja tensión, con el dimensionamiento recogido en el Anejo 06.01 de Instalaciones de Comunicaciones. El estado de las cerraduras se integra por comunicaciones en el sistema de supervisión.')
rw('Accesos técnicos con llave electrónica:',
   'Accesos técnicos con llave electrónica: Los accesos técnicos que el Anejo 06.01 de Instalaciones de Comunicaciones resuelve con cilindro de llave electrónica autónomo, gestionado desde el sistema de llaves del aeropuerto, no se integran en el sistema de control de instalaciones ni aportan señales al listado de puntos.')
rw('El subsistema de videovigilancia protege',
   'El subsistema de videovigilancia protege el perímetro del recinto, los accesos al edificio anejo, al recinto de aerotermia y al centro de transformación, y las salas técnicas de la planta. Las cámaras no se integran en el sistema de control de instalaciones, sino en la plataforma de videovigilancia del aeropuerto; el sistema de control aporta la infraestructura de red y de canalización y recibe únicamente la señalización de estado y avería necesaria para la supervisión de mantenimiento.')
rw('El proyecto contempla treinta y ocho cámaras',
   'El número, el tipo y la ubicación de las cámaras se definen en el Anejo 06.01 de Instalaciones de Comunicaciones. Las cámaras se conectan a la red de vídeo del aeropuerto y graban en su infraestructura central. Con compresión H.265, doce imágenes por segundo y una tasa media de 4 Mbit/s por cámara, la grabación continua durante treinta días, plazo máximo de conservación de las imágenes que admite la normativa de protección de datos, requiere del orden de 1,3 TB por cámara, almacenamiento que se suministra e integra en la infraestructura central junto con las licencias de cámara, de grabación y de visualización de la plataforma vigente del aeropuerto.')

# ------------------------------------------------------------- 9. energía, coordinación, eficiencia
rw('Los contadores de agua segregados por uso descritos',
   'Los contadores de agua de reposición de los circuitos descritos en el apartado de servicios de agua.')
rw('Con fontanería y saneamiento:',
   'Con fontanería y saneamiento: definición de las sondas de nivel del pozo de bombeo, alcance del cuadro de maniobra propio del pozo frente al cuadro de control de instalaciones, y ubicación de los contadores de agua de reposición de los circuitos.')
p = find('Legalización:')
set_text(p, p.text.replace('la separata de las actuaciones de adecuación en el interior de la T4,', 'la separata de las actuaciones de adecuación en las estaciones terciarias de la T4,'))
rw('La implantación del sistema de control se integra en el programa de trabajos',
   'La implantación del sistema de control se integra en el programa de trabajos del proyecto, que establece un plazo de ejecución de treinta y cinco meses. El suministro de los equipos de control se incluye en el pedido inicial de materiales; el montaje de canalizaciones, cuadros, instrumentación y comunicaciones se desarrolla en la Fase 5 de instalaciones del edificio y térmicas; y la integración (subfase 5G, dos meses) y la transición operativa y pruebas (subfase 5H, dos meses) preceden a la legalización, la documentación final y la puesta en servicio de la Fase 6, manteniéndose la central plenamente operativa durante todo el proceso. La ilustración siguiente sitúa estas actividades sobre el programa de obra.')
rw('Refrigerantes: Dado que la carga de refrigerante',
   'Refrigerantes: Dado que la carga de refrigerante del sistema supera los 500 kg, los equipos de producción incorporan detectores de refrigerante propios, conforme a lo establecido en el Anejo 06.06 de Instalación de Producción de Frío y Calor. El sistema de control integrará la señal de detección de fuga y ejecutará el enclavamiento con la ventilación forzada de la sala, que garantizará un mínimo de seis renovaciones de aire por hora, registrando el evento y generando alarma de máxima prioridad en el centro de control.')
rw('Agua: Se instalarán detectores de fuga de agua',
   'Agua: el consumo de reposición de cada circuito, registrado por su contador de llenado, permite detectar fugas por análisis del consumo, y el nivel del pozo de achique de la entrada a galería alerta de cualquier vertido en la cota inferior de la instalación. Ambas alarmas se clasifican como críticas en el Centro de Control y quedan registradas en el histórico del SCADA.')

# ------------------------------------------------------------- 10. apéndice
ta = [t for t in d.tables if t.rows[0].cells[0].text.strip().startswith('Disciplina (apartado)')][0]
fill_table(ta, [
 ['Producción de Frío y Calor  / (6.1), destino T4', '13 bloques de equipo y circuito. Mayoritariamente cableada: 316 EA, 306 ED, 51 SA y 269 SD, 942 señales físicas, y 2.736 señales integradas de los paneles de los equipos, variadores y contadores de energía térmica. Seis cuadros de control (CCI-01A a CCI-01F).'],
 ['Climatización y Ventilación  / (6.2), destino PTT4', '10 tipos. Cableada: ventilación de la sala AT y del edificio anejo, setas, detección de fugas y supervisión de cuadro de la climatización y la ventilación existentes.'],
 ['Alta Tensión  / (6.3), destino PTT4', '3 tipos. Estados y mandos cableados con selector local/remoto; medidas de los relés de protección integradas.'],
 ['Baja Tensión - Iluminación  / (6.4), destino PTT4', '5 tipos. Mixta: mando cableado por circuito e integración por bus direccionable DALI.'],
 ['Baja Tensión - Fuerza  / (6.5), destino PTT4', '9 tipos. Integradas desde analizadores, SAI, cuadro de transferencia y rectificadores; estados y disparos cableados. Sin mando.'],
 ['Servicios de agua  / (6.6), destino PTT4', '2 tipos. Llenado, expansión y tratamiento de los circuitos, cableados en los cuadros de producción.'],
 ['Saneamiento  / (6.7), destino PTT4', '1 tipo. Cableada en su totalidad.'],
 ['Protección Contra Incendios  / (6.8), destino PTT4', '4 tipos. Cableada en su totalidad y sin capacidad de mando, salvo los enclavamientos de seguridad.'],
 ['Seguridad y Control de Accesos  / (6.9), destino PTT4', '5 tipos. Mixta: contactos de cuadros y señales de megafonía cableados; cerraduras y central de intrusión integradas.'],
 ['Total', '52 tipos y bloques de equipo en nueve disciplinas, de los cuales 13 corresponden al proceso de producción destinado a la T4 y 39 a las instalaciones propias del edificio.'],
])
rw('En el caso de la producción, cuyo censo de equipos está cerrado',
   'En el caso de la producción, cuyo censo de equipos está cerrado, el recuento se ha obtenido aplicando el método anterior y se recoge en el apartado 6.1: 942 señales físicas y 2.736 integradas, que sitúan el desarrollo del sistema de supervisión de la producción en el tramo de 1.000 a 5.000 señales de la tabla de estimación de costes de la Cláusula de Desarrollos SCADA.')
rw('El recuento de las instalaciones propias del edificio',
   'El recuento de las instalaciones propias del edificio, repartido entre los cuadros CCI-02, armario del centro de transformación y CCI-03, se recoge en el Apéndice. Listado de puntos del Anejo XX.XX: 721 señales físicas y 1.368 integradas, de las que 21 se integran directamente en las plataformas de seguridad.')

# ------------------------------------------------------------- 11. figuras
from docx.oxml.ns import qn
rels = d.part.rels
blips = body.findall('.//' + qn('a:blip'))
mapping = {1: 'f1', 4: 'f4', 5: 'f5', 6: 'f6', 7: 'f7', 9: 'f9', 10: 'f10', 11: 'f11', 12: 'f12', 13: 'f13'}
for idx, blip in enumerate(blips, start=1):
    if idx not in mapping: continue
    rid = blip.get(qn('r:embed')); part = rels[rid].target_part
    path = f'{FIG}/{mapping[idx]}.png'
    part._blob = open(path, 'rb').read()
    w, h = Image.open(path).size
    inline = blip
    while inline is not None and inline.tag not in (qn('wp:inline'), qn('wp:anchor')): inline = inline.getparent()
    ext = inline.find(qn('wp:extent')); cx = int(ext.get('cx')); cy = int(cx * h / w)
    ext.set('cy', str(cy))
    for e in inline.iter(qn('a:ext')):
        if e.get('cx') == str(cx) or True: e.set('cy', str(cy)) if e.get('cy') else None

# pasada final sobre todos los w:t (hipervínculos de índices) y tabla 2
for wt in body.iter(qn('w:t')):
    t = wt.text or ''
    t2 = t
    for a, b in GLOBAL:
        if a in t2: t2 = t2.replace(a, b)
    t2 = t2.replace('Señales por unidad de equipo de producción de frío y calor', 'Señales por equipo y circuito de producción de frío y calor')
    t2 = t2.replace('Conexión de los equipos de fontanería, saneamiento y bombeo', 'Conexión del pozo de bombeo de saneamiento')
    if t2 != t: wt.text = t2
for wt in body.iter(qn('w:t')):
    if wt.text and '@@SAT@@' in wt.text: wt.text = wt.text.replace('@@SAT@@', 'nueva Planta Térmica de la Terminal 4 Satélite (PTT4S)')
cp = d.core_properties
for a in ('title','subject','keywords','category','comments','content_status','identifier','description' if hasattr(cp,'description') else 'title'):
    v = getattr(cp, a, None)
    if isinstance(v, str) and v:
        for x, y in GLOBAL: v = v.replace(x, y)
        setattr(cp, a, v)
t2t = [t for t in d.tables if t.rows[0].cells[0].text.strip() == 'Nivel Jerárquico'][0]
for r in t2t.rows[1:]:
    c = r.cells[2]
    if 'CE4' in c.text: set_text(c.paragraphs[0], 'PTT4, T4, CE1')
    if 'PC_MT' in c.text: set_text(c.paragraphs[0], 'PC_MT_1, PC_EI_1, TR_1, BS_CF_FC_1')
d.save(OUT)

# ------------------------------------------------------------- control de restos
d2 = Document(OUT)
txt = '\n'.join(p.text for p in d2.paragraphs) + '\n'.join(c.text for t in d2.tables for r in t.rows for c in r.cells)
for k in ('T4S_','T4S,', 'Satélite', 'CE4', 'CCI-04', 'fancoil', 'climatizador', 'aljibe', 'IG-55', 'enfriadora E-1', 'MT-2 a MT-5', 'AE-12', 'treinta y ocho', 'T4S_'):
    n = txt.count(k)
    if n: print('RESTO', k, n)
print('OK', OUT)

# post-proceso de cabeceras y pies no cargados por python-docx
import zipfile, shutil, os
tmp = OUT + '.tmp'
with zipfile.ZipFile(OUT) as zi, zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as zo:
    for it in zi.infolist():
        data = zi.read(it.filename)
        if re.match(r'word/(header|footer)\d*\.xml', it.filename):
            s = data.decode('utf8')
            s = s.replace('PLANTA TÉRMICA T4S', 'PLANTA TÉRMICA T4').replace('PTT4S', 'PTT4').replace('06.11', 'XX.XX')
            data = s.encode('utf8')
        zo.writestr(it, data)
shutil.move(tmp, OUT)
print('post OK')
