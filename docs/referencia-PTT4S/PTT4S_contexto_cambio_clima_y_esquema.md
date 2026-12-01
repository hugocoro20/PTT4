# PTT4S · Contexto para continuar: cambio de climatización (sin VRF) y esquema de principio del SCI

Proyecto: Nueva Planta Térmica de la Terminal 4 Satélite (PTT4S), Aeropuerto Adolfo Suárez Madrid-Barajas. Fase PCD (Proyecto Constructivo Definitivo). Ayesa (UTE AYESA-TPF-INSE RAIL).
Mi alcance: comunicaciones (COM), seguridad (SEG), megafonía de evacuación (MEG) y sistema de control de instalaciones (SCI, Anejo 06.11). **No se tocan otras disciplinas.**

Documentos de mi alcance (carpeta ENTREGA, EDIT = Word/Excel/BC3, PDF = exportados):

- DOCUMENTO Nº01: Memoria (apartado Instalación de Telecomunicaciones); Anejo 06.01 Instalaciones de Comunicaciones (COMUNICAC); Anejo 06.11 Sistema de Control de Instalaciones (ANEJOBMS) + Apéndice. Listado de puntos (xlsx); Anejo de Materiales y Equipos (MATEREQUIP).
- DOCUMENTO Nº02: planos COM P00-0001, P00-0002 y PS1-0001.
- DOCUMENTO Nº03: PPT capítulos 03, 04, 05, 06 y 08 (documentos comunes a todas las disciplinas; solo editamos nuestros capítulos).
- DOCUMENTO Nº04: presupuesto COM/SEG/MEG/SCI en Excel y BC3 (FIEBDC-3) y PDF unido de Presto (cuadro de precios 1, cuadro de precios 2 y presupuesto y mediciones).

Reglas que seguimos: nada de marcas ni citas de ofertas en los entregables; sin textos "provisional/pendiente"; el presupuesto se genera con un script (precios redondeados como Presto: líneas a 3 decimales, porcentajes acumulados 2 % útiles y medios auxiliares, 3 % costes indirectos, 5 % gestión aeroportuaria, precio a 2 decimales).

---

## 1. Qué cambió: el listado de puntos de climatización (11/11/2026)

Climatización nos envió una versión nueva del "PCP_PTT4S_Apéndice 8. Listado de puntos" con una **hoja CLI nueva**. Las hojas de producción (Hoja1), fontanería (FON) y PCI siguen iguales a la versión del 22/10.

La climatización del edificio **ya no es VRF**; ahora es **hidráulica**:

- grupo de bombeo de climatización: 4 bombas con variador, intercambiador, 2 válvulas de tres vías de circulación mínima, 2 contadores de energía, presostatos de frío y calor;
- **13 fancoils de cuatro tubos** (sondas de retorno frío/calor, válvulas V2V frío y calor, ventilador EC, filtro, 6 termostatos);
- **1 climatizador** (ventiladores de impulsión y retorno con modulación, presostatos de caudal, 4 filtros, 5 compuertas, sondas de aire y agua, consumo, V2V frío, señal de incendio);
- **1 unidad de recuperación de calor** (ventiladores, filtro, compuertas, sondas, señal de incendio);
- ventilación de la nave: 12 ventiladores (VNT-1 a VNT-8 y VNB-1 a VNB-4) con selector de mando manual, **5 setas de parada** y **3 detectores de fuga de refrigerante**;
- presurización de escalera "en kit" (mando, seta, regulación, presión, señal de incendio);
- su hoja indica 9 extractores (nosotros mantenemos los 12 del esquema de ventilación: VCT-1 a VCT-6, VS-1, VCE-1, VPCI-1, VB-1, VB-2, VA-1) y 1 recuperador (antes teníamos 4: UR-1 a UR-4). **Pendiente de confirmar con climatización.**

Normalización que aplicamos a su hoja (tenía los tipos de señal cambiados y subtotales mal sumados): estado de motor = ED, alarma = ED, orden = SD, consigna de variador/EC = SA; setas, selectores, presostatos de caudal, detectores de fuga y señal de incendio = ED; fancoils por bus mediante **controladores unitarios, uno cada dos fancoils (7 uds) = INT**; climatizador, recuperador y grupo de bombeo cableados a borna al cuadro CCI-03; contadores de energía por bus (INT).

Recuento de climatización y ventilación del edificio (cuadro CCI-03):

| | EA | ED | SA | SD | INT | Físicas |
|---|---|---|---|---|---|---|
| Antes (VRF) | 5 | 62 | 2 | 29 | 240 | 98 |
| Ahora | 22 | 106 | 16 | 37 | 152 | 181 |

CCI-03 completo (incluye centrales de intrusión y megafonía y contactos de apertura): 22 EA · 117 ED · 16 SA · 37 SD = 192 físicas · 160 INT · módulos 4 UIO + 10 DI + 7 DO + CPU = 22 · **2 cajas** (igual que antes).

