# PTT4 · Planta Térmica T4 (Barajas) · PCD Comunicaciones, Seguridad, Megafonía y SCI

Repositorio de trabajo de la disciplina de Telecomunicaciones / Sistemas de Control para el **Proyecto de Construcción (PCD) de PTT4**. Contiene la *fuente* de los entregables (scripts y textos), no los entregables Office/PDF, que se regeneran y se archivan en OneDrive/ACC.

## Alcance
- **Anejo 06.01 Comunicaciones** (COM): red IT/SCSF/OT, cableado estructurado, troncales FO, CCTV, control de accesos, anti-intrusión, megafonía.
- **Anejo SCI** (sistema de control integrado, edificio + producción) — fichero `...-BMS-GEN-0000-V00-ANEJOBMS`.
- **Listado de puntos** (edificio + producción) y partida descompuesta de integración del CT en SIGIDEL.
- Comentarios COM/SEG/SCI para BIM.

## Fuentes de criterio
| Fuente | Uso | Dónde |
|---|---|---|
| **PTT4S (PCD entregado)** | Referencia de *profundidad y solución*: estructura de anejos, nivel de cálculo, Modelo 2A (tres redes físicamente separadas IT/SCSF/OT), SCI único edificio + producción. | `docs/referencia-PTT4S/` + rutas en `docs/RUTAS.md` |
| **CE4 (Anejo 16)** | Criterios de *diseño y dimensionado*: racks, NVR local, densidad px/m, 1,296 TB/cámara, PoE +20 %, baterías, megafonía 100 V, bandejas. | `docs/criterios/CE4_CRITERIOS_DIMENSIONADO_PARA_PTT4.md` |
| PCP PTT4 V00 + comentarios DIC | Base de revisión y comentarios a responder. | `docs/RUTAS.md` (OneDrive / ACC) |

Prevalencia: comentario literal de Aena > criterio CE4 > solución PTT4S > PCP V00.

## Estructura
```
docs/
  criterios/            Criterios de dimensionado (CE4)
  referencia-PTT4S/     Contexto y cambios aplicados en PTT4S
  RUTAS.md              Dónde está todo lo que no se versiona
scripts/
  listado/build_listado.py   Genera PTT4_Listado_de_puntos.xlsx (plantilla PTT4S + Apéndice X)
  com/build_com.py           Genera el anejo COM .docx a partir del anejo base (+ helpers, figcom)
  sci/build_anejo.py         Genera el anejo SCI .docx (+ figs.py figuras, recount2.py recuento producción)
datos/
  entrada/              Ficheros de entrada ligeros (vacío: ver nota)
  salida/               Excel generados/de trabajo (listado, partida CT SIGIDEL, comentarios BIM)
ayeus/                  Selección de ACC (comentarios DIC, BEP, planos PCP COM, electricidad, ref. SAMPOL)
teleco/                 Selección de OneDrive Teleco (PCP PTT4, referencia PTT4S, referencia CE4)
```
`ayeus/` y `teleco/` son copias de solo lectura de los documentos de entrada; cada una tiene su README con el origen. No se editan aquí.

## Cómo regenerar
Requisitos: Python 3.10+, `pip install python-docx openpyxl pillow matplotlib`.
```bash
# Anejo COM: base .docx, salida .docx, carpeta de figuras
python scripts/com/build_com.py  <anejo_base.docx> <salida.docx> <dir_figuras>
# Anejo SCI
python scripts/sci/figs.py       # figuras
python scripts/sci/build_anejo.py <anejo_base.docx> <salida.docx> <dir_figuras>
# Listado de puntos
python scripts/listado/build_listado.py <salida.xlsx>
```
> **Nota:** algunos scripts tienen rutas absolutas del entorno donde se generaron (`/mnt/user-data/uploads/...`, `REF`/`SRC` en `build_listado.py`). Antes de ejecutarlos en local, apuntar esas constantes a la copia de OneDrive indicada en `docs/RUTAS.md`. Pendiente parametrizarlas.

## Flujo de trabajo con dos cuentas en paralelo
1. `main` = estado aceptado. No se trabaja directamente en `main`.
2. **Una rama por cuenta y tarea**, con prefijo de disciplina: `com/racks-ce4`, `sci/listado-produccion`, `bim/comentarios`…
3. Antes de empezar: `git pull origin main` y crear la rama. Al terminar: push y Pull Request a `main`; el otro revisa y fusiona.
4. Evitar que las dos cuentas editen el mismo script a la vez (COM y SCI son independientes, el listado es compartido: coordinar).
5. Los .docx/.pdf generados **no se suben** (salvo la documentación de entrada en `ayeus/` y `teleco/`) (`.gitignore`); se copian a `05 PCD\Trabajando comunicaciones` en OneDrive.
6. Las decisiones de diseño que cambien criterio se anotan en `docs/` en el mismo PR.

## Reglas de redacción de entregables
Sin marcas de revisión, sin nombrar otras disciplinas ni remitir a otros anejos, sin "pendiente", siglas desarrolladas; direccionamiento IP/VLAN y asignación de fibras las define la Dirección TIC de Aena. Red de control a la red OT del aeropuerto (no RMS).
