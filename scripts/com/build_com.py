# -*- coding: utf-8 -*-
"""Genera el Anejo 06.01 de Comunicaciones de PTT4 a partir del COMUNICAC de PTT4S (python-docx)."""
import copy, sys, re, zipfile, shutil
from docx import Document
from docx.oxml.ns import qn
from PIL import Image

ROOT = __import__("pathlib").Path(__file__).resolve().parents[2]
A = sys.argv[1:] + [None] * 3
SRC = A[0] or str(ROOT / 'teleco/PTT4S_referencia/PTT4S-AYEL-PCD-GEN-ANE-INS-COM-GEN-0000-V00-COMUNICAC.docx')
OUT = A[1] or str(ROOT / 'datos/salida/PTT4-AYEL-PCD-GEN-ANE-INS-COM-GEN-0000-V00-COMUNICAC.docx')
FIG = A[2] or str(ROOT / 'datos/salida/fig_com')
d = Document(SRC)
body = d.element.body
exec(open(__import__('pathlib').Path(__file__).with_name('helpers.py'), encoding='utf-8').read())

T = d.tables
# ------------------------------------------------- 1. sustituciones globales
GLOBAL = [
    ('Nueva Planta Térmica T4S', 'Nueva Planta Térmica T4'),
    ('PLANTA TÉRMICA T4S', 'PLANTA TÉRMICA T4'),
    ('Planta Térmica T4S', 'Planta Térmica T4'),
    ('Anejo 06.04 de Climatización', 'Anejo 06.06 de Instalación de Producción de Frío y Calor'),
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
    full = p.text
    if any(a in full for a, _ in GLOBAL) and not p._p.xpath('.//w:drawing') and not p._p.xpath('.//w:fldChar'):
        for a, b in GLOBAL: full = full.replace(a, b)
        set_text(p, full)

def replace_list(first_start, items, n_old):
    """Sustituye una lista de n_old párrafos consecutivos que empieza en first_start por items."""
    p0 = find(first_start)
    olds = [p0]; nxt = p0._p
    for _ in range(n_old - 1):
        nxt = nxt.getnext(); olds.append(nxt)
    set_text(p0, items[0]); last = p0
    for it in items[1:]: last = insert_after(last, it)
    for o in olds[1:]: o.getparent().remove(o)

# ------------------------------------------------- 2. introducción
rw('La nueva Planta Térmica de la Terminal 4',
   'La Nueva Planta Térmica de la Terminal 4 (PTT4) del Aeropuerto Adolfo Suárez Madrid-Barajas transforma la actual central de cogeneración en una planta electrificada de bombas de calor que trabaja junto con las enfriadoras centrífugas existentes. La actuación se compone de un edificio anejo de nueva construcción, de la reforma de las salas del edificio existente, entre ellas las antiguas salas de motogeneradores, que pasan a alojar el nuevo centro de transformación, la sala de cuadros de baja tensión y los equipos de alta temperatura, y de un recinto exterior de aerotermia al norte del edificio. Esa ampliación requiere una infraestructura de comunicaciones que dé soporte a su explotación: la red de datos de los puestos y de la telefonía, la extensión de los sistemas de seguridad física a las nuevas zonas y el transporte de la red de control de las instalaciones hasta la red OT del aeropuerto.')
rw('Esa infraestructura forma parte de la Red Multiservicio',
   'La infraestructura se diseña conforme a la Norma de Requerimientos Técnicos de Comunicaciones de Aena, a la normativa de sistemas de control industrial y de ciberseguridad vigente y a los criterios trasladados por la División TIC y por el área de Seguridad durante la revisión del proyecto. Como principio de diseño, las redes de la Red Multiservicio (IT), de los sistemas de seguridad física (SCSF) y de control de instalaciones (OT) se segregan físicamente, y cualquier intercambio de datos entre ellas se realiza a través de la zona desmilitarizada (PDMZ) del aeropuerto.')
rw('El presente anejo define, dimensiona y justifica',
   'El presente anejo define, dimensiona y justifica la instalación de comunicaciones de la PTT4: el Centro de Cableado Principal (CCP), situado en el cuarto RMS de la planta baja, las acometidas de fibra óptica, el cableado estructurado y sus canalizaciones, la electrónica de red y los sistemas de control de accesos, videovigilancia, anti-intrusión y megafonía de evacuación de las zonas nuevas y reformadas.')
replace_list('El Centro de Cableado Principal (CCP) de la planta', [
    'La adecuación del cuarto RMS de la planta baja, de 43,68 m², como Centro de Cableado Principal de la ampliación, con sus dos armarios, sus sistemas de alimentación ininterrumpida y su puesta a tierra.',
    'Las dos troncales de fibra óptica de la planta, por trazados independientes, en el tramo comprendido entre la entrada de la canalización de servicios al edificio y el CCP, con su canalización.',
    'El cableado estructurado de cobre y de fibra óptica de las zonas nuevas y reformadas, las cajas de tomas y las canalizaciones interiores y enterradas.',
    'El dimensionado de la electrónica de red de la RMS y de la electrónica dedicada de los sistemas de seguridad física y de la red de control, y la reserva de su espacio, alimentación y puertos en el CCP.',
    'Los sistemas de control de accesos, videovigilancia y anti-intrusión del edificio anejo, del centro de transformación, de las salas reformadas y del recinto de aerotermia, su integración en las plataformas existentes del aeropuerto, la megafonía de evacuación y la telefonía IP.',
    'La retirada del cableado de comunicaciones y de control asociado a los equipos que se desmantelan, de modo que el sistema definitivo no conserve cableados sin servicio.',
], 5)
replace_list('El sistema de control de instalaciones, sus cuadros de control', [
    'El sistema de control de instalaciones, sus nueve cuadros de control, sus anillos de control y su integración en las plataformas del aeropuerto, que se desarrollan en el Anejo XX.XX. Sistema de Control de Instalaciones. Este anejo aporta el espacio, la alimentación y las acometidas que la red de control necesita en el CCP.',
    'Los conmutadores de núcleo, de acceso, de seguridad física y de cierre de anillo, los servidores, las licencias de supervisión, los cortafuegos de segmentación entre zonas de seguridad, el mecanismo de acceso remoto y la infraestructura de copias de seguridad, que aporta y gestiona Aena a través de sus áreas de comunicaciones.',
    'Las plataformas centrales existentes de control de accesos, videovigilancia e intrusión del aeropuerto, sobre las que se integran los nuevos elementos.',
], 3)
rw('Este anejo se coordina con el Anejo 06.02',
   'Este anejo se coordina con el Anejo 06.02 de Baja Tensión e Iluminación, que alimenta el CCP y los sistemas de alimentación ininterrumpida; con el Anejo 06.03 de Instalación de Protección Contraincendios, que aporta la detección del CCP, la señal de liberación de las puertas de evacuación y el disparo de la megafonía de evacuación; con el Anejo 06.06 de Instalación de Producción de Frío y Calor y el Anejo 06.09 de Alta Tensión, cuyos equipos se supervisan a través de la red de control; y con el Anejo XX.XX. Sistema de Control de Instalaciones, que utiliza la infraestructura aquí descrita para su red de control. Los elementos de este anejo se valoran en el presupuesto del proyecto.')

# ------------------------------------------------- 3. normativa
rw('Norma Tecnológica de Sistemas de Control Industrial, versión 4.0',
   'Norma Tecnológica de Sistemas de Control Industrial, versión 4.0 de 28 de octubre de 2025: segregación de redes, zonas y conductos, cortafuegos y electrónica de red dedicada para los sistemas de seguridad física.')
rw('Criterios de la División TIC trasladados',
   'Criterios de la División TIC y del área de Seguridad del aeropuerto trasladados en la revisión del proyecto: segregación física de las redes IT, OT y SCSF, intercambio a través de la PDMZ, cortafuegos y acceso remoto aportados por Aena, uso de cableado U/UTP de categoría 6A, perfil ONVIF S y compatibilidad de las cámaras con la plataforma de vídeo, separaciones entre canalizaciones y verificación de la capacidad de grabación.')
rw('IEEE 802.3 (Ethernet y alimentación PoE',
   'IEEE 802.3 (Ethernet y alimentación PoE, 802.3at y 802.3bt), IEEE 802.1Q (redes lógicas), IEEE 802.1X (control de acceso a la red), perfil ONVIF S, y serie IEC 62443.')

# ------------------------------------------------- 4. arquitectura
rw('La red de la planta se organiza en torno a un único',
   'La red de la ampliación se organiza en torno a un único Centro de Cableado Principal, situado en el cuarto RMS de la planta baja, en el que confluyen el cableado horizontal de las zonas nuevas y reformadas, las acometidas de fibra óptica y los anillos de la red de control. Desde el CCP la planta se conecta a las redes del aeropuerto por dos troncales de fibra óptica independientes, con fibras asignadas de forma exclusiva a cada red, de modo que el corte de una de ellas no interrumpe ningún servicio. Los anillos de fibra de la red de control recuperan la comunicación en menos de 50 ms ante el corte de un tramo.')
rw('La infraestructura física es común',
   'La canalización es común, pero los servicios se reparten en tres redes físicamente segregadas, cada una con su electrónica, sus fibras y sus latiguillos, conforme a la Norma Tecnológica y al criterio de la División TIC para este aeropuerto: la separación mediante redes lógicas sobre una misma electrónica no se considera suficiente. Cualquier intercambio de datos entre sistemas de distintos entornos se realiza a través de un componente de la PDMZ del aeropuerto que actúa como intermediario. En consecuencia se distinguen tres bloques de electrónica en el CCP.')
fill_table(T[2], [
    ['RMS de usuarios (IT)', 'Puestos de trabajo, telefonía IP y gestión de la infraestructura del CCP', 'Conmutadores de núcleo y de acceso del armario 1, con salida a la RMS por fibras dedicadas de las dos troncales'],
    ['Seguridad física (SCSF)', 'Videovigilancia, control de accesos, anti-intrusión y supervisión de la megafonía de evacuación', 'Conmutadores dedicados del armario 2, con salida a la red de seguridad física y a sus plataformas a través de los cortafuegos de segmentación que aporta Aena'],
    ['Red de control (OT)', 'Anillos de los cuadros de control de instalaciones y del armario de control del centro de transformación', 'Conmutadores de cierre de anillo del armario 2, con salida a la red OT del aeropuerto a través de los cortafuegos de segmentación que aporta Aena, conforme al Anejo XX.XX. Sistema de Control de Instalaciones'],
])
rw('Dentro de cada bloque, los servicios se separan',
   'Dentro de cada red, los servicios se separan en redes lógicas conforme a IEEE 802.1Q, con redes independientes para la gestión de la electrónica y para cada servicio. Todo el tráfico entre redes lógicas atraviesa el cortafuegos correspondiente, con política de denegación por defecto, y ningún equipo de conmutación encamina tráfico entre redes lógicas por sí mismo.')
replace_list('Puertos no utilizados de la electrónica', [
    'Puertos no utilizados de la electrónica de red deshabilitados y control de acceso a la red conforme a IEEE 802.1X donde el equipo final lo admita.',
    'Gestión de la electrónica desde una red de gestión propia del mismo nivel de seguridad que la red que conmuta.',
    'Acceso remoto de mantenimiento exclusivamente a través del mecanismo corporativo que proporcione y administre Aena en cada momento, con doble factor de autenticación. El proyecto no incorpora accesos remotos propios.',
    'Direccionamiento conforme al plan de la División TIC. Para la red de control se reserva un rango con prefijo de 29 bits para los equipos y otro con prefijo de 27 bits para la traducción de direcciones, y la interconexión entre el cortafuegos de la red OT del aeropuerto y la red de control de la planta se representa en la arquitectura de seguridad.',
    'Conforme al Modelo 2A de la Norma Organizativa declarado en el Anejo XX.XX. Sistema de Control de Instalaciones, los cortafuegos de segmentación entre zonas de seguridad (IT, PDMZ, OT y SCSF), los servidores y sus licencias los aporta y gestiona Aena, con independencia del expediente. El proyecto reserva en el CCP el espacio, la alimentación y los puertos necesarios para su instalación.',
    'La criticidad de los sistemas es la que asigna la normativa interna de Aena; los niveles de prioridad de alarmas y de servicio que se citan en este anejo son niveles internos de diseño y no la sustituyen.',
], 5)

# ------------------------------------------------- 5. CCP
rw('El CCP concentra la totalidad de la infraestructura',
   'El CCP concentra la infraestructura de comunicaciones de la ampliación. Se sitúa en el cuarto RMS existente de la planta baja, de 43,68 m², local de uso exclusivo de comunicaciones que se adecúa para alojar los dos nuevos armarios con los pasillos de servicio que exige la NRTC, sin afectar a los equipos existentes que permanecen en él.')
fill_table(T[3], [
    ['Ubicación y acceso', 'Cuarto RMS de la planta baja, de uso exclusivo, con acceso controlado mediante lector de tarjeta, electroimán y contacto magnético', 'NRTC, apartado 4.1, y criterio de la División TIC'],
    ['Superficie', '43,68 m², que superan el mínimo de 3,2 × 2,4 m para dos armarios, más el espacio del cuadro eléctrico y de los equipos de detección y extinción', 'Criterio de la División TIC'],
    ['Pasillos', 'Libres alrededor de los armarios, de 1,20 m como mínimo, y de 1,60 m en el pasillo de acceso', 'NRTC, apartado 4.1.4'],
    ['Altura y forjado', 'Forjado superior impermeabilizado y capacidad de carga de 500 kg/m²', 'NRTC, apartados 4.1.14 y 4.1.15'],
    ['Puerta', 'Resistencia al fuego EI2 90, apertura hacia el exterior, barra antipánico interior y cerradero eléctrico con lector de tarjetas', 'NRTC, apartado 4.1.11'],
    ['Compartimentación', 'Puertas EI 90 y paramentos EI 120, con sellado de todos los pasos de instalaciones', 'NRTC, apartado 4.1.12'],
    ['Climatización', 'Equipo autónomo, 19 a 23 °C con variación máxima de 5 °C por hora, humedad relativa del 45 al 50 %, 10 renovaciones por hora y 250 W/m² de disipación (10,9 kW para el local)', 'NRTC, apartado 4.1.10'],
    ['Iluminación', '500 lux y alumbrado de emergencia en la cara interior de la puerta', 'NRTC, apartado 4.1.6'],
    ['Protección contra incendios', 'Detección y extintor de polvo', 'NRTC, apartado 4.1.12'],
    ['Puesta a tierra', 'Pletina individual unida a la tierra general del edificio, resistencia inferior a 3 Ω y fugas inferiores a 500 mA', 'NRTC, apartado 4.1.13'],
    ['Servidumbres', 'Ninguna tubería de agua, saneamiento o extinción atraviesa el local ni discurre sobre él; detección de fugas bajo el falso suelo si lo hubiera', 'NRTC, apartados 4.1.19 y 4.1.20'],
    ['Entradas de canalización', 'Dos entradas dedicadas de bandeja de rejilla de 300 × 100 mm, por techo', 'Ocupación de la Tabla 4'],
])
rw('La disciplina de arquitectura prevé el acceso independiente',
   'Las señales de temperatura, humedad, fallo del equipo de climatización y estado de los sistemas de alimentación ininterrumpida del CCP se integran en el sistema de control de instalaciones.')
rw('El CCP aloja dos armarios individuales',
   'El CCP aloja dos armarios nuevos individuales de 19 pulgadas, de 42 U y 800 × 1.200 mm, cada uno con su función, de modo que la segregación física de las redes se mantiene también en el bastidor:')
rw('Armario 1, RMS:',
   'Armario 1, RMS: repartidores de fibra óptica de las dos troncales, paneles de categoría 6A del cableado horizontal, conmutadores de núcleo y distribución y conmutador de acceso con alimentación PoE+, y SAI de rack 1.')
rw('Armario 2, control y seguridad física:',
   'Armario 2, control y seguridad física, con bandejas de montaje y latiguillos independientes para cada red: espacio para los cortafuegos de Aena, repartidor de fibra de los anillos de control, conmutadores de cierre de anillo, conmutadores dedicados de seguridad física, central de intrusión, equipos centrales de megafonía de evacuación y SAI de rack 2.')
rw('La planta dispone de cuatro cuadros generales',
   'La planta dispone de cuatro cuadros generales de baja tensión, alimentados desde los ocho transformadores de 2.500 kVA del nuevo centro de transformación. Las dos acometidas de alimentación ininterrumpida del CCP parten de cuadros generales alimentados desde transformadores distintos, lo que cumple la exigencia de doble origen. Los equipos de alimentación ininterrumpida serán de doble conversión en línea, con módulo de baterías para una autonomía mínima de 30 minutos con la carga de su armario y tarjeta de comunicaciones SNMP para su supervisión.')

# ------------------------------------------------- 6. acometidas
rw('La planta se conecta a la RMS del aeropuerto conforme',
   'La planta se conecta a las redes del aeropuerto mediante dos troncales de fibra óptica redundantes, con trazados independientes y rematadas en repartidores distintos de la Terminal 4 que asigna la División TIC. Las fibras de cada troncal se reparten de forma exclusiva entre la RMS, la red de seguridad física y la red de control, que comparten cubierta pero no fibra ni electrónica.')
replace_list('Troncal 1, hasta T4_SCAP', [
    'Troncal 1: cable de fibra óptica monomodo OS2 de 48 fibras, por la canalización de servicios existente hasta el repartidor de la Terminal 4 asignado por la División TIC.',
    'Troncal 2: cable de fibra óptica monomodo OS2 de 48 fibras, por un trazado independiente del anterior hasta un segundo repartidor distinto.',
    'Reparto de fibras por troncal: 16 para la RMS, 16 para la red de seguridad física y 16 para la red de control, incluido el cierre del anillo de fibra óptica de control entre centrales térmicas, con la mitad de cada grupo como reserva.',
], 3)
rw('Las dos troncales llegan al edificio',
   'Las dos troncales entran en el edificio por puntos distintos y suben al CCP por tubos independientes. Se rematan en repartidores distintos del armario 1, de modo que ningún tramo común pueda dejar sin servicio a la planta; las fibras de seguridad física y de control se prolongan con latiguillos hasta el armario 2. Los cables serán dieléctricos y armados contra roedores en los tramos de canalización exterior, con cubierta libre de halógenos y la clase de reacción al fuego que exige la NRTC para cada ubicación. La acometida existente del cuarto RMS se mantiene para los servicios existentes del edificio.')
rw('La canalización de nueva construcción conecta',
   'Desde la entrada de cada troncal al edificio parten dos tubos rígidos libres de halógenos de 63 mm, uno por troncal, que discurren por recorridos distintos hasta el CCP.')
rw('La alimentación de la planta procede de la futura',
   'La PTT4 es la ampliación de una planta en servicio, por lo que conviven en ella instalaciones existentes y nuevas. Para evitar duplicidades y vacíos de alcance se establece la siguiente frontera.')
set_text(T[4].rows[0].cells[1].paragraphs[0], 'Instalación existente')
fill_table(T[4], [
    ['RMS', 'Acometida y electrónica existentes del cuarto RMS, que se mantienen', 'Dos armarios nuevos, troncales, cableado estructurado de las zonas nuevas y reformadas'],
    ['Seguridad física', 'Plataformas centrales de control de accesos, videovigilancia e intrusión del aeropuerto', 'Elementos de campo, centrales locales, licencias e integración de los nuevos elementos en esas plataformas'],
    ['Control de instalaciones', 'Control del edificio existente, que se mantiene', 'Red de control del sistema único de producción y edificio, conforme al Anejo XX.XX'],
    ['Supervisión eléctrica', 'Central eléctrica CE1 y SIGIDEL', 'Señalización de las celdas de llegada y de los transformadores del nuevo centro de transformación, conforme al Anejo XX.XX'],
])

# ------------------------------------------------- 7. cableado y canalizaciones
rw('El cableado horizontal sigue la topología en estrella',
   'El cableado horizontal sigue la topología en estrella de la UNE-EN 50173 desde el CCP. Cada toma se conecta al panel del armario correspondiente con un enlace de longitud máxima 90 m. Cada caja de tomas recibe dos tubos de 25 mm de diámetro interior hasta la bandeja más próxima, conforme a la NRTC.')
rw('Cobre: cable U/UTP de categoría 6A',
   'Cobre: cable de categoría 6A, 4 pares, 23 AWG, cubierta verde y clase de reacción al fuego Cca-s1a,d1,a1, con conectores hembra de categoría 6A en la toma y en el panel. El empleo de cable U/UTP queda sujeto a la aprobación previa de la División TIC, conforme a la normativa del aeropuerto; en las salas con variadores y centros de control de motores se emplea cable apantallado F/UTP.')
rw('Los desdobles de categoría 6A incluyen',
   'Los desdobles de categoría 6A incluyen el tendido hasta 25 m como máximo, la canalización cuando no se aproveche la existente, el conector macho RJ45 y el módulo hembra de categoría 6A, la certificación y el etiquetado conforme a la normativa del Departamento de Comunicaciones del aeropuerto. Los conectores serán de los modelos homologados por la División TIC para estos desdobles.')
rw('Las canalizaciones de la RMS son dedicadas',
   'Las canalizaciones de comunicaciones son dedicadas y no comparten recorrido con el cableado eléctrico ni con el de protección contra incendios. Se ejecutan con bandeja de rejilla de acero cincado conforme a la NRTC, con una longitud del orden de 220 m en planta baja y 50 m en planta primera:')
rw('Bandeja de 300 × 100 mm en tronco y ramales',
   'Bandeja de 300 × 100 mm en el tronco, con doble acometida al CCP, y de 200 × 60 mm en los ramales hacia el edificio anejo, las salas reformadas y la planta primera. La megafonía de evacuación discurre por una bandeja independiente de 100 × 60 mm y, desde una caja de derivación por difusor, por tubo hasta cada difusor; en las salas sin bandeja discurre por tubo.')
rw('Separación de 40 cm respecto a canalizaciones',
   'Separación de al menos 40 cm respecto a canalizaciones de baja tensión y de 70 cm respecto a las de media tensión en recorridos paralelos, y de 20 cm en los cruces, que se realizan a 90°, conforme a la normativa del aeropuerto; 16 cm respecto a luminarias.')
rw('El cableado de videovigilancia comparte canalización',
   'Los cableados de las tres redes comparten bandeja, en cables y latiguillos independientes, por lo que las bandejas se dimensionan con la suma de todos ellos. La tabla siguiente comprueba la ocupación del tramo más cargado, a la salida del CCP, y la del ramal más cargado.')
fill_table(T[5], [
    ['Salida del CCP, dos bandejas de 300 × 100 mm', '54 cables de categoría 6A, 2 troncales de fibra y 2 cables de los anillos de control, repartidos entre las dos acometidas', 'Del orden de 15 cm² de 300 cm² en cada bandeja', '5 %'],
    ['Ramal de 200 × 60 mm al edificio anejo', '16 cables de categoría 6A y el cable del anillo de control', 'Del orden de 8 cm² de 120 cm²', '7 %'],
])
rw('Se ejecutan canalizaciones enterradas',
   'Se ejecutan canalizaciones enterradas de comunicaciones, con dos tubos de 160 mm de uso exclusivo y arquetas conforme a la NRTC, desde el edificio hasta el recinto de aerotermia y hasta el acceso exterior del centro de transformación. En el recinto de aerotermia la canalización continúa por bandeja bajo la pasarela de mantenimiento hasta los puntos de cámaras.')

# ------------------------------------------------- 8. dimensionado
rw('Las tomas de los locales son las representadas',
   'Las tomas de los locales son las representadas en los planos de comunicaciones: una toma doble en cada sala técnica nueva o reformada y dos en el edificio anejo. A ellas se suman las tomas de conexión de las cámaras, de las unidades de control de acceso, de los equipos de seguridad y de la gestión del CCP. Sobre el resultado se aplica la reserva del 30 % que establece la NRTC.')
fill_table(T[6], [
    ['Locales de la planta', 'Edificio anejo (2), sala de alta temperatura, sala de frío, sala de cuadros de baja tensión, centro de transformación y planta primera', '7'],
    ['Videovigilancia', '17 cámaras, de ellas 4 conectadas por fibra óptica', '13'],
    ['Control de accesos', '2 unidades de control de acceso', '2'],
    ['Anti-intrusión y megafonía', '1 central de intrusión y 1 central de megafonía', '2'],
    ['Gestión del CCP', 'Alimentación ininterrumpida, climatización y sensores', '3'],
    ['Total', '', '27'],
])
rw('Las 90 tomas dobles de cobre',
   'Las 27 tomas dobles de cobre suponen 54 conectores, que con la reserva del 30 % requieren 71 puertos de panel. Las cuatro cámaras del recinto de aerotermia, situadas a más de 90 m del CCP, se conectan con fibra óptica y no consumen tomas de cobre. Los equipos de las instalaciones que se integran en el sistema de control se conectan a la red de control de sus cuadros y no consumen tomas de la RMS. Cada cuadro de control de instalaciones y el armario del centro de transformación disponen de un conmutador industrial gestionado que forma parte del anillo de control, conforme al Anejo XX.XX.')
fill_table(T[7], [
    ['Paneles de categoría 6A de 24 puertos', '3', '72 puertos', '71 puertos con la reserva del 30 %'],
    ['Repartidores de fibra de las troncales', '2', '48 fibras LC cada uno', 'Reparto por red de la troncal'],
    ['Conmutadores de núcleo y distribución de nivel 3 (RMS)', '2', 'Puertos SFP+ de 10 Gbit/s hacia las troncales', 'Redundancia 1+1'],
    ['Conmutador de acceso PoE+ de 48 puertos (RMS)', '1', '48 puertos', '20 puertos de puestos y gestión; 26 con la reserva del 30 %'],
    ['Conmutadores de seguridad física PoE+ de 24 puertos y 4 SFP', '2', '48 puertos y 8 SFP', '17 equipos en cobre y 2 enlaces de fibra; 25 con la reserva del 30 %'],
    ['Conmutadores industriales de cierre de anillo (OT)', '2', 'Puertos SFP para los anillos de control', 'Nueve cuadros en anillo, redundancia 1+1'],
])
rw('Los conmutadores de acceso y de seguridad física soportan',
   'Los conmutadores de acceso y de seguridad física soportan PoE+ conforme a IEEE 802.3at en todos sus puertos, con presupuesto de potencia suficiente para las cámaras, las unidades de control de acceso y los teléfonos, y fuentes de alimentación redundantes conectadas a las dos regletas de alimentación ininterrumpida. El tráfico de videovigilancia, del orden de 70 Mbit/s para las 17 cámaras, queda muy por debajo de la capacidad de los enlaces. La electrónica de red no forma parte del suministro del proyecto: la aporta e instala la División TIC, y el proyecto incluye su espacio, alimentación, transceptores, latiguillos y conexionado.')

# ------------------------------------------------- 9. control de accesos
rw('El sistema de control de accesos restringe',
   'El control de accesos de las zonas nuevas y reformadas se integra en la plataforma de control de accesos existente del aeropuerto. Es un sistema mixto. Los accesos exteriores y las salas técnicas críticas se dotan de lector de tarjeta, con unidades de control de acceso IP conectadas a la red de seguridad física que deciden de forma autónoma aunque se pierda la comunicación con el sistema central. Los accesos L01 a L04 se cierran con cilindro de llave electrónica compatible con el sistema de amaestramiento existente en el aeropuerto.')
fill_table(T[8], [
    ['Unidades de control de acceso IP', '2', 'Una por cada grupo de hasta cuatro puertas controladas'],
    ['Lectores de tarjeta de proximidad', '6', 'Edificio anejo (2), centro de transformación, sala de cuadros de baja tensión, sala de alta temperatura y CCP'],
    ['Electroimanes', '6', 'Uno por puerta controlada, también en las de dos hojas'],
    ['Pulsadores de salida', '6', 'Cara interior de las puertas controladas'],
    ['Contactos magnéticos de puerta', '9', 'Uno por hoja: 3 puertas de una hoja y 3 de dos hojas'],
    ['Cilindros de llave electrónica', '4', 'Accesos L01 a L04, sin lector ni UCA (tabla siguiente)'],
])
rw('Se controlan con lector los accesos exteriores principales',
   'Se controlan con lector los dos accesos del edificio anejo, el acceso al centro de transformación, que sustituyen a las cerraduras de inducción magnética previstas inicialmente por tratarse de los accesos de mayor riesgo, y las puertas de la sala de cuadros de baja tensión, de la sala de alta temperatura y del CCP. El estado de las cerraduras se integra en el sistema de supervisión. Los procedimientos de control de acceso a la zona restringida de seguridad durante la obra se someten a la aprobación de la Oficina de Seguridad del aeropuerto, y el personal y los medios de seguridad para las inspecciones obligatorias corren por cuenta de la obra.')
rw('Los accesos técnicos interiores a la sala de BT/MT',
   'Los accesos al recinto de aerotermia, el paso del sótano del edificio anejo a la galería y la sala de intercambiadores de la planta primera se cierran con cilindro de llave electrónica compatible con el sistema de amaestramiento y gestión de llaves existente en el aeropuerto. Los cilindros son autónomos: no requieren lector, unidad de control de acceso, toma de la red ni licencia de la plataforma de tarjetas, y los permisos se gestionan desde el sistema de llaves del aeropuerto. Se monta un cilindro en la hoja activa de cada puerta.')
fill_table(T[9], [
    ['L01', 'Acceso norte al recinto de aerotermia', 'Cilindro de llave electrónica en la hoja activa'],
    ['L02', 'Acceso sur al recinto de aerotermia', 'Cilindro de llave electrónica en la hoja activa'],
    ['L03', 'Paso del sótano del edificio anejo a la galería', 'Cilindro de llave electrónica en la hoja activa'],
    ['L04', 'Sala de intercambiadores de la planta primera', 'Cilindro de llave electrónica en la hoja activa'],
])
rw('Los diecisiete accesos con lector de tarjeta',
   'Los seis accesos con lector de tarjeta de la Tabla 7 se mantienen con su lector, electroimán, pulsador de salida y contacto magnético.')

# ------------------------------------------------- 10. videovigilancia
rw('El sistema de videovigilancia cubre los accesos',
   'La videovigilancia cubre los accesos y el perímetro del edificio anejo, el recinto de aerotermia, el acceso al centro de transformación y el interior de las salas técnicas nuevas y reformadas. Las cámaras se integran en la plataforma de videovigilancia vigente del aeropuerto, Genetec Security Center, y no en el sistema de control de instalaciones.')
fill_table(T[10], [
    ['Cámara fija tipo bala de 5 MP con infrarrojos', 'Exterior: perímetro y accesos del edificio anejo (4), recinto de aerotermia (4) y acceso exterior del centro de transformación (1)', '9', 'Cobre; fibra en las cuatro del recinto de aerotermia, a más de 90 m'],
    ['Minidomo fijo de 5 MP con infrarrojos', 'Interior: edificio anejo (2) y su sótano (1), centro de transformación (2), sala de cuadros de baja tensión (1), sala de alta temperatura (1) y CCP (1)', '8', 'Cobre'],
    ['Total', '', '17', ''],
])
rw('La configuración corresponde al plano de comunicaciones',
   'Las cámaras exteriores son de tipo bala, más adecuadas para la intemperie, con protección IK10 e IP67. La configuración corresponde al plano de comunicaciones del proyecto.')
rw('Todas las cámaras y codificadores cumplen',
   'Las cámaras cumplirán el estándar ONVIF, perfil S, y serán compatibles con Genetec (Security Desk), conforme a la normativa del aeropuerto para instalaciones de equipos TIC.')
rw('Las cámaras a 90 m o menos del CCP',
   'Las cámaras a 90 m o menos del CCP se conectan con cable de categoría 6A. Las cuatro del recinto de aerotermia se conectan con fibra óptica hasta dos armarios a pie de cámara, uno por cada pareja, con roseta de fibra, latiguillos LC-LC y conversor electroóptico con PoE de los modelos homologados por la División TIC. Como la fibra no transporta energía, cada armario dispone de un circuito eléctrico dedicado de 230 V desde el cuadro de baja tensión más próximo, con su protección.')
rw('Los cuatro puntos de cámaras conectados por fibra',
   'En el recinto de aerotermia las cámaras y sus armarios se fijan a la estructura metálica de la plataforma, por lo que no se requieren báculos ni cimentaciones propias.')
rw('Las cámaras se conectan a la red de vídeo del aeropuerto',
   'La grabación no se apoya en el sistema de grabación existente del edificio. Las cámaras se conectan a la red de vídeo del aeropuerto y graban en las cabinas de la División TIC en el centro de proceso de datos; el cálculo siguiente dimensiona la capacidad que requieren las nuevas cámaras, y el proyecto incluye el suministro y la integración en una cabina con hueco disponible de los discos de 12 TB del modelo indicado por la División TIC, y las licencias de cámara, de grabación y de visualización de Genetec para todas las cámaras.')
fill_table(T[11], [
    ['Número de cámaras', '17'],
    ['Compresión y cadencia', 'H.265, 12 imágenes por segundo'],
    ['Tasa media por cámara', '4 Mbit/s'],
    ['Tasa total', '68 Mbit/s'],
    ['Tiempo de conservación', '30 días, máximo admitido por la normativa de protección de datos'],
    ['Capacidad neta necesaria', 'Del orden de 22 TB; 29 TB con un margen del 30 %'],
    ['Discos de 12 TB', '4 discos, 36 TB útiles con redundancia de un disco'],
])
rw('La capacidad resultante supera',
   'Con ello la capacidad de grabación de las nuevas cámaras queda verificada y aportada por el propio proyecto, sin consumir capacidad de la grabación existente.')

# ------------------------------------------------- 11. intrusión
rw('El sistema anti-intrusión detecta',
   'El sistema anti-intrusión detecta en tiempo real los accesos no autorizados a las zonas nuevas y reformadas. Todo el equipamiento es de grado 3 conforme a UNE-EN 50131, adecuado a una infraestructura crítica aeroportuaria.')
fill_table(T[12], [
    ['Central de intrusión con módulo de comunicaciones IP y baterías', '1', 'Armario 2 del CCP'],
    ['Módulos de expansión de zonas con fuente propia', '2', 'Edificio anejo y sala de cuadros de baja tensión'],
    ['Detectores volumétricos de triple tecnología', '10', 'Edificio anejo (3) y su sótano (1), centro de transformación (2), sala de cuadros de baja tensión, sala de alta temperatura, planta primera y CCP'],
    ['Teclados con lector de proximidad', '2', 'Acceso del edificio anejo y CCP'],
    ['Sirenas exteriores de 120 dB e interiores acústico-luminosas', '1 + 2', 'Fachada del edificio anejo; edificio anejo y sala de cuadros de baja tensión'],
])
rw('La central transmite los eventos',
   'La central transmite los eventos de forma cifrada y supervisada por la red de seguridad física al centro de control de seguridad del aeropuerto, integrada en la plataforma de intrusión existente. Ante una alarma, las cámaras asociadas pasan a grabación de alta prioridad y se muestran en el puesto de seguridad junto con los registros de acceso de la zona.')
rw('El perímetro del recinto se supervisa',
   'Los contactos magnéticos de las puertas controladas se integran también como zonas de la central. El perímetro del edificio anejo y del recinto de aerotermia se supervisa con las cámaras exteriores.')

# ------------------------------------------------- 12. megafonía
rw('La planta dispone de un sistema de megafonía',
   'El edificio anejo y las salas nuevas y reformadas disponen de un sistema de megafonía para evacuación que difunde los mensajes de alarma y las instrucciones de evacuación en todas sus zonas ocupables. El sistema cumple la serie UNE-EN 54, con la central y la amplificación conforme a UNE-EN 54-16, los difusores conforme a UNE-EN 54-24 y la fuente de alimentación conforme a UNE-EN 54-4, y se diseña conforme a UNE-EN 50849, en cumplimiento del Reglamento de instalaciones de protección contra incendios.')
rw('En cada zona se garantiza un nivel',
   'En cada zona se garantiza un nivel de presión sonora mínimo de 65 dB(A), y de al menos 10 dB por encima del ruido de fondo donde éste sea mayor, con un índice de inteligibilidad STI igual o superior a 0,50. Por la altura y el nivel de ruido de las salas de producción y del edificio anejo, en ellas se instalan proyectores acústicos de 30 W orientados hacia el interior; en la sala de cuadros de baja tensión y en los vestíbulos, altavoces de 6 W.')
fill_table(T[13], [
    ['Proyector acústico de 30 W', 'Edificio anejo, planta baja', '6', '180 W'],
    ['Proyector acústico de 30 W', 'Sótano del edificio anejo', '1', '30 W'],
    ['Proyector acústico de 30 W', 'Sala de frío', '6', '180 W'],
    ['Proyector acústico de 30 W', 'Sala de alta temperatura', '3', '90 W'],
    ['Proyector acústico de 30 W', 'Sala de intercambiadores de la planta primera', '2', '60 W'],
    ['Altavoz de 6 W', 'Sala de cuadros de baja tensión y vestíbulos', '4', '24 W'],
    ['Total', '', '22', '564 W'],
])
rw('Las salas de transformadores no se dotan',
   'Las celdas de transformadores no se dotan de difusores por tratarse de recintos de acceso restringido sin ocupación. La ubicación de cada difusor se representa en el plano de comunicaciones.')
rw('El sistema se organiza en seis zonas',
   'El sistema se organiza en cinco zonas coherentes con la sectorización de incendios: edificio anejo y su sótano; sala de frío; sala de alta temperatura; sala de cuadros de baja tensión y vestíbulos; y planta primera. Cada zona se alimenta con dos líneas de difusores A y B intercaladas, de modo que el fallo de una línea no deja la zona sin cobertura, con cable resistente al fuego de 2 × 1,5 mm² conforme a UNE-EN 50200. La potencia instalada, 564 W, se reparte entre los dos canales del amplificador con una carga máxima de 300 W por canal, que deja un margen superior al 40 % sobre los 500 W de cada canal.')
rw('La central de detección de incendios activa',
   'La central de detección de incendios existente activa la megafonía por contacto cableado conforme a la matriz de causa-efecto del Anejo XX.XX. Sistema de Control de Instalaciones, con difusión del mensaje de evacuación en las zonas afectadas y del mensaje de alerta en el resto. La central de megafonía se conecta a la red de seguridad física para su supervisión y aporta al sistema de control de instalaciones las señales de estado, avería y evacuación en curso.')
rw('La telefonía de la planta es de voz sobre IP',
   'La telefonía de la ampliación es de voz sobre IP conforme a SIP, integrada en la plataforma de telefonía del aeropuerto. Los teléfonos se conectan a las tomas de las salas técnicas con alimentación PoE. La ampliación no incorpora aseos ni puestos de atención al público, por lo que no requiere interfonía.')
p = find('TELEFONÍA E INTERFONÍA'); set_text(p, 'TELEFONÍA')

set_text(T[14].rows[5].cells[2].paragraphs[0], 'Puesto de control de la planta')
# ------------------------------------------------- 13. interfaz SCI
rw('La red de control de las instalaciones se desarrolla',
   'La red de control de las instalaciones se desarrolla en el Anejo XX.XX. Sistema de Control de Instalaciones, que define un sistema único para la producción y el edificio con nueve cuadros de control: CCI-01A a CCI-01F de producción, CCI-02 eléctrico, CCI-03 de ventilación, saneamiento, protección contra incendios y seguridad, y el armario de control del centro de transformación. Este anejo le proporciona la infraestructura que necesita en el CCP y en las acometidas:')
rw('Espacio en el armario 2 para los conmutadores',
   'Espacio en el armario 2 para los conmutadores de cierre de los anillos de control y para los cortafuegos de segmentación que aporta Aena.')
rw('Salida al centro de proceso de datos',
   'Salida a la red OT del aeropuerto por fibras dedicadas de las dos troncales, sobre la que viaja el tráfico de supervisión hacia los servidores centrales y hacia SIGIDEL, nunca a través de la RMS.')

delete('Cable multipar: clase Dca')
rw('La detección volumétrica de triple tecnología evita',
   'La detección volumétrica de triple tecnología evita las falsas alarmas por interferencias de transformadores y motores y por corrientes de aire. El sistema se organiza en zonas independientes, con armado y desarmado desde los teclados del acceso del edificio anejo y del CCP.')
rw('Repartidor de fibra óptica donde se rematan',
   'Repartidor de fibra óptica donde se rematan los anillos de fibra de los cuadros de control de instalaciones y del armario de control del centro de transformación.')
rw('Representación de la ubicación de los cuadros',
   'Representación de la ubicación de los cuadros de control de instalaciones y del armario de control del centro de transformación en los planos de planta de comunicaciones, como referencia para el trazado de las canalizaciones de los anillos de control.')
# ------------------------------------------------- 14. pruebas y legalización
fill_table(T[15], [
    ['Cableado de cobre', 'Certificación de enlace permanente de todos los puntos', 'Clase EA conforme a ISO/IEC 11801-1'],
    ['Fibra óptica', 'Reflectometría bidireccional y medida de potencia en 1.310 y 1.550 nm de todas las fibras', 'Atenuación máxima de 2,5 dB extremo a extremo'],
    ['Etiquetado', 'Revisión de cables, paneles, tomas y bandejas', 'ISO/IEC 14763-1, ANSI/TIA-606 y criterio AENA RMS de la NRTC'],
    ['Red', 'Conmutación entre troncales y entre fuentes de alimentación, y comprobación de la segregación entre redes', 'Sin pérdida de servicio y sin tráfico entre redes fuera de los cortafuegos'],
    ['Videovigilancia', 'Imagen, grabación e integración en Genetec de cada cámara', 'Densidad de píxel del requisito de cada cámara y 30 días de grabación'],
    ['Control de accesos', 'Apertura, alarmas de puerta y liberación por señal de incendio de cada puerta', 'Actuación conforme a la matriz de causa-efecto'],
    ['Anti-intrusión', 'Disparo de cada detector y contacto y transmisión al centro de control', 'Recepción de todos los eventos'],
    ['Megafonía de evacuación', 'Nivel sonoro e inteligibilidad por zona, disparo desde la central de incendios y conmutación a amplificador de reserva y baterías', '65 dB(A) o 10 dB sobre el ruido de fondo, STI igual o superior a 0,50 y actuación conforme a la matriz de causa-efecto'],
])
rw('La instalación de control y comunicaciones asociada',
   'La instalación de control y comunicaciones asociada a las instalaciones de producción de frío y calor y de alta tensión forma parte del alcance de legalización de dichas instalaciones ante el órgano competente. Incluye los certificados del cableado estructurado y de la fibra óptica y las medidas de reflectometría, para su tramitación conjunta.')

for p in list(d.paragraphs):
    if not p.text.strip() and p._p.xpath('./w:pPr/w:numPr') and not p._p.xpath('.//w:drawing'):
        p._p.getparent().remove(p._p)
# ------------------------------------------------- 15. figura 1
rels = d.part.rels
blips = body.findall('.//' + qn('a:blip'))
mapping = {1: 'c1'}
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
        if e.get('cy'): e.set('cy', str(cy))

# pasada final sobre w:t y propiedades
for wt in body.iter(qn('w:t')):
    t = wt.text or ''; t2 = t
    for a, b in GLOBAL:
        if a in t2: t2 = t2.replace(a, b)
    t2 = t2.replace('Frontera con la central eléctrica CE4', 'Frontera con las instalaciones existentes')
    t2 = t2.replace('TELEFONÍA E INTERFONÍA', 'TELEFONÍA').replace('Telefonía e interfonía', 'Telefonía')
    t2 = t2.replace('Troncales de fibra óptica y cable multipar', 'Troncales de fibra óptica').replace('TRONCALES DE FIBRA ÓPTICA Y CABLE MULTIPAR', 'TRONCALES DE FIBRA ÓPTICA')
    t2 = t2.replace('Frontera de alcance entre la PTT4 y la CE4', 'Frontera de alcance entre las instalaciones existentes y el presente proyecto')
    if t2 != t: wt.text = t2
cp = d.core_properties
for a in ('title', 'subject', 'keywords', 'category', 'comments'):
    v = getattr(cp, a, None)
    if isinstance(v, str) and v:
        for x, y in GLOBAL: v = v.replace(x, y)
        setattr(cp, a, v)
d.save(OUT)

with zipfile.ZipFile(OUT) as zi, zipfile.ZipFile(OUT + '.tmp', 'w', zipfile.ZIP_DEFLATED) as zo:
    for it in zi.infolist():
        data = zi.read(it.filename)
        if re.match(r'word/(header|footer)\d*\.xml', it.filename):
            s = data.decode('utf8').replace('PLANTA TÉRMICA T4S', 'PLANTA TÉRMICA T4').replace('PTT4S', 'PTT4').replace('06.11', 'XX.XX')
            data = s.encode('utf8')
        zo.writestr(it, data)
shutil.move(OUT + '.tmp', OUT)

d2 = Document(OUT)
txt = '\n'.join(p.text for p in d2.paragraphs) + '\n'.join(c.text for t in d2.tables for r in t.rows for c in r.cells)
for k in ('T4S', 'Satélite', 'CE4', 'SCAP', 'SEI3', 'QuickPort', 'Atlas', 'GT-805', 'GSA', 'interfono', '38 cámaras', 'báculo', 'sala de bombas', 'galería de servicios', 'SMPB', 'balizamiento', 'VPN', '06.11', 'Dirección TIC', 'oficinas'):
    n = txt.count(k)
    if n: print('RESTO', k, n)
print('OK', OUT)
