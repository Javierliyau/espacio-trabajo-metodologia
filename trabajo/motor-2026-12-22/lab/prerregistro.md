# Prerregistro v2.0 (escrito 2026-12-22 ANTES de correrla contra el banco local)
Aviso: conozco los items locales y la medicion de v1.x; los valores vienen del corpus externo o de juicio, no de optimizar en lo local.
- evaluada: lam=0,05 (parcial, alcance incierto), lamf=0,35 (alcance conocido o final). Fuente: ajuste en 8 cursos externos.
- homologa: rho=0,35 mismo profesor, rho_otro=0,20, peso=2. Juicio (se revisa con corpus de repeticion).
- posicion_prior: s=0,10, piso=0,05, fracciones C1 .30 C2 .60 C3 .80 C4 .90 PEP1 .50 PEP2 .95. Juicio.
- kappa_min=8. Corpus pide >=40 (menos dispersion); se usa un valor prudente.
- practica w=0,50; beta clase 0,9 (corpus: reparto proporcional al tiempo). No afectan al historico.
Regla: v2.0 se adopta si el Brier medio baja, el cuad no sube, y baja el Brier en al menos 2 de los 3 ramos con n>=2.
Se informa cada pieza por separado (ablacion). Si una pieza empeora ambas metricas, se saca y se informa.
