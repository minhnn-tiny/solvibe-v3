# Validating Functional Tests for Solidity Coding Agents

Anonymous research paper draft for ISSTA 2027. The subtitle is *Toward Trustworthy Proofs of Vulnerability*.

The draft covers the 31 December 2026 construction snapshot and a separate retrospective review of source records, archived sessions and twelve pilot claim plans. It reports no results for implementation, repair, security property evaluation, or PoV verification. Planned studies use prospective language. The anonymous aggregate package supports arithmetic checks and figure reproduction. It cannot replay the private project workflows or reproduce the review decisions.

## Build

Use a TeX distribution with the ACM article class, ACM reference style, TikZ, pdfLaTeX, BibTeX and latexmk. The checked build used TeX Live 2022 with acmart 1.81 dated 5 December 2021. The source follows the [ISSTA 2027 research paper instructions](https://conf.researchr.org/track/issta-2027/issta-2027-research-papers) for the single-column ACM conference layout in sample-acmsmall-conf.tex. The venue dates and location come from that page. The review manuscript has no DOI, ISBN or assigned journal issue. Recheck the current ACM class and conference instructions before submission.

Run the following in the directory containing `main.tex`.

```sh
python3 check.py
latexmk -pdf -outdir=build -halt-on-error -interaction=nonstopmode main.tex
cp build/main.pdf solvibe-issta-2027.pdf
```

The first command requires only Python 3 and its standard library. It verifies snapshot consistency, prints the aggregate results and recreates `bars.tex`. The included copy allows direct compilation in a LaTeX editor. The main file includes the manuscript sections from `sections/` and cites `references.bib`. The source archive is self-contained apart from the TeX distribution.

## Scope and counting units

The frozen `counts.json` file is the only data input. Counts in the narrative and tables are typeset explicitly. Reconcile those counts against the script output if updating the snapshot.

* The triples in `totals`, `cohort`, `repository`, `reference` and `severity` count findings in the roster, findings with approved requirements, and findings with approved suites, in that order. The `revisions` triple counts distinct versions at each stage.
* The ten pilot cases and 171 main cases have separate selection histories. All ten pilot suites were frozen. The 134 main suites are counted at human approval. Of 37 outstanding findings, 14 lack an approved requirement and 23 have an approved requirement but lack an approved suite. The `pilot_observations` pair gives all pilot observations and observations belonging to frozen suites.
* The main candidate analysis excludes four findings with reused checks. Each of the other 153 findings has two generated candidates. In `workflow_by_controls`, each project outcome maps to counts meeting and missing observation controls, in that order. Corrected evaluations do not create additional candidates.
* The repository figure uses anonymous ranks. The three segments represent approved suites, approved requirements without approved suites, and findings without approved requirements.
* The three tables report findings by cohort, generated checks by validation outcome and findings by historical session evidence. The pilot is a subset of the historical roster. Its rows do not add to the roster total.
* The 1,176 assignments in the rerun occurred in construction. The 576 earlier functional coding assignments and their separate pilot retain their own eligibility and scores. They are excluded from the current counts.
* The prior snapshot summary under `previous_snapshot` keeps the 141 approvals as of 30 December separate from the 144 approvals in this snapshot. No further main candidate checks entered the workflow matrix.
* The `sources` object describes documentary coverage. The 15 second readings for effects and 13 flags for source discrepancies or access limitations use separate criteria. Their counts should not be added. The `claims` object covers the twelve plans, their single human review and the decision to leave all verdicts blank. The `retrospective_sessions` object counts findings, archived sessions, files and read events separately. All 42 files in the pilot inventory also appear among the 808 files across the full archive. The historical assignment count and delivery and contradiction rates for those records are unknown.

## Reading the validation table

Two agents wrote one check each for 153 main findings. The 306 checks include 288 for which a project run was attempted. Of 276 successful runs, four involved a missed observation control. Of 301 checks that met the observation controls, 18 had no project attempt. The other 283 include 11 whose runs remained unresolved. Both statements follow from the same table. They describe different conditional populations.

The 144 pairs with project attempts are a subset of the main series. The 144 approved suites include the pilot and the main series. Equal totals do not imply that the same findings were counted.

## Evidence limits

The source archive excludes the underlying private registers, the script that joins those registers, project sources and agent outputs. Running the aggregate checks validates internal consistency only. The reserved project tasks and underlying controls cannot be independently replayed from these files. The AI use disclosure and study design should be reviewed alongside the data access statement before submission.
