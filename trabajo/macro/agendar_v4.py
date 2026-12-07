import sys
p = sys.argv[1]
raw = open(p, 'rb').read()
t = raw.decode('utf-8', errors='surrogateescape')
PDF = "`material/macroeconomia-ii/2026-12-07-prediccion-final-pep-1-v4.pdf`"
PAU = "`…-v4-PAUTA.pdf`"
L = t.split('\n')
cambios = 0

def rep_linea(prefijo, nueva):
    global cambios
    idx = [i for i, x in enumerate(L) if x.startswith(prefijo)]
    assert len(idx) == 1, (prefijo, idx)
    L[idx[0]] = nueva
    cambios += 1

def sub_en(prefijo, viejo, nuevo):
    global cambios
    idx = [i for i, x in enumerate(L) if x.startswith(prefijo)]
    assert len(idx) == 1, (prefijo, idx)
    assert viejo in L[idx[0]], (prefijo, viejo)
    L[idx[0]] = L[idx[0]].replace(viejo, nuevo, 1)
    cambios += 1

# mar 8: M-A + V4-a
sub_en("- [ ] **Macro · M-A**", "**Macro · M-A**", "**Macro · M-A + V4-a**")
sub_en("- [ ] **Macro · M-A + V4-a**", "+ comentes 4-5 con el mismo protocolo",
       "+ **P2 y P3 de la predicción v4** (los 2 comentes más probables: sube g y convergencia; 10 min c/u con reloj; " + PDF + " §3; reemplazan a los comentes 4-5) con el mismo protocolo")

# mié 9: M4 -> V4-b
rep_linea("- [ ] **Macro · M4** (35, venía del lun 7)",
          "- [ ] **Macro · V4-b** (35; reemplaza a M4, que sale porque la v4 lo cubre): **P1 (Solow con A) y P4 (Romer, g_A = λn/(1−φ)) de la predicción v4**, 12 min c/u con reloj y sin apuntes → tu puntaje con la rúbrica → " + PAU + " (10) (" + PDF + " §3)")
sub_en("- [ ] *C-E3*", "**Entra en lugar de M4** (→ dom 13)", "**Entra en lugar de V4-b** (→ dom 13)")

# sáb 12: M-C = V4-c, M-B con comentes de la guía
rep_linea("- [ ] **Macro · M-C** (35)",
          "- [ ] **Macro · M-C = V4-c** (35): **Romer completo a libro cerrado con la v4: P5** (CPO del bien final, monopolista p = r/α, K = Ax, wL + rK + Σπ = Y; 12 min) **+ R4** (P_A y s_R de equilibrio; 12 min) → pauta v4 (10) (" + PDF + " §3-4)")
sub_en("- [ ] **Macro · M-B**", "**8 V/F mezclados Solow/Romer/capital humano**",
       "**8 V/F mezclados Solow/Romer/capital humano** (los comentes 7, 16, 17, 14, 6, 1, 3 y 10 de la guía, que la v4 deja en núcleo y segunda línea)")

# dom 13: D-1 con reservas no vistas, M5 -> V4-d
sub_en("- [ ] **Macro D−1**", "**2 comentes no vistos cronometrados**",
       "**2 comentes no vistos cronometrados** (R2 y R5 c de la v4)")
sub_en("- [ ] **Macro D−1**", "+ la caja de ecuaciones de memoria",
       "+ la caja de ecuaciones de memoria (tarjeta final §7 de la v4)")
rep_linea("- [ ] **Macro · M5** (35, venía del mar 8)",
          "- [ ] **Macro · V4-d** (35; reemplaza a M5, que sale): **reservas de la v4 con más p**: R1 regla de oro (10) + R3 convergencia (10) + R6 alternativas (3) → pauta v4 (10). Si el mié 9 se usó C-E3, aquí va V4-b en vez de V4-d. **Lun 14 antes de la PEP:** solo la tarjeta §7 (5), nada nuevo")

out = '\n'.join(L).encode('utf-8', errors='surrogateescape')
open(p, 'wb').write(out)
print('cambios', cambios)
