# Criterios de diseño y dimensionado adoptados en CE4 · Base para PTT4

**Origen:** Anejo 16 «Instalaciones de Comunicaciones y Control» de la Nueva Central Eléctrica CE4 y Sala de Grupos (SG), con los centros de seccionamiento CS-1 y CS-2, Aeropuerto Adolfo Suárez Madrid-Barajas (Aena), fase PCD. Versión de referencia: REV3 del anejo, estado a 26/11/2026, con el pliego PPTCAP04 y el BC3 sincronizados.
**Fecha de extracción:** 01/12/2026.
**Uso:** documento autocontenido para trasladar a otro proyecto (PTT4) los criterios de CCTV, control de accesos, anti-intrusión, redes, cableado, canalizaciones, telefonía, megafonía y BMS. No hace falta acceso al proyecto CE4 para usarlo.

**Leyenda de aplicabilidad:**
- **[GEN]** criterio genérico, transferible tal cual a cualquier proyecto Aena.
- **[GEN-AJ]** método transferible; los valores numéricos se recalculan con los datos de PTT4.
- **[CE4]** decisión específica de CE4/SG (geometría, cantidades o circunstancias del edificio). Sirve de ejemplo, no se copia.

---

## 0. Reglas de redacción acordadas con Aena (aplicables a todo el documento)

| # | Regla | Aplic. |
|---|---|---|
| R1 | **Sin marcas comerciales** en anejo, pliego, presupuesto (ni en códigos de partida) ni esquemas. Equivalencias usadas: VMS → «VMS corporativo de Aena»; llave electrónica tipo Locken → «cilindro electrónico compatible con el sistema de llave electrónica en explotación»; BMS corporativo (EBI) → «BMS corporativo»; PLC M580/X80 → «CPU redundante Hot Standby», «estación de E/S remota (RIO)», «pasarela»; bandeja → siempre «bandeja metálica perforada»; SIGIDEL/SMP-E → «telecontrol eléctrico de Aena»; TIC/DTIC → «Dirección TIC de Aena». | [GEN] |
| R2 | **No se nombra a otras disciplinas** como responsables de exclusiones: «no forma parte del alcance de este anejo», «la disciplina correspondiente», «del proyecto», «la instalación eléctrica del edificio». | [GEN] |
| R3 | **Sin remisiones a otros anejos** («el anejo PCI define…»). La solución propia se describe en positivo: «se integrará…», «se recibirán las señales de…». | [GEN] |
| R4 | **El anejo no se entrega con [PENDIENTE].** Lo no cerrado se resuelve o se redacta en genérico (coordinación con Dirección TIC, Seguridad, ingeniería de detalle o suministrador). | [GEN] |
| R5 | **Siglas desarrolladas** entre paréntesis en su primera aparición, también en títulos. | [GEN] |
| R6 | **Direccionamiento IP, VLAN, QoS, reglas de tránsito y zonificación OT los define la Dirección TIC de Aena.** El anejo no los diseña; la electrónica suministrada debe soportarlos (802.1Q, etc.). | [GEN] |
| R7 | **Reparto de fibras por servicio/dominio lo asigna la Dirección TIC de Aena.** Se dimensiona el cable (p. ej. 24 FO) con grupos y repartidores separados por dominio, sin numerar fibras. | [GEN] |
| R8 | Los **planos mandan** sobre el texto: antes de dar una cifra se cuenta en el plano vigente. | [GEN] |
| R9 | Las **cantidades de esquemas de principio** no se dibujan: «Cantidades, dotaciones y dimensiones según anejo y pliego». | [GEN] |

---

## 1. Marco normativo citado

