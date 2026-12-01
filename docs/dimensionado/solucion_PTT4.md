# Solución y dimensionado COM / SEG / MEG · PTT4

Estado de trabajo del dimensionado de la solución que BIM tiene que modelar: CCTV, control de accesos, anti-intrusión, megafonía, tomas, racks, armarios y canalizaciones. Profundidad y tipo de solución: los de PTT4S. Criterios de diseño: los de CE4 (`docs/criterios/`). Decisiones adoptadas: `docs/decisiones.md`.

## Cómo se calcula
- `scripts/dim/build_dim.py` genera `datos/salida/PTT4_Dimensionado_SEG_COM_MEG_calculos.xlsx`.
- El libro trabaja con fórmulas. La hoja **Entradas** (celdas amarillas) contiene los recuentos y el resto de hojas se recalcula solo.
- Se regenera así: `python scripts/dim/build_dim.py datos/salida/PTT4_Dimensionado_SEG_COM_MEG_calculos.xlsx`.

## Resultados con los recuentos del anejo COM v1
Estos resultados son provisionales. Cambian cuando se cierre el inventario por puerta y emplazamiento.

| Sistema | Resultado |
|---|---|
| CCTV | 17 cámaras: 8 minidomos y 9 bullets, de las que 4 van a AM-01. 22,0 TB de vídeo, que exigen ≥ 29,7 TB útiles. Con discos de 8 TB: 5 de datos, 2 de paridad y 1 hot spare (8 discos, 36 TB útiles). Entrada ≥ 122 Mbit/s, 24 canales y 17 licencias. |
| Distancias por densidad (5 MP, 3–8,5 mm) | 80 px/m: 18,7–53,2 m. 125 px/m: 12,0–34,0 m. 250 px/m: 6,0–17,0 m. 500 px/m: 3,0–8,5 m. |
| Switch R02 SCSF | 19 puertos activos, con lo que basta un switch de 24 puertos y 4 SFP. PoE de 240 W. |
| Switch AM-01 | 8 puertos y 2 SFP. PoE de 74 W. |
| Switch R01 | IT de 24 puertos PoE+ y OT de 24 puertos con 4 SFP. |
| Paneles 24p | 1 IT, 1 OT y 1 SCSF, con un 30 % de reserva. |
| AM-01 | 93 W y 103 VA, el 14 % de un SAI de 750 VA. Autonomía de unos 55 min. |
| R02 | 879 W y 977 VA desde el SAI del edificio. La megafonía va fuera de SAI. |
| Control de accesos | 2 UCA de 4 puertas, 6 lectores OSDP, 6 cerraduras con REX, 9 contactos, 4 cilindros y 1 estación de carga. Batería de 12 V y 7 Ah, fuente de 3,5 A y tirada máxima de 68 m a la cerradura con 2×1 mm². |
| Intrusión | 23 zonas, 3 módulos de 8 entradas, batería ≥ 30,3 Ah y 1 fuente auxiliar de 18 Ah. |
| Megafonía | 564 W, 5 canales de ≥ 225 W más uno de reserva de 225 W. Batería ≥ 93 Ah a 24 V. |
| Bandejas 200×60 | Tramo común al 17 % (19 % a 8 mm). |
| Fibra | Troncal de 1,2 km a 1,88 dB y enlace a AM-01 a 1,50 dB, ambos ≤ 2,5 dB. |
| Alzados | R01 con 17U ocupadas y R02 con 36U de 42U. |

## Qué falta para cerrar la solución que modela BIM
1. **Inventario de locales y puertas** a partir de los PDF de arquitectura: EDIFANEXPLANT, EDIFEXISTPLANT, AEROTERPLANTALZADSECC y SECTOREVAC. Los planos de instalaciones de ACC tienen la retícula pero no el nombre de los locales, y los DWG (AutoCAD 2018) no se pueden leer en este entorno.
2. **Requisitos operativos por emplazamiento** y recuento de cámaras por densidad.
3. **Tipología de cada puerta** (A/B/C/D) y reparto de las UCA.
4. **Megafonía** por sectorización: zonas, número de difusores y cálculo acústico.
5. **Excel de elementos para BIM** (identificador, local, eje de retícula, cota, tipo y conexión) y planos marcados.
