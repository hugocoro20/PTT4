# Pasos siguientes · PTT4 COM / SEG / MEG / SCI

Traspaso del 01/12/2026. Este documento permite continuar el trabajo sin el contexto de la conversación anterior. Léelo junto con:
- `README.md`: forma de trabajo.
- `docs/decisiones.md`: decisiones tomadas.
- `docs/criterios/CE4_CRITERIOS_DIMENSIONADO_PARA_PTT4.md`: criterios.
- `docs/dimensionado/solucion_PTT4.md`: resultados del dimensionado.

## Estado a 02/12/2026 (léase primero)

El trabajo de esta fase está en `scripts/dim/` y se regenera entero con `scripts/regenerar.sh` (salidas en `datos/salida/`). Las decisiones, con fecha y motivo, están en `docs/decisiones.md`.

**Hecho (planta baja y sótano de bombas):**
- Alcance: sala de bombas (= «edificio anejo» del PCP) con su sótano (foso de 3 × 10,35 m a −4,79 m), sala de racks, CT, CGBT, alta temperatura y patio vallado de la fachada este. La franja 29–38 queda fuera.
- Control de accesos: lector + UCA en puertas exteriores, llave electrónica en interiores, 3 UCA, estación de carga en racks → `build_inventario.py`, `plano_puertas.py`.
- CCTV: 16 bullet exteriores (8 en bombas), minidomos enfrentados a cada puerta y en la escalera, NVR en R02 → `plano_camaras_exteriores.py`, `plano_seguridad_conjunto.py`.
- Intrusión: 14 volumétricos, 4 teclados, 3 sirenas interiores y 2 exteriores, central en R02 → `plano_volumetricos.py`.
- Megafonía: 13 proyectores en P00 + 1 en el sótano, 6 zonas → `plano_megafonia.py` (incluye las sirenas).
- Redes: R01 (IT + OT) y R02 (seguridad + megafonía) en la sala de racks; armario de seguridad de 12U en bombas; conversores de medios en dos cajas para CE-12/14/15 → `build_dim.py`.
- Bandejas: voz, datos y control 200×100 con separador y megafonía 100×60 E90 sobre el trazado del PCP; 10 pasamuros EI 60 → `build_cables.py`, `plano_bandejas.py`.
- Listado de elementos para BIM: `datos/salida/PTT4_Elementos_seguridad_P00.xlsx`.

**Pendiente, por orden:**
1. Respuestas del usuario: avisadores ópticos en alta temperatura (90–96 dB(A)); volumétrico en la puerta de galería del sótano; superficie real de la sala de racks (el anejo PCI dice 25 m²); confirmar el riesgo del comentario MED-CNC-GEN-006-016 al juntar datos y control.
2. SCI: re-contar el Apéndice 8 (`datos/entrada/`) con los criterios del anejo v1 y rehacer anejo y listado solo con producción; partida alzada de integración con el sistema de SAMPOL.
3. Anejo de estrategia de sectorización (zonas de megafonía y posición exacta de pasamuros).
4. Anejo COM con todo lo anterior, respuesta a los comentarios DIC, presupuesto y pliego.

Fuentes de ACC recibidas el 02/12 (sótano, fichas de ruido, anejo PCI, planos CLI): no están en el repo; solo se usaron para leer.

## 0. Alcance redefinido el 01/12/2026 (prevalece sobre lo que sigue)

Solo se actúa en lo nuevo o modificado (`planos/alcance/`, decisiones del 01/12 en `docs/decisiones.md`):
- **Zonas con todos los sistemas** (CCTV, accesos, intrusión, megafonía de evacuación, tomas, bandejas): sala de bombas (P00 + sótano), CT, CGBT, alta temperatura y sala de racks.
- **Fuera:** zona tachada M–P / 29–38. Aerotermia y edificio anejo no están marcados (a confirmar si salen; ver apartado 0.1).
- **CCTV exterior:** nueva vigilancia perimetral del edificio de bombas y de la zona de alta temperatura. NVR en el rack de la sala de racks.
- **SCI:** solo los puntos del Apéndice 8 de producción. El edificio queda en el sistema de control existente (SAMPOL); integración por partida alzada.
- Inventario de partida: `scripts/dim/build_inventario.py` → `datos/salida/PTT4_Inventario_alcance.xlsx`.

