#!/usr/bin/env bash
# Regenera todos los entregables desde las entradas del repositorio (ayeus/, teleco/).
# Salidas en datos/salida/. Los .docx y las figuras no se versionan (.gitignore).
set -euo pipefail
cd "$(dirname "$0")/.."
S=datos/salida
python3 scripts/sci/figs.py   "$S/fig_sci"
python3 scripts/com/figcom.py "$S/fig_com"
python3 scripts/sci/build_anejo.py
python3 scripts/com/build_com.py
python3 scripts/listado/build_listado.py
python3 scripts/dim/build_dim.py
python3 scripts/dim/build_inventario.py
python3 scripts/dim/build_cables.py
python3 scripts/dim/plano_bandejas.py
python3 scripts/dim/plano_puertas.py
python3 scripts/dim/plano_camaras_exteriores.py
python3 scripts/dim/plano_volumetricos.py
python3 scripts/dim/plano_seguridad_conjunto.py
python3 scripts/dim/plano_megafonia.py
python3 scripts/bim/build_comentarios_bim.py
echo "Entregables regenerados en $S/"
