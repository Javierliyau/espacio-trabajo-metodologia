@echo off
chcp 65001 >nul
title Banco de evaluaciones
set PY=C:\Users\javie\AppData\Local\Python\pythoncore-3.14-64\python.exe
set BANCO=C:\Users\javie\.claude\skills\banco-evaluaciones\scripts\banco.py
echo Procesando _Entrada y las carpetas "_Subir aqui" de cada ramo...
"%PY%" "%BANCO%" ingresar
echo.
"%PY%" "%BANCO%" estado
pause
