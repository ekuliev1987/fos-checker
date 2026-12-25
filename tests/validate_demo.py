"""Reference smoke test (standard library only); not an OpenCode run."""
from pathlib import Path
import csv, json, re
from collections import Counter
ROOT = Path(__file__).resolve().parents[1]
SKILLS = list((ROOT / ".opencode/skills").glob("*/SKILL.md"))
assert len(SKILLS) == 8
for p in SKILLS:
    front = p.read_text(encoding="utf-8").split("---")[1]
    assert re.search(r"^name: " + p.parent.name + "$", front, re.M)
agent = (ROOT / ".opencode/agents/fos-checker.md").read_text(encoding="utf-8")
assert "mode: primary" in agent and all(p.parent.name in agent for p in SKILLS)
assert json.loads((ROOT / "opencode.jsonc").read_text())["default_agent"] == "fos-checker"
rows = list(csv.DictReader((ROOT / "examples/demo-run/manifest.csv").open(encoding="utf-8")))
assert len(rows) == len(list((ROOT / "input").rglob("*.md"))) == 6
counter = Counter()
for r in rows:
    raw = (ROOT / r["source"]).read_text(encoding="utf-8")
    if r["assignment"] != "PR-01":
        status = "НЕ ПРОВЕРЕНО"
    else:
        sections = re.split(r"^## (.+)$", raw, flags=re.M)
        content = dict(zip(sections[1::2], sections[2::2]))
        okay = (Path(r["source"]).name == "practice-01.md"
                and f"Задание: PR-01" in raw
                and f"Группа: {r['group']}" in raw
                and f"ID: {r['id']}" in raw
                and all(content.get(k, "").strip() for k in ["Цель", "Архитектура", "Вывод", "Артефакт"]))
        status = "OK" if okay else "НУЖНА ДОРАБОТКА"
    assert status == r["expected_status"], r
    report = ROOT / "examples/demo-run" / r["group"] / r["id"] / (r["assignment"] + ".md")
    assert f"Итог: **{status}**" in report.read_text(encoding="utf-8")
    counter[(r["group"],status)] += 1
totals = Counter()
for (g,s), n in counter.items(): totals[s] += n
assert totals == {"OK":3, "НУЖНА ДОРАБОТКА":2, "НЕ ПРОВЕРЕНО":1}
summary = list(csv.DictReader((ROOT / "examples/demo-run/summary.csv").open(encoding="utf-8")))
for rr in summary:
    counts = totals if rr["group"] == "ИТОГО" else {s:counter[(rr["group"],s)] for s in totals}
    assert int(rr["total"]) == sum(counts.values())
    assert all(int(rr[s]) == counts[s] for s in counts)
print("PASS: 8 skills, 6 fixtures, 6 reports, group totals 3/2/1. Reference tests only.")
