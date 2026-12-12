import io
R="C:/Proyecto Metodologia de estudio/datos/"
def ed(n,a,b):
    s=io.open(R+n,encoding="utf-8",newline="").read(); assert s.count(a)==1,(n,s.count(a)); io.open(R+n,"w",encoding="utf-8",newline="").write(s.replace(a,b))
ed("agenda/plan-diciembre.md","lo arma Claude con preguntas no vistas desde `2026-12-12-prediccion-final-pep-1-mundaca-v3.pdf` (la PEP armada está en su §9 y la pauta en §11; 4 comentes × 5 + 2 desarrollos × 10 + matemático 20 = 60 pts).",
 "`material/microeconomia-ii/2026-12-12-simulacro-pep-1-mundaca.pdf` (formato del simulacro del C2, árbol de titular, con reservas; 4 comentes × 5 + 2 análisis × 10 + matemático 20 = 60 pts, 80 min; pauta: `2026-12-12-simulacro-pep-1-PAUTA.pdf`). **No verlo antes del mar 15.** Segundo ensayo, si sobra tiempo: versión B en §9 de la predicción v3.")
ed("agenda/calendario.md","prediccion-final-pep-1-mundaca-v3.pdf` (v3; reemplaza la del 9-11)","prediccion-final-pep-1-mundaca-v3.pdf` (v3; reemplaza la del 9-11) y ensayo con reservas `2026-12-12-simulacro-pep-1-mundaca.pdf`")
ed("programas/microeconomia-ii-protocolo-chat.md","No abras ni muestres la §11 (pauta) antes del ensayo del mar 15.","No abras ni muestres la §11 (pauta) antes del ensayo del mar 15. **Ensayo del mar 15: `2026-12-12-simulacro-pep-1-mundaca.pdf`** (árbol de titular por criterio del estudiante, con reservas RC/RA/RM; pauta `2026-12-12-simulacro-pep-1-PAUTA.pdf`): no mostrar ni usar sus preguntas en las sesiones μ.")
print("ok")
