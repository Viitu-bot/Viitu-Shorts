#!/bin/bash
# Instala o Blender (módulo python) fora do projeto. Uso: bash cinema3d/preparar.sh → mostra o python a usar.
set -e
D="${CINEMA3D_VENV:-$HOME/.cache/cinema3d}"
[ -x "$D/bin/python" ] || uv venv -q --python 3.13 "$D"
"$D/bin/python" -c "import bpy, scipy" 2>/dev/null || uv pip install -q --python "$D/bin/python" bpy==5.2.6 scipy pillow
"$D/bin/python" -c "import bpy; print('Blender', bpy.app.version_string)"
echo "$D/bin/python"
