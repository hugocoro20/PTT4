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
  dimensionado/         Estado de la solución y resultados del dimensionado
  pasos-siguientes.md   Traspaso: qué está hecho, bloqueos y pasos en orden
  RUTAS.md              Dónde está todo lo que no se versiona
scripts/
  listado/build_listado.py   Genera PTT4_Listado_de_puntos.xlsx (plantilla PTT4S + Apéndice X)
  com/build_com.py           Genera el anejo COM .docx a partir del anejo base (+ helpers, figcom)
  sci/build_anejo.py         Genera el anejo SCI .docx (+ figs.py figuras, recount2.py recuento producción)
  bim/build_comentarios_bim.py  Extrae los comentarios COM/SEG/SCI que afectan a BIM
  dim/build_dim.py           Genera el libro de dimensionado COM/SEG/MEG con criterios CE4 (fórmulas vivas)
datos/
  entrada/              Ficheros de entrada ligeros (vacío: ver nota)
  salida/               Excel generados/de trabajo (listado, partida CT SIGIDEL, comentarios BIM)
ayeus/                  Selección de ACC (comentarios DIC, BEP, planos PCP COM, electricidad, ref. SAMPOL)
teleco/                 Selección de OneDrive Teleco (PCP PTT4, referencia PTT4S, referencia CE4)
```
`ayeus/` y `teleco/` son copias de solo lectura de los documentos de entrada; cada una tiene su README con el origen. No se editan aquí.

## Cómo regenerar
Requisitos: Python 3.10+, `pip install python-docx openpyxl pillow matplotlib` (el entorno en la nube «PTT4» ya los instala).
```bash
scripts/regenerar.sh        # todo: figuras, anejos SCI y COM, listado, dimensionado y comentarios BIM
```
Los scripts leen sus entradas de `teleco/` y `ayeus/` y escriben en `datos/salida/`, sin depender de OneDrive ni de ACC. Cada uno acepta rutas por argumento para usar otra base:
```bash
python scripts/com/build_com.py      [anejo_base.docx] [salida.docx] [dir_figuras]
python scripts/sci/build_anejo.py    [anejo_base.docx] [salida.docx] [dir_figuras]
python scripts/listado/build_listado.py [salida.xlsx]
python scripts/dim/build_dim.py         [salida.xlsx]
python scripts/bim/build_comentarios_bim.py [salida.xlsx]
```
Bases por defecto: anejos COM y SCI de PTT4S (`teleco/PTT4S_referencia/`), listado PTT4S + Apéndice X del PCP (`teleco/`), maestro de comentarios e incidencias (`ayeus/01_comentarios/`). Si cambia un original en OneDrive/ACC, se vuelve a copiar a `teleco/` o `ayeus/`.

## Forma de trabajo (dos cuentas en paralelo)

> Esta sección es la referencia viva de cómo se trabaja en el repo. Cualquier cambio en la forma de trabajar se escribe aquí, en un commit propio.

### Reglas obligatorias para ambas cuentas
1. **Releer siempre antes de trabajar.** Al empezar cada sesión, y antes de cada cambio, hay que traer lo último y revisar qué ha cambiado:
   ```bash
   git fetch origin
   git log --oneline HEAD..origin/main   # qué ha subido la otra cuenta
   git pull --rebase origin main
   ```
   Si hay commits nuevos, se leen (`git show <commit>`) antes de seguir, sobre todo si tocan el mismo anejo, script o criterio.
2. **Hacer siempre commit de lo que se cambia.** Ningún cambio se queda solo en local o en OneDrive: cada avance (script, criterio, decisión, dato) se sube con un commit y un mensaje que diga *qué* y *por qué*.
   ```bash
   git add -A
   git commit -m "COM: racks 800x800 según criterio CE4 (comentario Aena 12)"
   git push
   ```
3. **Commits pequeños y frecuentes**, uno por tema. Mejor diez commits claros que uno con todo.
4. **Releer de nuevo antes de hacer push.** Si `git push` es rechazado, la otra cuenta ha subido algo: `git pull --rebase`, revisar y volver a subir. Nunca `git push --force` sobre `main`.

### Ramas
- `main` contiene el estado aceptado.
- Para trabajos de más de una sesión, se abre una rama por cuenta y tarea con prefijo de disciplina (`com/racks-ce4`, `sci/listado-produccion`, `bim/comentarios`…) y se fusiona a `main` mediante Pull Request. La otra cuenta lo revisa.
- Los cambios pequeños (README, notas, correcciones puntuales) pueden ir directos a `main`, siempre cumpliendo las reglas 1 y 4.
- Las dos cuentas no deben editar el mismo script a la vez. COM y SCI son independientes; el listado de puntos es compartido, así que hay que avisarse antes de tocarlo.

### Qué se sube y qué no
- Sí se suben: scripts, textos `.md`, criterios, decisiones y Excel de trabajo ligeros.
- No se suben los `.docx`/`.pdf` generados (ver `.gitignore`). Se regeneran con los scripts y se copian a `05 PCD\Trabajando comunicaciones` en OneDrive.
- `ayeus/` y `teleco/` son documentación de entrada de solo lectura. Si cambia el original, se vuelve a copiar.

### Decisiones de diseño
- Toda decisión que cambie un criterio se anota en `docs/decisiones.md` (fecha, decisión, motivo y origen: comentario de Aena, CE4, PTT4S…), en el mismo commit que la aplica.

### Registro de cambios en la forma de trabajo
| Fecha | Cambio |
|---|---|
| 01/12/2026 | Reglas iniciales: releer antes de trabajar, commit de todo cambio y ramas por tarea. |

## Reglas de redacción de entregables
Sin marcas de revisión, sin nombrar otras disciplinas ni remitir a otros anejos, sin "pendiente", siglas desarrolladas; direccionamiento IP/VLAN y asignación de fibras las define la Dirección TIC de Aena. Red de control a la red OT del aeropuerto (no RMS).