### 0.2 Control de accesos
Criterio cerrado el 01/12 (ver `docs/decisiones.md`): exteriores con lector + UCA, interiores con llave electrónica. Inventario: 7 puertas con lector en 3 UCA, 8 interiores con llave (más las galerías del sótano), estación de carga en la sala de racks.
Comentarios que hay que dejar resueltos: #663, #666, #280 (resueltos con este criterio), #664 (intrusión), #665 (cámaras existentes/nuevas y perímetro), #848 (NVR local), #875 (cerrajería), #817 (puerta del vallado LA/LT), #439 (edificio anejo), #43 (elementos BIM fuera del Anexo B).

### 0.3 Búsqueda en ACC (02/12/2026, hecha por el usuario con Cowork, solo lectura)
- Sótano de bombas: no hay plano de PTT4 en `03_WIP\PTT4\04_DRA\INS\PDF` ni en `38-IT\PCD`. Solo los detalles CLI-P00-0124 (calor) y 0125 (frío) con la bajada al sótano. El PS1 encontrado es de PTT4S.
- Sectorización: no hay plano SECTOREVAC. El anejo PCI del PCD (`38-IT\PCD\2. PCI\...CONTRAINCEND.docx`) remite a un anejo de estrategia de sectorización y evacuación.
- Arquitectura con nombres de locales: no encontrada.
- Ruido: fichas de bombas de calor agua-agua AT/MT (Trane, Carrier, Daikin) en `38-IT\PCD\1. Producción\1. Anejo\Apéndice 1. Producción\Apéndice 1.1. Uds. de producción`. Sin dato de ruido de las bombas de circulación (Grundfos) ni del CT.
- Megafonía: nada específico de PTT4. Se cita una norma de la Dirección TIC de equipamiento de comunicaciones y megafonía v3.2 (16/01/2018): comprobar si aplica.

### 0.1 Dudas abiertas con el usuario
- Plano o descripción del sótano de bombas (galerías y puertas).
- ¿Uno o dos racks en la sala de racks (R01/R02 de 800×800 caben: la sala mide unos 3,9 × 4,9 m)?
- ¿Aerotermia (AM-01) y edificio anejo quedan fuera?
- ¿Puesto de supervisión propio del SCI nuevo o solo a través del sistema existente?
- ¿Sigue la partida de integración del CT en SIGIDEL?
- Apéndice 8: rótulo «Terminal 4 Satélite» en el total, cabecera «Apéndice 4», falta la columna de integración.

## 1. Dónde estamos

