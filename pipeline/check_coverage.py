#!/usr/bin/env python3
"""Step 70a: check the build's own test coverage against the quality target.

The target is `quality.line_coverage_min` (percent) in the component's build.yaml, or in project.yaml as
default. Reads every JaCoCo CSV under <run>/build/work (target/site/jacoco/jacoco.csv) and writes
<run>/report/coverage.md with the line coverage per module and per package.

Exit 0: met, or no target set. Exit 5: below the target, or no JaCoCo report although a target is set.
The orchestrator goes on after exit 5, but the run is not accepted.

Why: off-boarding run 6 passed 306 of 306 scenarios with 33.6 % own line coverage against the 80 % of Q106;
the code writer listed it as a deviation and nothing stopped the run.

Run: ./factory check-coverage <component> <run-folder>
"""
import csv
import sys
from collections import defaultdict
from pathlib import Path

import yaml

from project import CFG, component_dir  # noqa: E402


def target(comp):
    prof = yaml.safe_load((component_dir(comp) / "build.yaml").read_text(encoding="utf-8")) or {}
    q = prof.get("quality") or CFG.get("quality") or {}
    return q.get("line_coverage_min")


def read(csv_path):
    per_pkg = defaultdict(lambda: [0, 0])  # covered, missed
    with open(csv_path, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            p = per_pkg[row["PACKAGE"]]
            p[0] += int(row["LINE_COVERED"])
            p[1] += int(row["LINE_MISSED"])
    return per_pkg


def pct(c, m):
    return 100.0 * c / (c + m) if c + m else 0.0


def main():
    comp, run = sys.argv[1], Path(sys.argv[2])
    want = target(comp)
    out = run / "report"
    out.mkdir(parents=True, exist_ok=True)
    lines = ["# Own test coverage", ""]
    if want is None:
        lines.append("No `quality.line_coverage_min` in build.yaml or project.yaml: not checked.")
        (out / "coverage.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
        print("no quality.line_coverage_min: not checked")
        return 0
    reports = sorted((run / "build/work").glob("**/target/site/jacoco/jacoco.csv"))
    if not reports:
        lines.append(f"Target {want} % line coverage, but no JaCoCo report under build/work. Not met.")
        (out / "coverage.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(f"COVERAGE BLOCKED: no JaCoCo report (target {want} %)")
        return 5
    tc = tm = 0
    lines += [f"Target: {want} % line coverage (build.yaml quality.line_coverage_min).", ""]
    for rep in reports:
        module = rep.relative_to(run / "build/work").parts[0]
        pk = read(rep)
        c = sum(v[0] for v in pk.values())
        m = sum(v[1] for v in pk.values())
        tc, tm = tc + c, tm + m
        lines += [f"## {module}: {pct(c, m):.1f} %", "", "| package | lines | coverage |", "|---|---|---|"]
        for name, (pc, pm) in sorted(pk.items(), key=lambda kv: pct(*kv[1])):
            lines.append(f"| {name} | {pc + pm} | {pct(pc, pm):.1f} % |")
        lines.append("")
    total = pct(tc, tm)
    verdict = "met" if total >= want else "NOT MET"
    lines.insert(2, f"**Overall: {total:.1f} % of {tc + tm} lines, target {want} %: {verdict}.**\n")
    (out / "coverage.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    if total < want:
        print(f"COVERAGE BLOCKED: own line coverage {total:.1f} % below the target {want} %")
        return 5
    print(f"own line coverage {total:.1f} % (target {want} %)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
