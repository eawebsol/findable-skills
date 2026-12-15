"""Checks every skill folder: name matches folder, description length, size, and that relative links resolve."""
import pathlib, re, sys
root = pathlib.Path(__file__).resolve().parent.parent / "skills"
bad = 0
for d in sorted(p for p in root.iterdir() if p.is_dir()):
    md = d / "SKILL.md"; t = md.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n", t, re.S)
    fm = dict(re.findall(r"^(\w+):\s*(.*)$", m.group(1), re.M)) if m else {}
    errs = []
    if fm.get("name") != d.name: errs.append("name != folder")
    desc = fm.get("description", "")
    if not (40 < len(desc) <= 1024): errs.append(f"description length {len(desc)}")
    if t.count("\n") > 500: errs.append("over 500 lines")
    for ref in set(re.findall(r"`((?:\.\./|references/|scripts/|templates/|examples/)[^`\s]+?)`", t)):
        ref = ref.split(" ")[0]
        if "<" in ref or "*" in ref or ref.endswith("/"):
            continue
        if not (d / ref).resolve().exists(): errs.append(f"missing {ref}")
    print(("FAIL " if errs else "ok   ") + d.name, errs or "")
    bad += bool(errs)
sys.exit(bad)
