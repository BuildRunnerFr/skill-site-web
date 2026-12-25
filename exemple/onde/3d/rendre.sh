#!/bin/zsh
cd "${0:h}"; r(){ /Applications/Blender.app/Contents/MacOS/Blender -b -P site.py -- --resume "$@" 2>&1 | grep -E --line-buffered "IMAGE|rror:|Traceback" >> rendu.log; }
r --set finitions --spp 64 --out images/finitions; r --set matieres --spp 64 --out images/matieres; r --set eclate --spp 40 --out images/eclate
r --set bruit --spp 24 --out images/bruit; r --set calme --spp 24 --out images/calme
r --set bruit --format haut --spp 24 --out images/bruit-haut; r --set calme --format haut --spp 24 --out images/calme-haut; echo FINI >> rendu.log
