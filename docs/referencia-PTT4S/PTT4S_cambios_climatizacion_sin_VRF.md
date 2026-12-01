# PTT4S · Cambios por la climatización hidráulica (sin VRF)

Fuente: `PCP_PTT4S_Apéndice 8. Listado de puntos_AFL.xlsx` (nuevo). Respecto a la versión del 22/10 **solo cambia la hoja CLI (nueva)**. Las hojas de producción, FON y PCI siguen igual, así que el Bloque A del anejo, el listado de producción y sus partidas no se tocan.

Ahora la climatización del edificio es **hidráulica**:

- grupo de bombeo de climatización con 4 bombas, intercambiador y 2 válvulas de tres vías;
- **13 fancoils de cuatro tubos**;
- **1 climatizador**;
- **1 recuperador**;
- ventilación de la nave con setas de parada y detectores de refrigerante;
- presurización de la escalera en kit.

**Ya no hay unidades VRF** y desaparece la pasarela VRF.

---

## 0. Antes de cerrar: confirmar con climatización

1. **Extractores: 9 en su hoja frente a 12 en el esquema de ventilación.** Los 12 son VCT-1 a VCT-6, VS-1, VCE-1, VPCI-1, VB-1, VB-2 y VA-1. He mantenido los 12 del esquema hasta que digan cuáles son los 9.
2. **Recuperadores: 1 en su hoja frente a 4 (UR-1 a UR-4) en la memoria antigua.** He tomado 1.
3. **Subtotales de su hoja mal sumados** en climatizador, extractores, ventilación RSIF y presurización. En todos aparece "1 · 2 · 0 · 0". La suma real de su hoja da 99 EA · 103 ED · 71 SA · 51 SD.
4. **Tipos de señal cambiados en su hoja:**
   - los estados de las bombas están como EA y las órdenes como SA;
   - las setas y los detectores de refrigerante están como SD;
   - la "señal incendio centralita" está como SA;
   - la "alarma general recuperador" tiene 13 en vez de 1;
   - en el grupo de clima pone "bombas agua potable".

   Lo he normalizado con nuestro criterio (apartado 1).
5. **Lo que no aparece en su hoja y mantenemos:** compuertas cortafuegos motorizadas (4), sonda de temperatura de la sala BT/MT y condiciones exteriores.

## 1. Criterio aplicado (el de la hoja "Criterios" del apéndice)

- **Motores:** estado ED, alarma ED y orden SD. Si llevan variador o EC, además consigna SA.
- **Entradas digitales (ED):** setas, selectores de mando manual, presostatos de caudal, detectores de fuga y señal de incendio.
- **Fancoils:** se integran por los **controladores unitarios** (INT), uno cada dos fancoils, como teníamos: 7 controladores para 13 fancoils.
- **Climatizador, recuperador y grupo de bombeo:** se cablean a borna al CCI-03.
- **Contadores de energía:** por bus (INT).

Recuento resultante de climatización y ventilación:

| | EA | ED | SA | SD | INT | Físicas |
|---|---|---|---|---|---|---|
| Antes (VRF) | 5 | 62 | 2 | 29 | 240 | 98 |
| **Ahora** | **22** | **106** | **16** | **37** | **152** | **181** |

---

## 2. Apéndice. Listado de puntos (xlsx)

### Hoja "Listado de puntos"

- **Fila 4:** `REVISIÓN: V02 · 11/11/2026 · climatización hidráulica según el listado de climatización (sin VRF)`
- **Borrar las filas 14 a 44:** unidades exteriores VRF, unidades interiores VRF, fancoils de talleres y almacenes, y recuperadores UR-1 a UR-4.
- **En su lugar, añadir estos bloques** (todos en el CCI-03, sistema CLIMATIZACIÓN Y VENTILACIÓN):

**GRUPO DE BOMBEO DE CLIMATIZACIÓN** · 1 ud · TAG CLI-CB · Listado de climatización (hoja CLI)

