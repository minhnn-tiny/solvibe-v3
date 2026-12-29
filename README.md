# Validating Functional Tests for Solidity Coding Agents

Anonymous research paper draft for ISSTA 2027. The subtitle is *Toward Trustworthy Proofs of Vulnerability*.

The draft covers the 30 December 2026 construction snapshot and a separate retrospective audit of the records available for the ten pilot findings. It reports no results for implementation, repair, security property evaluation, or PoV verification. Planned studies use prospective language. The anonymous aggregate package supports arithmetic checks and figure reproduction. It cannot replay the private project workflows or reproduce the review decisions.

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
* The ten pilot cases and 171 main cases have separate selection histories. Eight approved pilot suites were frozen. Approval of 133 main suites is a separate milestone. The `pilot_observations` pair gives all pilot observations and observations belonging to frozen suites.
* The main candidate analysis excludes four findings with reused checks. Each of the other 153 findings has two generated candidates. In `workflow_by_controls`, each project outcome maps to counts meeting and missing observation controls, in that order. Corrected evaluations do not create additional candidates.
* The repository figure uses anonymous ranks. The three segments represent approved suites, approved requirements without approved suites, and findings without approved requirements.

* The retrospective inventory counts retained files for each pilot finding. These file counts cannot establish a number of submissions. No independent verdict was admitted. The failure rate is undefined.
* The two proposals awaiting review are outside the 141 approvals. Their validation records are included in the applicable execution counts.

Before submission, the authors should verify the text, methodological and AI disclosures, bibliographic versions, data access arrangements and conference requirements. No public link to private records is provided.