### 1.1 Normativa de Aena [GEN]
- **NRTC** (Norma de Requerimientos Técnicos de Comunicaciones) v6.1, 21/05/2024: infraestructura RMS, tomas, locales, separaciones, fibra (anexo de FO, límite 2,5 dB), tubos a cajas (4.3.3), entradas a locales (4.1.8), armarios (4.1.4), ambiente 19–23 °C.
- **NTSCI** (Norma Tecnológica de Sistemas de Control Industrial) v4.0, 28/10/2025: apdos. 2.3.1, 2.4 y anexo II (Guía de Conciliación NTSCSF–NTSCI) → **segmentación física IT / OT / SCSF**.
- **NTSCSF** (Norma Tecnológica y Organizativa de Sistemas Críticos de Seguridad Física); NRTC v6.1 la cita como vigente (07/09/2022). Pedir a Aena la edición vigente.
- Norma Organizativa de Sistemas SCADA v3.2; Norma Tecnológica SCADA v3.0 (anexo IV, MAD).
- Ciberseguridad para Proyectos v3.7; cláusula DDTIT_CD v1.3 (01/09/2024).
- Norma DTIC de Equipamiento de Comunicaciones – Megafonía v3.4 (18/03/2021).
- Comentario DCIBER (literal, incidencias CE4 #3/#7): «Se debe cumplir la segregación física y lógica de redes IT, OT/SCI y SCSF conforme a NTSCI y NTSCSF. Los sistemas de CCTV y control de accesos, entre otros, se consideran SCSF.»

### 1.2 Reglamentación [GEN]
- RD 842/2002 (REBT); CTE DB-SI y DB-SUA (SUA 3 ap. 1.2 y Anejo A: punto de llamada accesible); RD 513/2017 (RIPCI).
- RGPD (UE) 2016/679 y LO 3/2018: retención de 30 días como criterio de cálculo, máximo legal un mes.
- Ley 5/2014 de Seguridad Privada y **Orden INT/316/2011** (grado 3 en intrusión; sirena exterior ≤ 90 s).
- Reglamento (UE) 2024/3110 y 305/2011 (CPR). **LSZH no equivale a una clase CPR.**

### 1.3 Normas técnicas [GEN]
| Sistema | Normas |
|---|---|
| Cableado | UNE-EN 50173 (serie); UNE-EN 50174-1:2018+A1:2020; UNE-EN 50174-2:2018; UNE-EN 50310:2016+A1:2020+A2:2026; UNE-EN 61537 (bandejas); UNE-EN 50575 (reacción al fuego); ISO/IEC 11801 (clase EA); ANSI/TIA-568.2-D (MPTL) |
| CCTV | Serie UNE-EN 62676; **UNE-EN IEC 62676-4:2025** (ratificada UNE ene-2026): 6.7 y Tabla 4 (niveles de densidad), 6.8 (colocación), 6.9 (iluminación); ONVIF |
| Intrusión | Serie **UNE-EN 50131** (parte 4 avisadores, **parte 6 alimentación**), UNE-CLC/TS 50131-7 (guía de aplicación); UNE-EN 50136 (transmisión) |
| Accesos | **UNE-EN 60839-11-1:2014**, **60839-11-2:2015**, **UNE-EN IEC 60839-11-5:2020 (OSDP)** |
| Evacuación / puertas | **UNE-EN 179:2009**, UNE-EN 1125 (antipánico, cuando lo exija el CTE), UNE-EN 13637:2016 (solo si hay salida controlada eléctricamente) |
| Integración de alarmas | UNE-EN 50398 (parte 1) |
| Megafonía | UNE-EN 54-16, 54-24, 54-4; **UNE 23007-32:2020** (no existe «UNE-EN 54-32») |
| Red | IEEE 802.3 (PoE), 802.1Q (VLAN), 802.1X, RSTP; ITU-T G.652.D |
| Armarios de control | UNE-EN 61439-1, UNE-EN 62208 |
| Ciberseguridad OT | IEC 62443 (3-2 zonas y conductos; SL-T) |

---

## 2. Arquitectura de redes y dominios

| # | Criterio | Aplic. |
|---|---|---|
| N1 | **Tres dominios físicamente separados**: IT (RMS: usuarios y telefonía), **OT** (control/BMS) y **SCSF** (CCTV, accesos, intrusión). Electrónica, paneles, repartidores y fibras propios por dominio; sin conexión directa; tránsito solo por conductos autorizados por la Dirección TIC. **La VLAN no acredita separación física.** | [GEN] |
| N2 | Lección CE4: se probó a ir a dos dominios (RMS con VLAN de seguridad + OT) por la NRTC v6.1 (anexo 2.4) y **se revirtió** porque NTSCI v4.0 + comentario DCIBER exigen SCSF físico. **No volver a dos dominios.** | [GEN] |
| N3 | Nodos por edificio: **R01** rack de comunicaciones 42U 800×800 (IT y OT con equipos, paneles y fibras separados, sin parcheo cruzado); **R02** rack de seguridad 42U 800×800 (solo SCSF + NVR + central de intrusión + megafonía); **AM-01** armario mural SCSF de campo 12U 600×600×635 para cámaras alejadas. | [GEN-AJ] |
| N4 | Ningún PLC a RMS/IT; cámaras/UCA/centrales nunca en switches IT ni en switches OT de cuadros. | [GEN] |
| N5 | Puntos > 90 m de enlace permanente: fibra, conversión o electrónica dedicada **del mismo dominio** (motivo de los AM-01). | [GEN] |
| N6 | Mantenimiento remoto solo por medios Aena (PAM), cuentas nominativas; sin P2P, nubes de fabricante ni Internet directo. Credenciales de fábrica cambiadas, servicios innecesarios fuera. | [GEN] |
| N7 | La electrónica de red (switches R01/R02/AM-01 y transceptores) **se suministra en el proyecto y se presupuesta dentro del capítulo de voz y datos de cada edificio**, como un proyecto normal (sin subcapítulo detraíble; decisión 26/11). Configuración según Dirección TIC. | [GEN] |

### 2.1 Dimensionado de switches [GEN-AJ]
- Puertos activos = equipos conectados (1 boca por cámara; **las segundas bocas de reserva no activan puerto**).
- PoE: todas las cámaras en **clase 3 (15,4 W/puerto en PSE)**; presupuesto = n.º cámaras × 15,4 W (+20 % margen). Teléfonos IP clase 2.
- CE4 como ejemplo: R02 CE4 35 puertos → switch 48p PoE+ 4 SFP, PoE ≥ 400 W (480 W con margen). R02 SG ≥ 425 W. AM-01 CE4 16p PoE+ + 2 enlace, ≥ 200 W; AM-01 SG 8p PoE+ + 2 SFP, ≥ 92 W. R01: switch IT 48p PoE+ y switch OT 24p 4 SFP. [CE4]
- Requisitos comunes: 802.1Q/X, RSTP, SNMPv3, NTP, doble fuente, SFP monomodo LC.

---

## 3. CCTV

### 3.1 Requisitos operativos y densidad de píxeles [GEN]
- El diseño parte de un **documento de requisitos operativos (OR) por emplazamiento**: amenaza, zona, función, objetivo, luz, distancia, velocidad, privacidad y actuación del operador. **5 MP nominales no garantizan el objetivo.**
- Niveles UNE-EN IEC 62676-4:2025 y asignación adoptada:

| Nivel | Densidad | Aplicación adoptada |
|---|---|---|
| Visión general | > 20 px/m | Vistas complementarias |
| Contorno | > 40 px/m | Seguimiento de trayectoria |
| **Discernir** | **> 80 px/m** | **Perímetro y fachadas (base de diseño)** |
| **Percibir** | **> 125 px/m** | **Circulaciones y pasillos** |
| **Caracterizar** | **> 250 px/m** | **Interior de salas técnicas MT/BT/control** |
| **Validar** | **> 500 px/m** | **Accesos de personal y puntos críticos** |
| Examinar en detalle | ≥ 1.500 px/m | Solo donde Seguridad exija examen facial (no se asigna por defecto) |

- «Validar» no equivale a identificación indubitada de un desconocido. La asignación final la aprueba Seguridad de Aena.

### 3.2 Cálculo de cobertura [GEN-AJ]
- Anchura de escena: **A = H / D** (H resolución horizontal efectiva en px; D densidad objetivo en px/m).
- Distancia máxima: **Dmáx = A / (2·tan(θ/2))**.
- Cámara de referencia 5 MP: H = 2.592 px, sensor 1/2,7" (píxel 2,0 µm, 5,18 mm de anchura), varifocal 3,0–8,5 mm → θ = 81,7° a 33,9°.

| Densidad | A (m) | Dmáx a 3 mm | Dmáx a 8,5 mm |
|---|---|---|---|
| 80 px/m | 32,4 | 18,7 m | 53,1 m |
| 125 px/m | 20,7 | 12,0 m | 34,0 m |
| 250 px/m | 10,4 | 6,0 m | 17,0 m |
| 500 px/m | 5,2 | 3,0 m | 8,5 m |

- Duplicar la densidad reduce a la mitad el ancho cubierto. El zoom digital no añade detalle.
- **Campos de ~170°** no se resuelven con una cámara 5 MP (excede los 81,7° de la óptica y hunde los px/m en los bordes); se descartó también el multisensor. Solución adoptada: **dos minidomos por posición**, uno por campo. [GEN como criterio; CE4: 4 posiciones en el frente oeste, 8 minidomos, tramos de ~28 m vigilados desde los dos extremos → 152 px/m a 28 m, doble cobertura y redundancia ante enmascaramiento.]

### 3.3 Criterios de implantación [GEN]
- Interior: **minidomo**. Exterior: **bullet** en fachada o báculo (al borde de acera; conos nunca hacia el interior del edificio).
- Una cámara por escalera y planta; un domo **enfrentado a cada acceso exterior** (sentido de entrada, también en sótanos), visión frontal y picado reducido.
- Casetas/centros remotos: 1 minidomo interior enfocando la puerta desde dentro, sin exteriores, grabado en el NVR central.
- Ficha por cámara: identificador, local, plano de blanco, distancia y anchura de escena, densidad calculada, altura, focal, iluminación día/noche, velocidad, exposición, códec, tasa, ips.
- **Ensayo de aceptación sobre imagen grabada y exportada** con el perfil de servicio (no solo en directo), con plantilla de ensayo; replanteo previo con Seguridad (sol, contraluz, reflejos IR, EPIs).

### 3.4 Grabación (NVR) [GEN-AJ]
- Base de cálculo: **5 MP, H.265, 12 ips, 4 Mbit/s por cámara, grabación continua 30 días**. La tasa se verifica en escena real; no se aplican factores fijos H.264→H.265. Si el ensayo exige más tasa, se recalcula todo.
- Caudal: **Q = N × 4 Mbit/s** (CE4: 70 × 4 = 280 Mbit/s).
- Almacenamiento por cámara: **C = 4·10⁶ × 86.400 × 30 / 8 = 1,296 TB** (decimales). CE4: 70 × 1,296 = 90,72 TB.
- Exigencias al NVR: **capacidad útil ≥ ~1,35 × vídeo** tras RAID, formato e índices (CE4: ≥ 125 TB útiles); **entrada ≥ ~1,8 × caudal** (CE4: ≥ 500 Mbit/s); canales con reserva (CE4: ≥ 100 canales para 70 cámaras; la reserva de canales **no es licencia**).
- Configuración de referencia: 12 discos × 16 TB, 11 en **RAID 6 + 1 hot spare** → 9 de datos = 144 TB − 10 % = 129,6 TB útiles. SO en almacenamiento separado. RAID no es copia de seguridad.
- **Un único NVR por complejo** en el R02 del edificio principal; resto de edificios y casetas sin grabador local. [CE4: NVR en R02 de CE4]
- Licencias del VMS corporativo = n.º de cámaras instaladas (CE4: 70).
- Pruebas: grabación simultánea, reproducción/exportación, pérdida y reconstrucción de disco, recuperación eléctrica, TB decimales ≠ TiB.

### 3.5 Cableado de cámaras [GEN]
- **Minidomos interiores: toma doble RJ45 Cat 6A** junto al equipo (sobre falso techo o registro), dos enlaces S/FTP al panel SCSF: 1 boca activa + 1 reserva del mismo dominio. Latiguillo apantallado dentro de los 100 m de canal.
- **Bullets exteriores: cable directo Cat 6A S/FTP al puerto del switch**, sin toma ni panel; RJ45 apantallado de campo en ambos extremos; cubierta exterior/UV; canal ≤ 100 m; certificación **MPTL** (ANSI/TIA-568.2-D). Decisión 23/11.
- Longitudes: trazado por bandeja/tubo + 6 m de subidas/bajadas + 3 m de reserva + 6 m en báculos + 4 m bajada a sótano (sin duplicar suplementos ya medidos).
- Todo tramo bandeja → cámara en tubo; en exterior racores y cajas IP66.

### 3.6 Armario de campo AM-01 [GEN-AJ]
- Mural 19" 12U 600×600×635, ≥ 60 kg útiles, llave, equipotencial. Alzado: repartidor FO / panel 24p / organizador / switch PoE+ / PDU / SAI 2U / reserva.
- **SAI propio 750 VA / ≥ 500 W, autonomía ≥ 20 min** (igual que el SAI del edificio). Cálculo CE4: 4 bullets × 12,95 W + 9 domos × 6,4 W = 109,4 W → /0,9 PoE = 121,6 W + 20 W switch = 141,6 W → +20 % = 170 W / 189 VA (34 %). Energía útil batería 2 × 12 V 7 Ah × 0,6 × 0,85 ≈ 86 Wh → ~30 min. Si no llega a 20 min, módulo de baterías externo.
- Consumos tipo usados: **minidomo 6,4 W; bullet 12,95 W (límite clase 3 PD, cubre IR y calefactor)**; rendimiento PoE 0,9.

---

## 4. Control de accesos

| # | Criterio | Aplic. |
|---|---|---|
| A1 | UCA IP **solo en red SCSF** (nunca RMS por VLAN). Decisión local autónoma y buffer de eventos ante pérdida de comunicación. | [GEN] |
| A2 | **Sin pulsadores de salida.** Cada acceso: lector + **cerradura electromecánica con manilla o barra antipánico** de salida mecánica libre + **contacto REX integrado en cerradura o herraje** (evita alarma de puerta forzada) + **contacto magnético por hoja**. Sin electroimanes. La salida libre funciona sin energía, red ni controladora. Decisión 24/11. | [GEN] |
| A3 | Conjunto de salida con **certificado UNE-EN 179** (cerradura + manilla); UNE-EN 1125 donde el CTE exija antipánico; UNE-EN 13637 solo si hay salida controlada eléctricamente. Cumple CTE DB-SI SI 3 ap. 6 y el requisito Aena de que nadie quede encerrado. | [GEN] |
| A4 | Criterio de cierre por tipo de puerta: **(A)** accesos de personal y salas críticas → lector + UCA + cerradura con REX + contacto; **(B)** cuartos técnicos de uso esporádico → **cilindro electrónico** con salida libre; **(C)** puertas exteriores de recintos sin presencia → cerradura mecánica + contacto de intrusión; **(D)** resto → cerradura mecánica según planilla. Cilindros solo en puertas sin lector. | [GEN] |
| A5 | **Un puesto de carga/gestión de llaves electrónicas por edificio**; no se fija n.º de llaves sin plan de usuarios. | [GEN] |
| A6 | **UCA de 4 puertas**, 2 entradas supervisadas por puerta (contacto + REX) → 8 entradas por UCA. N.º de UCA **por reparto geográfico**, no por capacidad teórica (CE4: 5 UCA/18 puertas; SG: 6 UCA/14 puertas). Montaje en pared junto a las puertas. | [GEN-AJ] |
| A7 | **Un módulo de incendio por UCA** que actúa sobre el circuito local de cerraduras; no se tiende una línea PCI a cada puerta ni se depende de BMS/VMS/Ethernet. El cableado central PCI → UCA queda fuera del alcance. | [GEN] |
| A8 | Credencial y lector compatibles con la acreditación aeroportuaria vigente; lector multitecnología seguro; **OSDP Secure Channel** (UNE-EN IEC 60839-11-5). Sin banda magnética. Tarjeta en accesos ordinarios; estudiar **tarjeta + PIN** en sala de control y cuartos de comunicaciones/seguridad. Sin biometría ni esclusas por defecto. Antipassback sin bloquear la evacuación. | [GEN] |
| A9 | Contactos **por hoja**. Si una hoja informa a UCA e intrusión: contacto de dos circuitos aislados o interfaz de aislamiento; **nunca dos entradas supervisadas en paralelo**. Distinguir dispositivos físicos de circuitos en medición. | [GEN] |
| A10 | Lectores, REX y contactos se cablean a la UCA; no cuentan como dispositivos Ethernet. | [GEN] |

### 4.1 Alimentación de UCA y cerraduras [GEN-AJ]
- 12 Vcc. Consumos tipo: controladora 0,30 A; lector 0,10 A; módulo incendio 0,02 A → **0,72 A reposo** (UCA 4 puertas); cerradura 0,50 A solo en apertura → **punta 2,72 A**.
- Autonomía: 2 h reposo + 50 aperturas de 5 s: **C ≥ 1,25 × (0,72 × 2 + 2,0 × 50 × 5 / 3.600) = 2,0 Ah** → batería 12 V 7 Ah (~7,8 h); **fuente ≥ 3,5 A** (punta + recarga).
- Caída de tensión cerradura, 2 × 1 mm²: ΔU = 0,035·L·I; criterio ≤ 10 % (1,2 V) a 0,5 A → **Lmáx 68 m** (51 m con 0,75 mm²).
- Sin alimentación: puerta cerrada desde fuera y libre desde dentro.

---

## 5. Anti-intrusión

| # | Criterio | Aplic. |
|---|---|---|
| I1 | **Grado 3** (Orden INT/316/2011, UNE-EN 50131) para el sistema de intrusión y sus componentes. El grado 3 no se extiende como certificación a CCTV ni accesos. | [GEN] |
| I2 | **Una central por edificio en R02**, transmisión supervisada por SCSF; la pérdida de VMS/red no inhibe la detección local. | [GEN] |
| I3 | Volumétricos de pared (triple tecnología con antimasking) cubriendo accesos y pasillos sin zonas ciegas; **contacto magnético por hoja supervisada**. Zonas = detectores + contactos. | [GEN] |
| I4 | **Módulos de 8 entradas**: n.º = ⌈zonas / 8⌉; no se cuentan entradas nativas de la central no acreditadas. (CE4: 21 + 46 = 67 zonas → 9 módulos / 72 entradas; SG: 34 → 5 / 40.) El suministrador acredita n.º de expansores, bus y carga. | [GEN-AJ] |
| I5 | **Teclados** en la cara del recinto de los accesos con recorrido común real, **a 1,40 m** (replanteo). **Sin nomenclatura T1–Tn ni SI/SE** en documentos. | [GEN] |
| I6 | Avisadores: interiores ≥ 100 dB(A) a 1 m (≈ 70 dB(A) a 30 m por 20·log d) y exteriores con baliza y batería propia. | [GEN] |
| I7 | **Temporización: exterior ≤ 90 s por activación (Orden INT/316/2011)**; interior 3 min configurable. Autoprotección con la misma temporización. **Nunca «sonido ininterrumpido»** en el pliego. | [GEN] |
| I8 | Casetas/centros remotos: **contacto de puerta a un módulo de expansión IP de la central del edificio principal**, por la red SCSF; sin teclado, sirena ni central local. Batería módulo: C ≥ 1,25 × 0,1 A × 30 h ≈ 4 Ah → 7 Ah. | [GEN] |

### 5.1 Autonomía (UNE-EN 50131-6, grado 3) [GEN-AJ]
- 12 Vcc. **30 h de reposo** si el fallo de red y batería se transmite a Seguridad (si no está acreditado, **60 h**) + **15 min de alarma** con todos los avisadores.
- **C ≥ 1,25 × (Ireposo × 30 h + Ialarma × 0,25 h)**; recarga al 80 % en 72 h.
- Consumos tipo (reposo/alarma): central 200/250 mA; expansor 8 entradas 30 mA; teclado 60/120 mA; volumétrico triple tecnología AM 20/25 mA; módulo de transmisión IP 150 mA; avisador interior 5/300 mA; avisador exterior con baliza 20/600 mA; contactos pasivos.
- CE4: Ireposo 1,39 A, Ialarma 3,90 A → **C ≥ 53 Ah**; SG: 1,35 / 4,63 A → **≥ 52 Ah**. Solución: batería de central + **2 fuentes auxiliares supervisadas grado 3 de 12 V/18 Ah** junto a los grupos de expansores más alejados (54 Ah por edificio); el reparto limita además la caída de tensión del bus. [CE4]
- El SAI de red no se declara como autonomía de intrusión.

---

## 6. Telefonía e interfonía

| # | Criterio | Aplic. |
|---|---|---|
| T1 | Telefonía **VoIP/SIP sobre RMS (IT), PoE clase ≤ 2**, conexión directa del terminal (sin cascada a través del PC). Extensiones y perfiles: Dirección TIC. | [GEN] |
| T2 | Dotación por uso, no por n.º de tomas: 1 por puesto de la sala de control + 1 por sala MT + 1 por sala BT + 1 en sótano (+ celdas). CE4: 9; SG: 10. El teléfono del puesto usa la 2.ª boca de la toma doble IT. | [GEN-AJ] |
| T3 | **Sin interfonía** cuando no hay aseo accesible: CTE DB-SUA (SUA 3 ap. 1.2 y Anejo A) y NRTC 2.3 solo la exigen en aseos accesibles; no hay obligación en accesos de personal. La emergencia del personal se cubre con los **teléfonos IP** con destino autorizado y respaldo. Si existe aseo accesible → punto de llamada accesible con recepción en Seguridad y toma doble SCSF. | [GEN] (comprobar aseos en PTT4) |

---

## 7. Cableado estructurado y tomas

| # | Criterio | Aplic. |
|---|---|---|
| C1 | **S/FTP Cat 6A** apantallado, paneles y conectores apantallados, **clase EA (500 MHz)**, certificación del **100 % de enlaces, incluidas segundas bocas y reservas**. Entorno eléctrico crítico (trafos, celdas): el apantallamiento no reduce las separaciones. | [GEN] |
| C2 | Cable horizontal **Cca-s1b,d1,a1** con DoP (NRTC anexo 3.1). **Diámetro máx. Cat 6A ≤ 8,0 mm** (pliego, para que cuadre la ocupación). | [GEN] |
| C3 | **Todas las tomas son dobles** (2 RJ45, 2 cables, 2 mecanismos apantallados, caja con borne de tierra), junto a la toma de corriente; **2 tubos exclusivos Ø int. ≥ 25 mm por caja** (NRTC 4.3.3). | [GEN] |
| C4 | **No se mezclan dominios en una toma.** Cada puesto de sala de control: 1 toma doble IT (PC + teléfono) + 1 toma doble OT. Puestos: 4 por edificio; los equipos de operación no se suministran (solo tomas). | [GEN] / [CE4] cantidades |
| C5 | Previsión de **4 tomas dobles de mantenimiento por sótano**. | [CE4] |
| C6 | Enlace permanente ≤ 90 m; canal ≤ 100 m. | [GEN] |
| C7 | **Reserva del 30 % en paneles** de R01/R02: posiciones = enlaces × 1,30 → paneles de 24 p. (CE4 IT: 44 × 1,3 = 57,2 → 3 paneles; OT: 8 × 1,3 = 10,4 → 1 panel OT de 24 independiente). La reserva del 30 % **no se impone a AM-01**. Las reservas pasivas no generan puertos de switch. | [GEN-AJ] |
| C8 | Cámaras, UCA y centrales se cuentan en SCSF y no se suman a las tomas de usuario. | [GEN] |

---

## 8. Locales, racks y alimentación

| # | Criterio | Aplic. |
|---|---|---|
| L1 | Edificios técnicos = **centros de cableado secundarios (CCS)** (conformidad Dirección TIC): pasillos ≥ 1,20 m (1,60 m acceso), altura útil 2,80 m, forjado ≥ 500 kg/m², **19–23 °C y ≤ 5 °C/h**, climatización autónoma con rearme. | [GEN] |
| L2 | Racks R01/R02: **42U, 800×800**, puerta de cristal con cerradura, laterales y trasera desmontables; **2 regletas de energía ininterrumpida + 1 normal** (NRTC); referencia 3 kVA por armario. | [GEN] |
| L3 | Continuidad de R01/R02 desde el **SAI centralizado del edificio** (cuadros CSRMS y CSSEG), **20 min** de autonomía (cubre arranque de grupos 8–10 s); racks sin SAI propio. AM-01 con SAI propio. Intrusión, UCA y megafonía con sus baterías propias. | [GEN] |
| L4 | Balance: consumos tipo, rendimiento PoE 0,9, FP 0,9, **margen 20 %**; separar W y VA; no tomar 0,6 como constante; la potencia PoE entregada se disipa en campo y se descuenta del calor del local. Valores tipo: switch 48p 60 W, 24p 35 W, NVR 12 discos 400 W, central de intrusión 33 W, teléfono 6 W. | [GEN-AJ] |
| L5 | Entradas a locales de comunicaciones: **2 entradas dedicadas ≥ 600 × 100 mm** (NRTC 4.1.8). | [GEN] |
| L6 | Puertas de locales RMS con lector y salida libre interior. | [GEN] |
| L7 | Ocupación de R02 con megafonía incluida (CE4: 34/42U, 19 % libre; SG: 28/42U). | [CE4] |

---

## 9. Canalizaciones

| # | Criterio | Aplic. |
|---|---|---|
| K1 | **Bandeja de datos: metálica perforada de acero galvanizado 200 × 60 mm**, soporte común IT/OT/SCSF con **separadores y grupos identificados por dominio**; fibras de cada dominio separadas. Una sola solución, sin condicionales (decisión 26/11). | [GEN] |
| K2 | **Ocupación ≤ 60 % de la sección útil en todas las bandejas** (anejo y pliego). | [GEN] |
| K3 | Cálculo por tramo: **A_ocupada = Σ nᵢ·π·dᵢ²/4** frente a la sección útil (200 × 60 = 12.000 mm²). Diámetros de cálculo: **Cat 6A 7,5 mm (44,2 mm²), comprobado a 8,0 mm (50,3 mm²)**; cable 24 FO 10 mm (78,5 mm²). Incluye segundas bocas. No se calcula dividiendo cables entre puertos. CE4: tramo común más cargado 42,8 % (48,1 % con 8 mm). | [GEN-AJ] |
| K4 | **Bandeja de control independiente**, metálica perforada **100 × 400** (100 × 600 en el tramo final de llegada a cuadros de SG), adosada y separada de la de datos, para mangueras de E/S y buses de telemedida; las comunicaciones no comparten soporte con 0,6/1 kV. | [GEN-AJ] |
| K5 | **Bandeja de megafonía dedicada 100 × 60 con sistema E90 acreditado** (bandeja + soportes + anclajes); cable **PH120 2 × 1,5 mm²**; tubo 25 mm a cada difusor. **PH120 y E90 no son intercambiables.** | [GEN] |
| K6 | **Separaciones NRTC v6.1 4.2.1.3**: ≥ 40 cm a BT y ≥ 70 cm a MT en paralelo; 20 cm en cruces a distinto nivel (a 90°); 16 cm a luminarias. Comprobar también UNE-EN 50174-2. Una bandeja abierta no es jaula de Faraday. | [GEN] |
| K7 | **Pasamuros cortafuegos**: modular, ensayado, **uno por bandeja y por paso** (datos, control y megafonía separados), **solo en límites de sector** del proyecto, no en cada tabique. Sin distinguir rectangular/circular. Paso de forjado = sellado diferenciado, no otro pasamuros. | [GEN] |
| K8 | Bajadas a sótano por **patinillos contiguos a escaleras**, sin bandeja abierta dentro del recinto de escalera protegida (DB-SI Anejo A y SI 1-3). | [GEN] |
| K9 | Exterior: tubo y envolventes para ambiente, impacto y corrosión; racores y cajas **IP66**; canalización propia (no los tubos de alumbrado). Transición arqueta–báculo con protección mecánica y entrada estanca. | [GEN] |
| K10 | Pendiente revisar en CE4: precio heredado del kit de pasamuros (2.160 €, sin fuente). Contrastar antes de reutilizar. | [CE4] |

---

## 10. Fibra óptica entre edificios

| # | Criterio | Aplic. |
|---|---|---|
| F1 | Cable **monomodo OS2 / G.652.D, 24 FO**, dieléctrico antirroedor (evita transferir potencial entre edificios con AT), cubierta Cca-s1b,d1,a1 apta también en exterior (o transición documentada; no prolongar cable solo Eca por interior). Rango 1.280–1.625 nm. | [GEN] |
| F2 | Fusión con pigtails, **LC/UPC**; latiguillos monomodo OS2 (no OM3). Grupos y repartidores separados por dominio en ambos extremos. Asignación de fibras: Dirección TIC. Se fusionan y certifican también las reservas. | [GEN] |
| F3 | **Balance óptico: A = L·α + 2 × 0,5 dB (conectores) + 4 × 0,1 dB (empalmes)**, α = 0,4 dB/km (1.310) / 0,3 dB/km (1.550). **Límite NRTC 2,5 dB extremo a extremo** → ~2,75 km sin empalmes adicionales. Con 1000BASE-LX/10GBASE-LR (≥ 6 dB) margen > 3,5 dB. | [GEN] |
| F4 | Certificación **OTDR bidireccional + pérdida de inserción a 1.310/1.550 nm** de todas las fibras. | [GEN] |
| F5 | Un anillo por el mismo corredor **no aporta diversidad física**; fibras libres en la misma manguera no son ruta redundante. Si la Dirección TIC exige diversidad, canalización diferenciada. | [GEN] |
| F6 | Enlace IT y OT con el CPD del Procesador T4 por FO monomodo desde R01, fibras IT y OT independientes; trazado y entrega con Dirección TIC. | [CE4] (posible punto común con PTT4) |

---

## 11. Megafonía de evacuación (alarma por voz)

| # | Criterio | Aplic. |
|---|---|---|
| M1 | Equipo de control y amplificación **UNE-EN 54-16** por edificio, **dentro del R02** sin rack propio (19U con baterías), alimentado por **circuito 230 Vca propio fuera del SAI** (su continuidad son sus baterías). Fuente **UNE-EN 54-4**. | [GEN-AJ] |
| M2 | Difusores **30 W UNE-EN 54-24**: **altavoces de techo empotrados en zonas con falso techo** y proyectores de pared en el resto. Potencia de toma por cálculo acústico, no por placa. | [GEN] |
| M3 | Líneas de **100 V**; **reserva del 20 % sobre carga conectada**; **P_canal ≥ 1,25 × P_zona** (20 % reserva + 5 % pérdidas); un canal por zona + **amplificador de reserva ≥ mayor canal**. | [GEN] |
| M4 | Zonas según sectorización y estrategia de evacuación (no copiar de otro edificio); **líneas A/B intercaladas** en recorridos de evacuación y donde la caída de tensión lo exija. | [GEN] |
| M5 | **Caída de tensión**: R = 2·L·ρ/S (ρ = 0,0175), Z = 100²/P, carga repartida (R/2); criterio **pérdida ≤ 10 % (≈ 0,5 dB)**. Si se supera: 2 × 2,5 mm² o dividir línea / A/B. | [GEN] |
| M6 | **Baterías (24 V): C ≥ 1,25 × (Ireposo × 24 h + Ialarma × 0,5 h / 0,6)**; hipótesis 24 h reposo + 30 min alarma; 0,6 = capacidad útil en descarga de 30 min frente a C20 (VRLA). Ireposo: unidad 0,8 A + 0,25 A por canal supervisado. Ialarma: carga total / 0,8 + unidad. CE4 (1.050 W): ≥ 120 Ah; SG (780 W): ≥ 110 Ah. | [GEN-AJ] |
| M7 | Activación PCI por **interfaz cableada supervisada**, independiente de BMS/NVR/Ethernet. Gestión IP en SCSF o dominio asignado por la Dirección TIC. | [GEN] |
| M8 | Objetivo **STI ≥ 0,50**, verificado por estudio y prueba (subir potencia no resuelve la inteligibilidad). Diseño y puesta en marcha según UNE 23007-32:2020. | [GEN] |

---

## 12. BMS y control eléctrico (criterios reutilizables)

| # | Criterio | Aplic. |
|---|---|---|
| B1 | PLC industriales con **CPU redundante Hot Standby**, E/S en **estaciones remotas (RIO)** en anillo. **Una sola pareja HSBY por edificio con las dos CPU en cuadros (y salas) distintos**: la caída, incendio o intervención en un armario no deja sin CPU. Enlace HSBY y tramos RIO entre cuadros por **FO monomodo (2 cables de 8 FO por recorridos distintos)**. | [GEN] |
| B2 | **Controladores de servicios (climatización, fontanería, PCI, alumbrado) independientes del eléctrico y sin redundancia**: reparto en dos cuadros, regulación propia de los equipos, único propietario de mando y zonificación IEC 62443-3-2. BACnet/IP y Modbus TCP. | [GEN] |
| B3 | **Relés comunicables: enlace Ethernet individual** a puerto de switch OT (estrella); RS-485 nunca a switch (pasarela individual). Modbus TCP de referencia; IEC 61850 solo si se valida. | [GEN] |
| B4 | **Alimentación de cuadros de control a 230 Vca** desde la red del edificio, preferentemente asegurada por SAI. Cada cuadro CC recibe **2 circuitos independientes → 2 fuentes 230/24 Vcc en redundancia con módulo de desacoplo**, cada una capaz del total (20 A); CSV 1 circuito con batería. **No se pide 48 Vcc al rectificador**: si hace falta otra tensión, fuente en el propio cuadro. | [GEN] |
| B5 | Cuadros CC eléctricos **de suelo sobre zócalo de 200 mm** (mangueras por suelo; bornes ≥ 0,2 m sobre la base según UNE-EN 61439-1; radio de curvatura), pasillo frontal ≥ 1 m; servicios y cuadros pequeños murales 1000 × 1200 × 300. | [GEN] / [CE4] medidas |
| B6 | **Reserva ≥ 20 %** instalada libre en tarjetas, E/S, memoria y espacio, tras el inventario final y las ampliaciones previstas: **capacidad mínima = demanda final / 0,80**, redondeada al módulo superior. | [GEN] |
| B7 | Tarjetas solo por **señales cableadas**; las comunicadas cuentan como objetos/conexiones. Un relé de interposición por SD. ED rápidas con sello de tiempo **1 ms**, sincronización por NTP/IRIG-B/PTP (≤ 1 ms entre cuadros). | [GEN] |
| B8 | MT al **telecontrol eléctrico de Aena**; BT, PCI y servicios al **BMS corporativo**; único propietario de mando por señal. | [GEN] |
| B9 | En PCD basta resumen de señales por familia + catálogo como apéndice; TAG, direccionamiento y matriz de decisiones en ingeniería de detalle. | [GEN] |
| B10 | Sin terminal de ingeniería en el suministro: se entrega la licencia de ingeniería a Aena (equipo Windows 11 Pro/Enterprise de la Dirección TIC). | [GEN] |
| B11 | Presupuesto del equipamiento de control: **partida alzada basada en el proyecto de referencia (CE3) actualizada**, sin línea aparte de inflación. | [CE4] (criterio de jefatura; confirmar para PTT4) |

---

## 13. Pruebas de recepción (resumen reutilizable) [GEN]

- **Cobre:** 100 % clase EA, ambas bocas, informe punto a punto.
- **FO:** OTDR bidireccional + IL 1.310/1.550 nm, todas las fibras incluidas reservas.
- **Segregación:** con la Dirección TIC, correspondencia física de dominios, puertos, flujos y ausencia de rutas no previstas.
- **CCTV:** acta por cámara con OR, plantilla, imagen grabada día/noche, densidad real; grabación simultánea al caudal de cálculo, RAID, exportación.
- **Accesos:** todas las puertas, salida mecánica libre, REX sin puerta forzada, liberación por PCI por cada módulo y línea, cilindros.
- **Intrusión:** uno a uno detectores, contactos, sabotaje, transmisión, autonomía de fuentes, pérdida de VMS sin anular alarma.
- **Megafonía:** SPL, ruido, STI por zonas, conmutación a reserva, baterías.
- **Control:** FAT/SAT de todas las señales, conmutación HSBY con pérdida total de alimentación de un cuadro.

---

## 14. Lista de comprobación para arrancar PTT4

1. Confirmar con Aena las **ediciones vigentes** de NRTC, NTSCI y, sobre todo, **NTSCSF** (no estaba en la carpeta de normativa de CE4).
2. Aplicar desde el inicio los **tres dominios físicos IT/OT/SCSF** y la regla de no fijar VLAN/IP/fibras (Dirección TIC).
3. Redactar el **OR por emplazamiento** y asignar densidades (80/125/250/500 px/m) antes de contar cámaras.
4. Revisar en planos si hay **campos > 80°** (→ dos cámaras por posición) y **puntos > 90 m** (→ armario de campo SCSF con SAI).
5. Comprobar si existen **aseos accesibles** (única causa de interfonía obligatoria).
6. Recalcular con los datos de PTT4: NVR (caudal, TB, canales, licencias), PoE, paneles (+30 %), ocupación de bandejas (≤ 60 %), autonomías de UCA, intrusión, megafonía y AM-01.
7. Aplicar las **reglas de redacción** del apartado 0 (sin marcas, genéricos, sin [PENDIENTE], siglas).
8. Electrónica de red dentro del capítulo de voz y datos de cada edificio.
9. Revisar precios heredados sin fuente (p. ej. pasamuros) antes de reutilizarlos.