| Nº | Descripción | Uds | Señales/ud | Total | Comentario |
|---|---|---|---|---|---|
| 1 | Estado de marcha de las bombas | 4 | 1 ED | 4 ED | |
| 2 | Alarma / fallo de variador de las bombas | 4 | 1 ED | 4 ED | |
| 3 | Orden de marcha / paro de las bombas | 4 | 1 SD | 4 SD | Discrepancia orden/estado calculada. |
| 4 | Consigna de velocidad de las bombas | 4 | 1 SA | 4 SA | |
| 5 | Presión diferencial de los circuitos de frío y calor | 2 | 1 EA | 2 EA | Alarma de baja presión calculada. |
| 6 | Temperaturas del intercambiador | 4 | 1 EA | 4 EA | |
| 7 | Orden de las válvulas de tres vías de circulación mínima | 2 | 1 SA | 2 SA | |
| 8 | Alarma general del sistema | 1 | 1 ED | 1 ED | |
| 9 | Contadores de energía del circuito | 2 | 5 INT | 10 INT | Por bus. |
| | **Subtotal** | | | **6 EA · 9 ED · 6 SA · 4 SD · 10 INT** | |

**FANCOILS DE CUATRO TUBOS** · 13 uds · TAG CLI-FC · Controlador unitario cada 2 fancoils en bus BACnet MS/TP hasta el CCI-03

| Nº | Descripción | Uds | Señales/ud | Total |
|---|---|---|---|---|
| 1 | Temperaturas de retorno de agua de frío y de calor | 13 | 2 INT | 26 INT |
| 2 | Estado y orden de las válvulas de frío y de calor | 13 | 4 INT | 52 INT |
| 3 | Estado y consigna del ventilador EC | 13 | 2 INT | 26 INT |
| 4 | Estado del filtro y alarma general | 13 | 2 INT | 26 INT |
| 5 | Lectura y ajuste de consigna (termostatos) | 6 | 2 INT | 12 INT |
| | **Subtotal** | | | **142 INT** |

**CLIMATIZADOR** · 1 ud · TAG CLI-CL

| Nº | Descripción | Uds | Señales/ud | Total |
|---|---|---|---|---|
| 1 | Filtros sucios (renovación, prefiltro, retorno e impulsión) | 1 | 4 ED | 4 ED |
| 2 | Estado de los ventiladores de impulsión y retorno | 1 | 2 ED | 2 ED |
| 3 | Orden de marcha / paro de los ventiladores | 1 | 2 SD | 2 SD |
| 4 | Modulación de los ventiladores | 1 | 2 SA | 2 SA |
| 5 | Presostatos de caudal de los ventiladores | 1 | 2 ED | 2 ED |
| 6 | Temperaturas de aire de impulsión y retorno | 1 | 2 EA | 2 EA |
| 7 | Modulación de la compuerta de recirculación | 1 | 1 SA | 1 SA |
| 8 | Estado de compuertas (recirculación, renovación, extracción, bypass 1 y 2) | 1 | 5 ED | 5 ED |
| 9 | Confirmación de paro por alarma de incendio | 1 | 1 ED | 1 ED (enclavamiento cableado desde la central) |
| 10 | Consumo energético y caudal | 1 | 2 EA | 2 EA |
| 11 | Temperaturas de agua de impulsión y retorno | 1 | 4 EA | 4 EA |
| 12 | Orden de las válvulas de dos vías | 1 | 2 SA | 2 SA |
| 13 | Alarma general | 1 | 1 ED | 1 ED |
| | **Subtotal** | | | **8 EA · 15 ED · 5 SA · 2 SD** |

**UNIDAD DE RECUPERACIÓN DE CALOR** · 1 ud · TAG CLI-RC

| Nº | Descripción | Uds | Señales/ud | Total |
|---|---|---|---|---|
| 1 | Temperaturas de aire de retorno, impulsión y expulsión | 1 | 3 EA | 3 EA |
| 2 | Filtro sucio de aire de renovación | 1 | 1 ED | 1 ED |
| 3 | Estado de los ventiladores de impulsión y retorno | 1 | 2 ED | 2 ED |
| 4 | Orden de marcha / paro de los ventiladores | 1 | 2 SD | 2 SD |
| 5 | Modulación de los ventiladores | 1 | 2 SA | 2 SA |
| 6 | Presostatos de caudal de los ventiladores | 1 | 2 ED | 2 ED |
| 7 | Estado de compuertas | 1 | 4 ED | 4 ED |
| 8 | Confirmación de paro por alarma de incendio | 1 | 1 ED | 1 ED (enclavamiento cableado desde la central) |
| 9 | Alarma general | 1 | 1 ED | 1 ED |
| | **Subtotal** | | | **3 EA · 11 ED · 2 SA · 2 SD** |