| Entregable / tarea | Estado | Dónde |
|---|---|---|
| Anejo COM 06.01 v1 (27/11) | Hecho con la solución de PTT4S, antes de adoptar los criterios de CE4. **Hay que actualizarlo** con las decisiones del 01/12 (apartado 4). | Script `scripts/com/build_com.py`. El .docx está en OneDrive `T4\PTT4\05 PCD\Trabajando comunicaciones\PTT4-AYEL-PCD-GEN-ANE-INS-COM-GEN-0000-V00-COMUNICAC.docx` |
| Anejo SCI v1 (27/11) | Hecho. 9 cuadros y 17 cajas; producción con 942 físicas y 2.736 de integración; edificio con 721 y 1.368. Revisar contra los criterios B1–B11 de CE4 (apartado 5). | `scripts/sci/`. El .docx está en la misma carpeta de OneDrive: `...-BMS-GEN-0000-V00-ANEJOBMS.docx` |
| Listado de puntos v1 | Hecho. | `datos/salida/PTT4_Listado_de_puntos.xlsx`, `scripts/listado/` |
| Partida descompuesta de la integración del CT en el telecontrol eléctrico | Hecha (47.485,38 €/ud). Aparcada por el usuario. | `datos/salida/PTT4_Partida_CT_SIGIDEL_descompuesta.xlsx` |
| Comentarios COM/SEG/SCI que afectan a BIM | Hecho (30/11). Tiene 16 comentarios; los #663, #666, #280, #790 y #817 están «a confirmar». | `datos/salida/PTT4_Comentarios_COM_SEG_SCI_para_BIM.xlsx`, `scripts/bim/build_comentarios_bim.py` |
| Cruce de los criterios de CE4 con PTT4 | Hecho y aceptado por el usuario (01/12). | `docs/decisiones.md` |
| **Dimensionado de la solución completa para BIM** | **En curso.** El libro de cálculo paramétrico está hecho. Falta el inventario puerta a puerta. | `scripts/dim/build_dim.py`, `datos/salida/PTT4_Dimensionado_SEG_COM_MEG_calculos.xlsx` |

## 2. Bloqueo actual: planos de arquitectura en PDF

