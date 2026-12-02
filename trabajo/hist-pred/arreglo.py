import re, sys
f = sys.argv[1]
s = open(f, encoding="utf-8").read()
BS = "\\"
for cmd in ("to", "times", "geq"):
    s = s.replace(BS + BS + cmd + "$", "$" + BS + cmd + "$")
lines = s.split("\n")
for i, l in enumerate(lines):
    if l.endswith(BS) and not l.endswith(BS + BS):
        lines[i] = l + BS
s = "\n".join(lines)
open(f, "w", encoding="utf-8").write(s)
print("restantes:", len(re.findall(r"\\\\(?:to|times|geq)\$", s)))