- **Bloque EXTRACTORES DE LA NAVE (VNT/VNB, fila 45): añadir 4 líneas** detrás de la 3:
  - 4 · Selector de mando manual imperativo · 1 ud · 1 ED
  - 5 · Setas de parada de emergencia de la ventilación · 5 uds · 1 ED → 5 ED
  - 6 · Detectores de fuga de refrigerante · 3 uds · 1 ED → 3 ED · comentario: "Mando de la extracción por fuga."
  - 7 · Señal de incendio de la central · 1 ud · 1 ED

  El subtotal pasa a **0 EA · 34 ED · 0 SA · 12 SD**.
- **Bloque PRESURIZACIÓN DE LA ESCALERA (fila 76): añadir 4 líneas:**
  - 5 · Selector de mando manual · 1 ED
  - 6 · Seta de parada · 1 ED
  - 7 · Señal de incendio de la central · 1 ED
  - 8 · Consigna de regulación del ventilador · 1 SA

  El subtotal pasa a **1 EA · 5 ED · 1 SA · 1 SD**. En la cabecera, comentario: "En kit (listado de climatización)".
- **Sin cambios:** extractores VCT, VS-1, VCE-1, VPCI/VB, VB-2/VA-1, compuertas cortafuegos, sonda de la sala BT/MT y condiciones exteriores.
- **TOTAL INSTALACIONES DEL EDIFICIO:** `45 | 729 | 16 | 105 | 3183` (antes 28 | 685 | 2 | 97 | 3271).

### Hoja "Resumen"

- Fila CLIMATIZACIÓN Y VENTILACIÓN: `22 | 106 | 16 | 37 | 152 | 181`
- Fila TOTAL EDIFICIO: `45 | 729 | 16 | 105 | 3183 | 895`
- Fila CCI-03: `22 | 117 | 16 | 37 | 160 | 192 | 4 | 10 | 7 | 22 | 2 | 650`
- Fila TOTAL PLANTA: `239 | 1316 | 156 | 362 | 4956 | 2073 | 36 | 111 | 64 | 221 | 22 | 7100`
- La fila de integración directa (149) no cambia.

### Hoja "Criterios"

- **Fila "Equipos integrados":** `Fancoils (por sus controladores unitarios), contadores de energía, SAI, analizadores, relés de AT y controladores DALI por comunicaciones (INT). El climatizador, el recuperador y el grupo de bombeo de climatización se cablean a borna. Se cablean siempre las señales de seguridad o enclavamiento.`
- **Añadir en BASE DE LAS CANTIDADES:** `Climatización | Listado de puntos de climatización (hoja CLI): grupo de bombeo, 13 fancoils de cuatro tubos, 1 climatizador y 1 recuperador de calor.`

---

## 3. Anejo 06.11 SCI (ANEJOBMS.docx)

**a) Tabla 5, fila CCI-03.** Sustituir el texto de la tercera columna por:
> Gestión del grupo de bombeo de climatización, de los fancoils de cuatro tubos mediante controladores unitarios, del climatizador y de la unidad de recuperación de calor, de los ventiladores y extractores de la nave, de la sala de baja y media tensión y del sótano, presurización de escalera, compuertas motorizadas, detección de fugas de refrigerante, y centrales de control de accesos e intrusión y de megafonía de evacuación.

**b) Apartado "Topología y distribución de los cuadros de control".** Sustituir el párrafo "La climatización de los locales del edificio se resuelve con dos sistemas VRF…" por:
> La climatización de los locales del edificio es hidráulica: un grupo de bombeo de climatización con intercambiador alimenta trece fancoils de cuatro tubos, gobernados por controladores unitarios, uno por cada dos fancoils, conectados por bus al controlador del CCI-03, así como un climatizador y una unidad de recuperación de calor, cableados a borna al mismo cuadro.

**c) Apartado 6.2 Sistema de control de climatización y ventilación del edificio (CLI)**