Total edificio (CCI-02, armario del CT, CCI-03 y CCI-04): **895 señales físicas y 3.183 integradas** (antes 812 y 3.271). Producción no cambia: 1.178 físicas y 1.922 integradas. Total planta: 2.073 físicas, 4.956 integradas, 10 cuadros, 22 cajas.

## 2. Cambios hechos en cada documento

### Apéndice. Listado de puntos (xlsx) — rehecho

- Formato nuevo: plantilla del listado de climatización (cabecera Ayesa: PROYECTO / UBICACIÓN / DOCUMENTO / ANEJO, filas azules de bloque y subtotal, celdas de recuento). Dos hojas:
  - **EDIFICIO**: nuestros 60 bloques (CCI-02, armario CT, CCI-03, CCI-04), con columnas Nº, DESCRIPCIÓN, EA, ED, SA, SD, **INT**, SISTEMA (CLI/AT/BT/ILU/FON/SAN/PCI/SEG), **CUADRO**, TAG, COMENTARIOS, subtotales por bloque y bloque final "TOTAL. INSTALACIONES DEL EDIFICIO" por sistema.
  - **PRODUCCIÓN**: copia de la hoja de producción de climatización (Apéndice 8 del Anejo 06.06), como referencia.
- Bloques VRF eliminados (unidades exteriores, unidades interiores, 4 fancoils de talleres, 4 recuperadores). Bloques nuevos: grupo de bombeo de climatización, fancoils de cuatro tubos, climatizador, unidad de recuperación de calor. Ampliados: extractores de la nave (+selector, +5 setas, +3 detectores, +señal de incendio) y presurización (+mando, +seta, +señal de incendio, +consigna).

### Anejo 06.11 SCI (Word)

- Tabla 5 (distribución de cuadros), fila CCI-03: alcance reescrito (grupo de bombeo de clima, fancoils de cuatro tubos con controladores unitarios, climatizador, recuperador…).
- Apartado "Topología y distribución de los cuadros": párrafo de climatización del edificio reescrito (hidráulica).
- Apartado 6.2 Sistema de control de climatización y ventilación del edificio (CLI): párrafos reescritos (introducción, grupo de bombeo, climatizador y recuperador, fancoils de cuatro tubos); borrado el de "controladores de habitación"; censo de equipos actualizado (un climatizador, un recuperador, trece fancoils; selector, cinco setas y tres detectores).
- Tabla 13 (señales por unidad): sin VRF; nuevas filas grupo de bombeo (6 EA · 9 ED · 6 SA · 4 SD · 10 INT), climatizador (8 EA · 15 ED · 5 SA · 2 SD) y seta de parada (1 ED); recuperador 3 EA · 11 ED · 2 SA · 2 SD; fancoil de cuatro tubos con controlador unitario 10 INT; presurización en kit 1 EA · 5 ED · 1 SA · 1 SD.
- Ilustración 7 (conexión de los equipos de climatización y ventilación al CCI-03) rehecha sin pasarela VRF.
- Párrafo de PCI (interacción con CLI: paro del climatizador, el recuperador y los ventiladores), Tabla 24 (taxonomía: 12 tipos) y recuento final (895 físicas y 3.183 integradas).

### MATEREQUIP, PPT04 y PPT06

- Eliminada la "Pasarela de comunicaciones del sistema VRF" (fila de MATEREQUIP, apartado 3.4.24.10 del PPT04 y unidad 3.6.21.14 del PPT06); índices actualizados.
- MATEREQUIP: controlador unitario de fancoil adaptado a cuatro tubos.
- Además, se corrigió un error de formato heredado: en nuestros capítulos del PPT04, PPT06, PPT08 y en la Memoria había párrafos enteros subrayados; ahora solo va subrayado el encabezado antes de los dos puntos y las etiquetas cortas. Los capítulos de otras disciplinas no se tocaron.

### Presupuesto (Excel + BC3 + PDF de Presto)

| Partida | Antes | Ahora | Δ € |
|---|---|---|---|
| CS01.02.002 Módulo 16 E/S universales (medición CCI-03) | 1 (33 total) | 4 (36) | +6.239,28 |
| CS01.02.003 Módulo 16 ED (CCI-03) | 6 (107) | 10 (111) | +4.272,76 |
| CS01.02.004 Módulo 8 SD (CCI-03) | 5 (62) | 7 (64) | +3.049,26 |
| CS01.02.005 Adaptadores E/S (CCI-03) | 3 (40) | 4 (41) | +172,08 |
| CS01.02.007 Controlador unitario de fancoil | 2 | 7 | +7.376,85 |
| CS01.02.009 Pasarela VRF | 1 | eliminada | −2.763,25 |
| CS01.04.001 Cable de control (línea CCI-03: 192 señales / 2,5 × 45 m) | 1.962 m (32.172) | 3.456 m (33.666) | +2.898,36 |
| CS01.04.003 Bornas de carril DIN | 1.990 | 2.073 | +169,32 |

