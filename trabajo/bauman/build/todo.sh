cd "C:/Espacio de trabajo Metodologia de estudio/trabajo/bauman"
S="C:/Users/javie/AppData/Local/Claude-Data/claude_pzs8sxrjxfjjc/local-agent-mode-sessions/skills-plugin/19de2ef0-d8e7-458d-ae57-3aed53ddb971/78d78ae7-0adc-495d-aba0-1f3041420e74/skills/pptx"
PY="C:/Users/javie/AppData/Local/Python/pythoncore-3.14-64/python.exe"
export PYTHONUTF8=1
"$PY" build/hacer.py "$S" orig/original.pptx Consumismo_Bauman_FINAL.pptx || exit 1
"$PY" "$S/scripts/office/validate.py" Consumismo_Bauman_FINAL.pptx --original orig/original.pptx
powershell -NoProfile -ExecutionPolicy Bypass -File build/render.ps1
rm -f build/p-*.png
pdftoppm -r 62 -png Consumismo_Bauman_FINAL.pdf build/p
"$PY" build/grid.py
