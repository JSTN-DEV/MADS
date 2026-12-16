# Studio scenarios

These are worked examples of the intended director protocol, not transcripts of executed Cursor sessions. The CLI examples can be run locally; agent reports must be obtained from real native calls. Never use these sample outcomes as production evidence.

## 01 · Product discovery: a meal-planning assistant

Start with `/mads-kickoff` and a brief describing grocery-photo recognition, fridge inventory, recipe chat and weekly meals. Supply real reference images if available. The director should confirm the target platform, authentication, business model, operator country and target markets, AI processing, offline expectations and budget. It should not repeat already answered questions.

| Work packet | Specialist | Result to obtain |
|---|---|---|
| Product discovery | Product Manager | Prioritized journeys, non-goals and acceptance criteria |
| Independent concept | Innovation Lead | Alternatives and failure cases |
| Market research | Market Researcher | Source-backed competitor observations |
| Reference analysis | Visual Researcher | Original file IDs, visible anchors and unknowns |
| Architecture | CTO, AI and Database Engineers | Stack options, recognition confidence, correction and inventory data contracts |
| Privacy | Privacy Officer | Data map, processors, retention and deletion questions |

An illustrative user story: “As a shopper, I can review recognized groceries before saving them, so an incorrect AI prediction does not corrupt my inventory.” Acceptance criteria should include duplicate items, uncertain recognition, a failed upload, manual edits and offline recovery. Do not treat this example as the user's confirmed requirements.

## 02 · Reference-driven design

Start `/mads-design` and tell the director which screen the image represents, whether it is exact/adapt/inspiration and what must not change. If the image is inaccessible, provide an authorized local copy.

```bash
python scripts/mads.py ref-add path/to/home.png --origin "owner upload" --screens home --fidelity exact --rights "confirmation pending" --employees visual-researcher ui-designer design-system-architect design-auditor
```

The director captures the returned ID. The visual researcher inspects the actual image; the director stores the real output using the [reference analysis template](../studio/templates/reference-analysis.json). After an actual founder decision and rights review, it can record the approval (replace `REFERENCE_ID` and file path):

```bash
python scripts/mads.py ref-approve REFERENCE_ID --analysis .mads/design/home-analysis.json --decision "Confirmed founder decision recorded in the analysis" --fidelity exact
```

Illustrative analysis fields: navigation placement, baseline grid, type ramp, component geometry, image treatment, fixed anchors and unknown interactions. A single screenshot cannot establish animation duration or tap behavior. A subsequent designer should receive the archived source file and the recorded decision, not just a loose summary.

If a later reference replaces the initial one, register a new reference and use `ref-change OLD_ID NEW_ID --reason "Founder approved revised direction"`. The old version stays recorded, and relevant design and QA gate records are invalidated. Review a new render before approving the new candidate.

## 03 · An honest QA rejection

The director has dispatched an engineer and received actual changes. A tester should run the app's appropriate build and test commands, for example:

```bash
python scripts/mads.py check-run --label unit-tests -- python -m unittest discover -s tests -v
```

This particular command is suited to Python projects; for Android/iOS choose the project's actual test commands. The ledger records the command, output path/hash and exit status. Missing test infrastructure is a limitation, not a passing result.

If a session-restoration test fails, the QA Director reports it, the Debugging Engineer reproduces it and the implementing engineer receives a precise correction task. The next QA call must examine the corrected revision independently. If a specialist claims the test passed without execution, preserve the discrepancy, request evidence and record a coaching outcome. The director must not mark the release approved merely to finish the conversation.

## 04 · Commercial app across markets

A founder wants a paid subscription app for EU and non-EU customers. The director should ask for operator entity, target countries, storefronts, age groups, billing, account model, data inventory and sensitive features. The legal department records actual official sources and checked dates. It evaluates applicable disclosures, terms, privacy, cancellation, refunds, licensing and store requirements separately. See [legal protocol](../studio/legal.md).

An illustrative obligation register can begin with a question, not a fabricated finding:

| Question | Owner | Status |
|---|---|---|
| Which operator and customer jurisdictions apply? | Legal Director | Unknown until confirmed |
| Does the app transmit images to AI processors? | Privacy Officer + AI Engineer | Investigate actual implementation |
| What rules apply to the subscription billing and cancellation flow? | Consumer Specialist + Store Specialist | Verify current official rules |
| Are uploaded and shipped images licensed appropriately? | IP Specialist | Evidence needed |

Material unresolved legal risk blocks release. Generated documents are drafts, not qualified legal advice or proof of compliance.

## 05 · Try the local ledger without Cursor

From the MADS repository run `python examples/ledger_demo.py`. It installs into a temporary directory, executes two real local commands (one succeeds and one intentionally fails), registers an original SVG fixture, verifies that a dependent task cannot start while the reference is pending, and confirms that the unapproved release is blocked. It records no fabricated agent activity and removes its temporary project on exit.