- Sustituir el párrafo "La climatización de las estancias se resuelve mediante sistemas de expansión directa… (VRF)…" por:
> La climatización de las estancias es hidráulica y se alimenta desde los circuitos de frío y de calor de la propia planta a través de un grupo de bombeo de climatización con intercambiador y válvulas de tres vías de circulación mínima. Da servicio a trece fancoils de cuatro tubos, a un climatizador y a una unidad de recuperación de calor para la ventilación. La supervisión se articula como sigue:
- Sustituir el párrafo "Unidades exteriores e interiores VRF: …" por:
> Grupo de bombeo de climatización: Se cablean a borna el estado, la alarma y la orden de marcha de las cuatro bombas y su consigna de velocidad, las sondas de temperatura del intercambiador, los presostatos diferenciales de los circuitos de frío y de calor y la orden de las válvulas de tres vías. Los dos contadores de energía del circuito se integran por bus.
- Sustituir el párrafo "Unidades de recuperación de calor: Se integran por comunicaciones a través de la misma pasarela…" por:
> Climatizador y unidad de recuperación de calor: Se cablean a borna al cuadro CCI-03 el estado, la orden de marcha y la modulación de los ventiladores de impulsión y retorno, los presostatos de caudal, el estado de los filtros y de las compuertas, las temperaturas de aire y, en el climatizador, las temperaturas de agua, el consumo y la orden de sus válvulas de dos vías. El paro por alarma de incendio se cablea a borna por su carácter de enclavamiento de seguridad.
- Sustituir el párrafo "Fancoils de talleres y almacenes: …" por:
> Fancoils de cuatro tubos: se gobiernan mediante controladores unitarios, uno por cada dos fancoils, conectados por bus BACnet MS/TP o Modbus RTU al controlador del cuadro CCI-03, que exponen las temperaturas de retorno de agua, el estado y la orden de las válvulas de frío y de calor, la velocidad del ventilador EC, el estado del filtro, la consigna y las alarmas. Se evita así el cableado individual desde el cuadro hasta cada unidad, y ante una pérdida de comunicación con el controlador principal cada fancoil sigue funcionando con su controlador unitario.
- **Borrar** el párrafo "Unidades terminales de los locales climatizados: Controladores de habitación…". Ya lo cubren los controladores unitarios de los fancoils.
- En el párrafo del censo ("El esquema de principio de ventilación del proyecto fija el censo…"), sustituir el final "…cuatro unidades de recuperación de calor (UR-1 a UR-4) y las veinte unidades interiores de expansión directa distribuidas por las estancias." por:
> …y, para la climatización de los locales, un climatizador, una unidad de recuperación de calor y trece fancoils de cuatro tubos. La ventilación de la nave dispone además de un selector de mando manual, cinco setas de parada de emergencia y tres detectores de fuga de refrigerante.
- **Tabla 13:**
  - Borrar las filas "Unidad exterior VRF | 20 INT" y "Unidad interior VRF / unidad terminal con controlador de habitación | 8 INT".
  - Cambiar "Unidad de recuperación de calor | 1 ED · 6 INT" por `Unidad de recuperación de calor | 3 EA · 11 ED · 2 SA · 2 SD`.
  - Cambiar "Fancoil con controlador unitario (…) | 7 INT" por `Fancoil de cuatro tubos con controlador unitario (un controlador cada dos fancoils, integrado por bus) | 10 INT`.
  - Cambiar "Ventilador de presurización de escalera | 1 EA · 2 ED · 1 SD" por `Ventilador de presurización de escalera (en kit) | 1 EA · 5 ED · 1 SA · 1 SD`.
  - Añadir `Grupo de bombeo de climatización (cuatro bombas con variador) | 6 EA · 9 ED · 6 SA · 4 SD · 10 INT`.
  - Añadir `Climatizador | 8 EA · 15 ED · 5 SA · 2 SD`.
  - Añadir `Seta de parada de emergencia de la ventilación | 1 ED`.
- **Ilustración 7:** hay que rehacerla. Ahora muestra la pasarela VRF, las unidades exteriores (3) e interiores (20) y los recuperadores (4). La nueva debe llevar:
  - cableado a borna: grupo de bombeo, climatizador, recuperador, ventiladores y extractores, setas y detectores de refrigerante;
  - por bus: controladores unitarios de fancoil (7) y contadores de energía;
  - enclavamiento: paro por incendio.

**d) Protección contra incendios.** En el párrafo "Interacción con Climatización (CLI): Paro inmediato de las unidades de recuperación de calor y de los ventiladores de tratamiento de aire…", cambiar "de las unidades de recuperación de calor" por "del climatizador, de la unidad de recuperación de calor". Es opcional, pero queda más preciso.

