# Registro de decisiones de diseño · PTT4

| Fecha | Ámbito | Decisión | Motivo / origen |
|---|---|---|---|
| 27/11/2026 | SCI | SCI único para edificio y producción, como en PTT4S; se mantiene el BMS existente del edificio. | Referencia PTT4S; respuesta SAF-016 de Producción compatible. |
| 27/11/2026 | SCI | La integración del CT en SIGIDEL va en una única partida (ud) descompuesta. | Indicación de la jefatura. |
| 01/12/2026 | General | Los criterios de dimensionado de CE4 (`docs/criterios/`) son la base para cerrar COM/SEG/MEG/SCI. | Solución validada en CE4. |
| 01/12/2026 | COM | Racks R01 (IT + OT separados) y R02 (solo SCSF + NVR + intrusión + megafonía), ambos 42U 800×800. Sustituye a los dos armarios 800×1200 del anejo v1, donde OT iba con SCSF. | Criterio CE4 N3. Aceptado por el usuario el 01/12. |
| 01/12/2026 | CCTV | Grabación en NVR local en R02 (RAID 6 + hot spare, útil ≥ 1,35 × vídeo), en lugar de cabinas de la Dirección TIC. | Criterio CE4 3.4. Aceptado el 01/12. |
| 01/12/2026 | COM | La electrónica de red (switches R01/R02/AM-01 y transceptores) la suministra y presupuesta el proyecto, en el capítulo de voz y datos. | Criterio CE4 N7. Aceptado el 01/12. |
| 01/12/2026 | Accesos | Cerradura electromecánica con REX integrado y salida mecánica libre (UNE-EN 179/1125). Sin electroimanes ni pulsadores de salida. | Criterio CE4 A2/A3. Aceptado el 01/12. |
| 01/12/2026 | Accesos | Tipologías A (lector + UCA), B (cilindro electrónico compatible con la llave electrónica en explotación), C (mecánica + contacto de intrusión) y D (mecánica). Estación de carga de llaves por edificio. | CE4 A4/A5; coincide con los comentarios DTP PL-INS-COM-001/004 y EBT-008. |
| 01/12/2026 | CCTV | Las cámaras del recinto de aerotermia van a un armario de campo AM-01 (12U, SAI propio de 750 VA) enlazado por fibra con R02. | Criterio CE4 N5 (puntos a más de 90 m). |
| 01/12/2026 | COM | Bandeja de datos única 200×60 con separadores por dominio (≤ 60 %), bandeja de control 100×400 independiente y megafonía en 100×60 E90 con PH120. Entradas al cuarto de 600×100. | Criterios CE4 K1–K5 y L5. |
| 01/12/2026 | Megafonía | Difusores de 30 W UNE-EN 54-24 en líneas de 100 V; canal ≥ 1,25 × zona; amplificador de reserva; baterías por cálculo. | Criterio CE4 M2–M6. |
| 01/12/2026 | COM | Se mantienen ONVIF perfil S y la integración en Security Desk porque el comentario COM-004 de Aena los pide literalmente. | Prevalencia: comentario literal de Aena > CE4. |
| 01/12/2026 | Alcance | Solo se actúa en lo nuevo o modificado. P00: sala de bombas y su sótano, sala de racks, CT, CGBT y sala de alta temperatura. La zona tachada (M–P / 29–38) no se considera. Planos en `planos/alcance/`. | Indicación del usuario (01/12). |
| 01/12/2026 | Alcance | En sala de bombas, CT, CGBT y alta temperatura se proyectan todos los sistemas: CCTV, control de accesos, intrusión, megafonía de evacuación, tomas y bandejas. La sala de racks entra en el alcance. | Indicación del usuario (01/12). |
| 01/12/2026 | Accesos | La sala de bombas se plantea nueva, sin partir de la solución del PCP. Las puertas de galería del sótano llevan cilindro electrónico compatible con la llave electrónica en explotación (tipo B) y cámara interior enfrentada, como en CE4. | Indicación del usuario; criterio CE4 A4. |
| 01/12/2026 | CCTV | Las cámaras exteriores del edificio de bombas se sustituyen: las del PCP miran hacia fuera y no cubren el perímetro. Se proyecta vigilancia perimetral del edificio de bombas y de la zona de alta temperatura. | Indicación del usuario (01/12). |
| 01/12/2026 | CCTV | El NVR local se instala en el rack de la sala de racks. | Indicación del usuario; confirma la decisión de NVR local del 01/12. |
| 01/12/2026 | SCI | **Sustituye a la decisión del 27/11 (SCI único edificio + producción).** El SCI nuevo integra solo los puntos de producción del Apéndice 8 (`datos/entrada/`). El edificio queda en el sistema de control existente (SAMPOL). Conviven los dos sistemas; la integración del nuevo en el existente va como partida alzada. | Indicación del usuario (01/12). |