**PEM: 1.855.760,67 € → 1.877.175,33 € (+21.414,66 €).** 91 partidas. Licencias (CS01.01.002), ingeniería (CS01.05.002) y cajas del CCI-03 no cambian. Los PDF de Presto se han comprobado partida a partida contra el Excel (0 diferencias) y se han unido en un solo PDF.

### Pendientes / avisos

- Confirmar con climatización: 9 vs 12 extractores y 1 vs 4 recuperadores.
- Climatización debe corregir el párrafo VRF del PPT03 y su propio anejo (no es nuestro).
- Si se pide oferta nueva al integrador, avisar del cambio de VRF a hidráulico (misma cantidad aproximada de puntos).
- En la portada de los anejos, la tabla de revisiones pone "00 · 20/10/2025 · Creación del documento" (probablemente debería ser 2026).

---

## 3. Esquema de principio del SCI (en elaboración) — PARA REVISAR

Estamos haciendo un esquema de principio del sistema de control en DXF, con el mismo estilo que uno anterior del Palacio de Justicia de Benidorm (capas CUADROS, CAMPO, RED_IP en rojo, BUS_RS485 en magenta, CABLEADO, TEXTOS, PLANTAS, PCI_ENCLAVAMIENTO en naranja, SELLO; bloques de hardware DISP_CC01/02/03 para los cuadros, DISP_CTRL para controladores unitarios; bandas horizontales separadas por líneas con el nombre de la banda a la derecha; leyenda y notas en cajas a la derecha).

Organización propuesta en cinco bandas, de arriba abajo:

1. **CPD de la T4S y sala de control**: servidores de supervisión redundantes e historizador (plataforma de edificio terminal, Modelo 2A: dotados por la División TIC); puestos de la sala de control y videowall (clientes Z2); sistema de control eléctrico SIGIDEL 4.0 (independiente, solo lectura por cortafuegos); plataformas de seguridad (accesos, vídeo, intrusión); Red Multiservicio (RMS). Bus rojo de la RMS uniendo las cajas.
2. **Centro de cableado principal (CCP)**: 2 armarios de 19"; conmutadores RMS, conmutadores de seguridad física, pareja de cortafuegos de frontera y punto de entrega del anillo de fibra de la red de control; doble troncal de fibra hacia la RMS (T4S_SCAP y T4S_SEI3).
3. **Producción de frío y calor (sala de bombas)**: cuadros CCI-01A a CCI-01F con caja de campo encima (equipos que controla cada uno), recuento de señales por cuadro (p. ej. CCI-01A 40 EA · 164 ED · 26 SA · 75 SD = 305 físicas · 366 INT · 3 cajas), bus RS-485 a variadores/analizadores/contadores, y enclavamiento cableado de fuga de refrigerante (naranja).
4. **Edificio**: CCI-02 (control eléctrico, integrador: analizadores, SAI, rectificadores, DALI), armario del CT (alta tensión, solo lectura hacia SIGIDEL por IEC 61850/Modbus TCP), CCI-03 (clima y ventilación hidráulica; centrales de intrusión y megafonía), CCI-04 (hidráulicos y PCI en solo lectura), más una caja de controladores unitarios de fancoil (7 uds, bus BACnet MS/TP desde CCI-03). Enclavamientos PCI cableados (naranja).
5. **Integración directa en plataformas del aeropuerto (fuera del SCI)**, en trazo discontinuo verde: control de accesos (6 UCA, 17 puertas, 12 cilindros electrónicos; 68 INT), videovigilancia (38 cámaras; 76 INT), intrusión/megafonía/interfonía, monitorización ambiental del CCP (SNMP; 5 INT), conectados a la red de seguridad física (VLAN de seguridad de la RMS).

El anillo de fibra de la red de control (rojo) recorre CCP → CCI-03 → CCI-04 → CCI-01A…F → CCI-02 → CT → CCP (210 m). Leyenda y notas (Modelo 2A, zonas IEC 62443 Z1/Z2/Z3, 10 cuadros y 22 cajas, recuentos de producción y edificio, climatización hidráulica, AT en solo lectura, PCI por enclavamientos, dispositivos de campo suministrados por cada instalación).

Qué pedimos revisar del esquema:

- Si la división en bandas (CPD/sala de control · CCP · producción · edificio · plataformas de seguridad) es la mejor forma de distinguir producción y edificio, o conviene otra (por ejemplo, producción a la izquierda y edificio a la derecha en una sola banda).
- Si falta algún elemento relevante de la cadena de supervisión (DMZ industrial, servidor de acceso privilegiado, réplica de históricos) o sobra alguno para un esquema de principio.
- Coherencia de los recuentos y textos con el anejo y el apéndice (los valores están arriba).
- Nomenclatura de los cuadros y de los buses (Modbus TCP / BACnet IP en el anillo; Modbus RTU / BACnet MS/TP en campo; DALI-2; IEC 61850 en AT).
- Redacción de la leyenda y las notas (sin marcas comerciales).

Archivos del esquema: `PTT4S_Esquema_principio_SCI.dxf` (editable, mm), `PTT4S_Esquema_principio_SCI.pdf` y `.png` (vista previa).
