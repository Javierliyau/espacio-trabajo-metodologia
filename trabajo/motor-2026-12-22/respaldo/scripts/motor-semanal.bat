@echo off
rem Tarea de Windows "BancoEvaluaciones - motor semanal" (domingo 20:00). Corre el ciclo solo si cambiaron los datos.
set PYTHONIOENCODING=utf-8
"C:\Users\javie\AppData\Local\Python\pythoncore-3.14-64\python.exe" "%~dp0banco.py" motor semanal >> "%USERPROFILE%\OneDrive\BancoEvaluaciones\motor-semanal.log" 2>&1
