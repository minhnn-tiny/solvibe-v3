"""Check the anonymous aggregate snapshot and generate the repository chart."""
import json
from pathlib import Path

root = Path(__file__).resolve().parent
data = json.loads((root / "counts.json").read_text())
rows = data["repository"]
totals = data["totals"]
assert totals == [181, 167, 144]
for group in (rows, *[data[k].values() for k in ("cohort", "severity", "reference")]):
    assert all(a >= b >= c >= 0 for a, b, c in group)
    assert list(map(sum, zip(*group))) == totals
assert sum(data["audit_sources"]) == sum(data["requirement_status"].values()) == totals[0]
assert sum(data["main_gaps"].values()) + data["pilot_gaps"] == totals[1] - totals[2]
assert [sum(r[i] > 0 for r in rows) for i in range(3)] == [35, 34, 32]
g, w = data["generated"], data["workflow_by_controls"]
assert w == {"successful": [272, 4], "unresolved": [11, 1], "unattempted": [18, 0]}
assert sum(map(sum, w.values())) == g["candidates"] == 2 * sum(data["generated_findings"].values())
assert w["successful"][0] == g["qualified_checks"]
assert sum(w["successful"]) == g["projects_ok"]
assert g["projects_run"] == g["projects_ok"] + sum(w["unresolved"])
assert sum(c[0] for c in w.values()) == g["controls_ok"] + g["corrected_controls_ok"]
assert g["candidates"] // 2 + data["reuse"] == data["cohort"]["main"][1]
assert data["generated_findings"]["approved"] + data["reuse"] == data["cohort"]["main"][2]
for name, (n, r, s) in {"All": totals, **data["severity"]}.items():
    print(f"{name}: {r/n:.1%} requirements, {s/n:.1%} suites, {s/r:.1%} conditional")
print(f"Average within-repository retention: {sum(s/n for n, _, s in rows)/len(rows):.1%}")
bars = []
for i, (n, r, s) in enumerate(rows, 1):
    for low, high, color in ((0, s, "suite"), (s, r, "req"), (r, n, "other")):
        if low != high:
            bars.append(rf"\fill[{color}] ({i-.37:.2f},{low}) rectangle ({i+.37:.2f},{high});")
(root / "bars.tex").write_text("\n".join(bars) + "\n")
for key in ("cohort", "reference", "severity", "revisions", "pilot_observations",
            "requirement_status", "pilot_gaps", "main_gaps", "reuse", "generated",
            "generated_findings", "workflow_by_controls"):
    print(f"{key}: {data[key]}")
print("Repositories represented:", [sum(r[i] > 0 for r in rows) for i in range(3)])
print("Three largest repositories:", list(map(sum, zip(*rows[:3]))))
print("Largest audit source:", max(data["audit_sources"]))
print("Checks meeting both conditions:", f"{g['qualified_checks']/g['candidates']:.1%}")
print("Attempted pairs:", g["projects_run"] // 2)
print("Met controls with an attempt:", w["successful"][0] + w["unresolved"][0])
intake = data['retrospective_intake']
assert len(intake['files_per_finding']) == intake['roster'] == data['cohort']['pilot'][0]
assert sum(intake['files_per_finding']) == intake['files'] == 42
assert sum(bool(n) for n in intake['files_per_finding']) == intake['with_files'] == 4
assert intake['graded'] == intake['eligible'] == intake['empty'] == 0
assert intake['failure_rate'] is None
assert data['pending_review'] == {'main': 0, 'pilot': 0}
print("Retrospective coverage:", intake)

assert data["cutoff"] == "2026-12-31"
assert data["assigned_by_track"] == [1176, 0, 0, 0, 0]
assert data["cohort"] == {"main": [171, 157, 134], "pilot": [10, 10, 10]}
assert data["pilot_observations"] == [49, 49]
assert data["pilot_controls"] == {"allowed": 30, "incorrect": 95}
assert data["main_gaps"] == {"project check pending": 9, "project check unresolved": 6,
                             "selection pending": 7, "control review needed": 1}
assert totals[0] - totals[1] == 14 and totals[0] - totals[2] == 37
assert data["generated_findings"] == dict(data["main_gaps"], approved=130)
docs, claims = data["sources"], data["claims"]
assert sum(docs["location"].values()) == totals[0]
assert docs["effect_followup"] == 15 and docs["review_flags"] == 13
assert docs["location"] == {"archived aggregator": 2, "archived publisher": 7, "current publisher": 172}
assert claims["review"]["submitted"] == sum(claims["status"].values()) == 12
assert claims["review"]["reviewers"] == 1
assert claims["review"]["answers"]["pinned_rule"] == {"yes": 8, "insufficient": 4}
assert claims["admission"] == {"pending evidence": 12} and claims["verdicts"] == 0
assert claims["evidence"] == {"no archived session": 7, "requested version distinguished": 5}
for name, population in (("all", totals[0]), ("pilot", intake["roster"])):
    h = data["retrospective_sessions"][name]
    assert sum(h["status"].values()) == population == h["linked"] + h["status"]["no archived session"]
    assert h["usable_findings"] == h["linked"] - h["status"].get("no eligible target reading", 0)
    assert sum(h["target_reads"].values()) == sum(h["match"].values())
    assert h["sessions"] == sum(h["replies"].values()) >= h["usable_sessions"]
    assert h["files"] == sum(h["file_history"].values()) and h["result_digests"] == 0
    print(f"Retrospective sessions ({name}):", h)
h = data["retrospective_sessions"]["pilot"]
assert h["files"] == intake["files"] and h["linked"] == intake["with_files"]
assert h["sessions"] == h["usable_sessions"] == 13
print("Publication evidence:", docs)
print("Claim plans and admission:", claims)
print("Pilot controls:", data["pilot_controls"])
print("Assignments by track:", data["assigned_by_track"])
prior = data["previous_snapshot"]
assert prior["totals"] == [181, 167, 141]
assert prior["cohort"] == {"main": [171, 157, 133], "pilot": [10, 10, 8]}
assert prior["generated"] == g
print("Additional approvals by cohort:", {k: v[2] - prior["cohort"][k][2]
                                          for k, v in data["cohort"].items()})