**e) Tabla 24, fila "Climatización y Ventilación (6.2)".** Sustituir por:
> 12 tipos. Mixta: regulación, climatizador, recuperador, grupo de bombeo y enclavamientos cableados; fancoils integrados por sus controladores unitarios.

**f) "Obtención del recuento del proyecto".** Cambiar "812 señales físicas y 3.271 integradas" por **"895 señales físicas y 3.183 integradas"**. Las 149 de integración directa no cambian.

---

## 4. Presupuesto (BC3 / xlsx / Presto)

| Partida | Antes | Ahora | Importe |
|---|---|---|---|
| CS01.02.002 Módulo 16 E/S universales: medición CCI-03 | 1 (total 33) | **4** (total 36) | +6.239,28 |
| CS01.02.003 Módulo 16 ED: medición CCI-03 | 6 (total 107) | **10** (total 111) | +4.272,76 |
| CS01.02.004 Módulo 8 SD: medición CCI-03 | 5 (total 62) | **7** (total 64) | +3.049,26 |
| CS01.02.005 Adaptadores E/S: medición CCI-03 | 3 (total 40) | **4** (total 41) | +172,08 |
| CS01.02.007 Controlador unitario de fancoil | 2 | **7** | +7.376,85 |
| CS01.02.009 Pasarela VRF | 1 | **eliminar partida** | −2.763,25 |
| CS01.04.001 Cable de control: línea CCI-03 | 1.962 m (total 32.172) | **3.456 m** (total 33.666) | +2.898,36 |
| CS01.04.003 Bornas | 1.990 | **2.073** | +169,32 |
| **Total** | | | **+21.414,66 €** |

**PEM: 1.855.760,67 € → 1.877.175,33 €.** El capítulo CS01 pasa de 1.632.878,89 a 1.654.293,55.

Textos de las líneas de medición:

- CS01.02.007: `13 fancoils de cuatro tubos (1 controlador cada 2 fancoils)` → 7
- CS01.04.001: `CCI-03: 192 señales / 2,5 x 45 m` → 3.456
- CS01.04.003: `Señales físicas (2.073)` → 2.073

**Lo que no cambia:**

- **Cajas del CCI-03:** siguen siendo 2 (22 posiciones con la CPU caben en 2 × 12,6).
- **Licencias edificio (CS01.01.002):** el edificio pasa de 4.083 a 4.078 puntos, así que no cambian.
- **Ingeniería edificio (CS01.05.002):** sale de la oferta de Honeywell, que se hizo con VRF. El número de puntos es casi igual, por lo que se mantiene. Si se pide nueva oferta, hay que avisarles.

**Opcional:**

- **Tubo CS01.04.004** (5 m por equipo de campo): hay unos 40 equipos de campo más (sondas, presostatos, válvulas, setas y detectores), lo que serían unos +200 m (≈ +1.792 €).
- **Bus de campo CS01.04.002:** sube un poco con los 7 controladores de fancoil.

Después hay que volver a sacar de Presto los tres PDF (CP1, CP2 y Presupuesto y mediciones) y unirlos.

---

## 5. Otros documentos nuestros

- **MATEREQUIP:**
  - Borrar la fila "PASARELA DE COMUNICACIONES DEL SISTEMA VRF".
  - En "CONTROLADOR UNITARIO DE FANCOIL" se puede afinar: `Salidas para las válvulas de frío y calor de fancoils de cuatro tubos y consigna 0-10 V del ventilador EC.`
- **PPTCAP04:** borrar el apartado 3.4.24.10 "PASARELA DE COMUNICACIONES DEL SISTEMA VRF" completo y actualizar el índice.
- **PPTCAP06:** borrar el apartado 3.6.21.14 "PASARELA DE COMUNICACIONES DEL SISTEMA VRF" completo y actualizar el índice. El 3.6.21.12 (controlador de fancoil) vale tal cual.
- **Memoria, Anejo de Comunicaciones, PPT05 y PPT08:** no mencionan VRF. Sin cambios.
- **Respuestas a comentarios:** ninguna respuesta habla de VRF. Sin cambios.

## 6. De otras disciplinas (solo avisar)

- **PPTCAP03:** el párrafo "La climatización de estos espacios se llevará a cabo mediante unidades exteriores VRF a 2 tubos…" es de climatización. Lo tienen que corregir ellos, igual que su anejo de climatización.
