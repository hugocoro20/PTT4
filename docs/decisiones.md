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