Para colocar los elementos puerta a puerta hacen falta los nombres de los locales, las puertas y la sectorización. Ahora mismo no se pueden leer:
- **Planos de ACC** (`03_WIP\PTT4\04_DRA\INS\PDF`): son solo de instalaciones. Las plantas ICO P00 0301 y P10 0302, IEL, PCI, SAN y CLI traen la retícula (ejes A–Q / 1–48) y los muros, pero **ningún nombre de local**.
- **DWG de arquitectura**: están en `OneDrive T4\PTT4\Archivos orden\DOCUMENTO Nº02. PLANOS\02.01_ARQUITECTURA\`. Son AutoCAD 2018 (AC1032) y no se pueden abrir en el entorno de Claude. LibreOffice no los lee y la compilación de libredwg está bloqueada.

**Planos ya en el repo (01/12):** `planos/pdf_instalaciones/` contiene ICO P00-0301 y P10-0302 (Distribución de telecomunicaciones) e IEL P00/P10.

**Acción del usuario:** exportar a PDF desde AutoCAD los cuatro planos siguientes y subirlos al repo en `planos/pdf_arquitectura/` (o dejarlos en `OneDrive T4\PTT4\PLANOS\`):
1. `PTT4-AYEL-PCP-PTT4-PL-ARQ-GEN-GEN-0001-V00-EDIFANEXPLANT` (edificio anejo)
2. `PTT4-AYEL-PCP-PTT4-PL-ARQ-GEN-GEN-0004-V00-EDIFEXISTPLANT` (edificio existente)
3. `PTT4-AYEL-PCP-PTT4-PL-ARQ-GEN-GEN-0003-V00-AEROTERPLANTALZADSECC` (aerotermia)
4. `PTT4-AYEL-PCP-PTT4-PL-ARQ-PCI-P00-0001-V00-SECTOREVAC` (sectorización y evacuación, que determina las zonas de megafonía)

Si existe una versión PCD de arquitectura, es preferible a la del PCP.

Referencias complementarias que ya se han localizado:
- Nombres de locales del edificio existente, según el proyecto SAMPOL. Están en `03_WIP\PTT4\05_DOC\4. Documentación de referencia\4.1 Proyecto Modificación SAMPOL\03.02 PLANOS\3531-GEN-03-01-R0 IMPLANTACION.pdf`: sala motores, sala calor, sala frío, sala media tensión, oficinas central frigorífica, edificio sala frío y bombas de calor.
- Puertas de la sala de frío y de la sala eléctrica: `3531-CIV-08-02` y `3531-CIV-08-05` (en la misma carpeta).
- Planta del existente sin nombres de local: `03_WIP\PTT4\07_MMD\01_PHT\260312 - Visita central SAMPOL PCP\1.Planta.pdf`.

## 3. Dimensionado para BIM: pasos en orden

Base: los criterios de CE4 y la profundidad de PTT4S. El libro `PTT4_Dimensionado_SEG_COM_MEG_calculos.xlsx` se recalcula solo al cambiar la hoja **Entradas**. Los recuentos actuales son los del anejo COM v1 y hay que sustituirlos.

1. **Inventario de locales y puertas.** Crear una hoja con los campos: id de puerta, local de origen y destino, eje de retícula, nº de hojas, si es exterior o interior, EI, si es salida de evacuación y tipología.
   - **A** (lector + UCA): accesos de personal y salas críticas. Son el CCP/cuarto RMS, la sala MT/CT, la sala BT y la sala AT, más los accesos al edificio anejo.
   - **B** (cilindro electrónico compatible con la llave electrónica en explotación): salas técnicas de uso esporádico. Partida de L01 a L04: aerotermia norte y sur, sótano del anejo a galería y sala de intercambiadores.
   - **C** (mecánica + contacto de intrusión): puertas exteriores de recintos sin personal.
   - **D**: el resto, con cierre mecánico.
   - Las DTP piden llave electrónica en cuartos técnicos y en el cuarto de racks, más una estación de carga, y UCA solo en puertas con tarjetero (comentarios #663, #666 y #280).
2. **Requisitos operativos de CCTV por emplazamiento.** Para cada punto: amenaza, objetivo y densidad.
   - 80 px/m en perímetro, 125 en circulaciones y salas de máquinas, 250 en salas técnicas y CCP, 500 en accesos.
   - Las distancias máximas están en la hoja CCTV: por ejemplo, 500 px/m llega a 3,0–8,5 m y 250 px/m a 6,0–17,0 m.
   - Un domo enfrentado a cada acceso exterior y uno por escalera y planta.
   - Los campos de unos 170° se cubren con dos minidomos.
   - Minidomo en interior con toma doble; bullet en exterior en cable directo S/FTP.
   - Puntos a más de 90 m: AM-01. Las cámaras de aerotermia ya están previstas así.
3. **Intrusión.**
   - Volumétricos de triple tecnología con antienmascaramiento en accesos y pasillos.
   - Un contacto por hoja, de dos circuitos aislados si informa también a la UCA.
   - Teclados a 1,40 m. Avisador interior ≥ 100 dB y exterior ≤ 90 s.
4. **Megafonía.**
   - Zonas según SECTOREVAC.
   - Difusores de 30 W EN 54-24: empotrados en falso techo, proyector en el resto.
   - Potencia de toma por cálculo acústico.
   - Líneas A/B en recorridos de evacuación.
   - Caída de tensión ≤ 10 % (la hoja Megafonía tiene las fórmulas).
5. **Tomas.**
   - Todas dobles y sin mezclar dominios.
   - Teléfonos IP según el criterio T2: puesto, MT, BT y sótano.
   - 4 tomas de mantenimiento en el sótano.
   - Comprobar si hay aseo accesible. Si no lo hay, no se pone interfonía.
6. **Canalizaciones.**
   - Seguir el recorrido ICO del PCP: bandeja 200×60 a 4,195 m NPT en P00 y a 4,070 / 6,470 / 10,070 m en P10, con los puntos de «sube/baja» entre plantas indicados en `ayeus/03_planos_pcp/...ICO-P00-0301` y `...P10-0302`.
   - Añadir la bandeja de control 100×400 y la de megafonía 100×60 E90.
   - Calcular la ocupación por tramo en la hoja Bandejas.
7. **Actualizar la hoja Entradas** con los recuentos del inventario y regenerar el libro.
8. **Excel de elementos para BIM**, con una fila por elemento: id, sistema, tipo, local, eje de retícula, planta, cota de montaje, conexión (toma, panel o switch, UCA) y armario. Aplicar la nomenclatura del BEP (`ayeus/02_bim/...AnexoCTablaNomenclatura.xlsx`) y el listado de elementos (`...AnexoBListadoElementos.xlsx`).
9. **Planos marcados** P00/P10 con los elementos por eje, para que BIM modele. Sin marcas de revisión en los entregables.

## 4. Cambios pendientes en el anejo COM (después del dimensionado)

Aplicar en `scripts/com/build_com.py` las decisiones del 01/12:
- **Armarios:** sustituir los dos armarios de 800×1200 (armario 2 con SCSF+OT) por R01 (IT+OT) y R02 (SCSF + NVR + intrusión + megafonía), ambos de 800×800, más el AM-01 en aerotermia.
- **Grabación:** de las cabinas de la Dirección TIC a un NVR local en R02.
- **Electrónica:** la suministra el proyecto, dentro del capítulo de voz y datos.
- **Control de accesos:** quitar los electroimanes y los pulsadores. Poner cerradura electromecánica con REX integrado y salida mecánica libre (UNE-EN 179/1125), tipologías A/B/C/D y estación de carga de llaves.
- **Fibra:** de 2 troncales de 48F con reparto 16/16/16 a cables de 24F OS2 por dominio. La asignación de fibras la hace la Dirección TIC y no se numeran.
- **Bandejas:**
  - Las de 300×100 y la de 200×60 se sustituyen por una 200×60 con separadores (≤ 60 %).
  - Se añaden la de control 100×400 y la de megafonía 100×60 E90 con PH120.
  - Las entradas al cuarto pasan a 600×100.
- **Megafonía:**
  - Se quitan los altavoces de 6 W y la amplificación de 2×500 W.
  - Se ponen difusores de 30 W en 100 V, canal ≥ 1,25 × zona y amplificador de reserva.
  - Baterías por cálculo.
- **Cable:** Cca-s1b,d1,a1.
- **Redacción:**
  - Quitar las remisiones a otros anejos («Anejo XX.XX»).
  - No nombrar otras disciplinas.
  - Mantener ONVIF S y Security Desk, porque lo exige el comentario COM-004 de Aena. Es la única excepción a «sin marcas».

## 5. Anejo SCI

Revisar contra CE4 B1–B11:
- B1: una pareja HSBY con las CPU en cuadros distintos.
- B2: controladores de servicios independientes.
- B3: relés por Ethernet individual.
- B4: 230 Vca con 2 fuentes de 24 Vcc redundantes.
- B5: zócalo de 200 mm.
- B6: reserva del 20 %.
- B8: MT al telecontrol eléctrico y BT/PCI al BMS corporativo.
- B11: presupuesto como partida alzada sobre CE3. **Confirmar con la jefatura** si aplica en PTT4.

## 6. Después

1. Presupuesto por script, con el redondeo de Presto y la base de precios PTT4S/CE4. Revisar los precios heredados sin fuente, como el kit de pasamuros.
2. Pliego (PPT) y planos COM/SEG/MEG.
3. Respuesta a los comentarios DIC. El maestro es `ayeus/01_comentarios/REVISION_PTT4_Integrado_clasificado_rev1711.xlsx`, columna J = responsable, PAU = nuestros (unos 50).
4. Conseguir los adjuntos de las incidencias ACC #880 (MAD SEG) y #881 (MAD TIC), que solo están como adjuntos en ACC.

## 7. Reglas que no hay que olvidar

- No modificar ficheros del usuario en OneDrive ni en ACC. Solo se crean ficheros nuevos en `T4\PTT4\05 PCD\Trabajando comunicaciones\`. Las carpetas de ACC y de Rubén son de solo lectura.
- En los entregables:
  - No usar marcas comerciales, ni las palabras «pendiente» o «provisional», ni marcas de revisión.
  - Desarrollar las siglas.
  - IP/VLAN y fibras las define la Dirección TIC.
- La red de control va a la red OT del aeropuerto, no a la RMS.
- Prevalencia: comentario literal de Aena > criterio CE4 > solución PTT4S > PCP V00.
