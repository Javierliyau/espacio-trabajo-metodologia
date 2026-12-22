"""Anota v2.0 como retador estructural con las funciones del propio motor. Uso: anotar_v2.py <carpeta scripts>"""
import sys; sys.path.insert(0, sys.argv[1]); sys.dont_write_bytecode = True
import motor as M
from datetime import datetime
M.cargar_version("2.0"); st = M.estado_campeon(); cola = []
M.anotar_retador(st, cola, "2.0", "estructural (fase 9): prueba homologa, prior por posicion y materia ya evaluada", f"{datetime.now():%Y-%m-%d %H:%M}")
M.guardar_estado(st); print([r["version"] + " " + r["estado"] for r in st["retadores"]])
