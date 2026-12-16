<p align="center">
  <img src="assets/mads-banner.svg" alt="MADS — One developer. An entire studio." width="100%">
</p>

<h1 align="center">Mobile App Development Studio</h1>
<p align="center"><strong>Build products, not just code.</strong></p>
<p align="center">An open-source, multi-agent studio framework for Cursor.<br>From the first idea to design, engineering, independent QA, legal review and launch.</p>
<p align="center">
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-C8F56C?style=flat-square&labelColor=111722"></a>
  <img alt="Release candidate" src="https://img.shields.io/badge/version-1.0.0%20RC-64748B?style=flat-square&labelColor=111722">
  <img alt="Cursor" src="https://img.shields.io/badge/IDE-Cursor-64748B?style=flat-square&labelColor=111722">
  <img alt="Python 3.10+" src="https://img.shields.io/badge/Python-3.10%2B-64748B?style=flat-square&labelColor=111722">
</p>
<p align="center"><a href="#quick-start"><strong>Quick start</strong></a> · <a href="#meet-the-studio">Meet the studio</a> · <a href="#see-mads-in-action">Examples</a> · <a href="#design-excellence">Design</a> · <a href="#legal-and-store-compliance">Legal</a> · <a href="#what-is-actually-enforced">Limitations</a></p>

---

## Why MADS exists

An AI coding agent can generate a screen in minutes. That does not make it a product team. Real products require research, decisions, design direction, working software, independent criticism, tests, privacy engineering, a release strategy and ongoing maintenance. A single agent can easily overlook the very assumptions it made while implementing a feature.

**MADS changes the operating model.** You become the founder and product owner. The active Cursor agent becomes the Studio Director, responsible for coordinating 49 named specialist subagents across 10 departments. The studio works from a shared product brief and keeps project-local records of tasks, decisions, design references, evidence and reviews.

<table>
<tr><th width="50%">Without a studio workflow</th><th width="50%">With MADS</th></tr>
<tr><td>Start coding from a one-line idea.</td><td>Discover the goal, challenge assumptions and agree on acceptance criteria.</td></tr>
<tr><td>Generic UI, default components and a pile of cards.</td><td>Reference-driven visual research, intentional design systems and independent visual audits.</td></tr>
<tr><td>The author reviews their own work.</td><td>Separate engineering, QA, security and design review responsibilities.</td></tr>
<tr><td>“Everything works” without evidence.</td><td>Explicit test execution, evidence files, failed checks and honest blockers.</td></tr>
<tr><td>Legal and store requirements discovered at launch.</td><td>Operator and market intake, current rules, obligations and engineering handoffs.</td></tr>
<tr><td>Project knowledge disappears between chats.</td><td>Persistent local context, task dependencies, reference versions and learning notes.</td></tr>
</table>

<p align="center"><img src="assets/studio-system.svg" alt="Studio model: founder, director, ten departments, independent gates and project memory" width="100%"></p>

> **Release status:** MADS 1.0.0 is a release candidate. The Python ledger, installer and local validation logic are implemented and covered by tests. Native Cursor dispatch, live cancellation and the complete multi-agent workflow have not yet been validated in a running Cursor host. MADS is not an always-on service or a guarantee of software quality, legal compliance or store acceptance. See [capabilities and limitations](#what-is-actually-enforced).

## At a glance

<table>
<tr><td align="center" width="25%"><h2>50</h2>Specialist roles</td><td align="center" width="25%"><h2>10</h2>Departments</td><td align="center" width="25%"><h2>17</h2>Agent skills</td><td align="center" width="25%"><h2>9</h2>Quality gates</td></tr>
</table>

- **Real delegation, not roleplay.** Native named subagents are requested when available. Unsupported dispatch is a blocker, not an excuse to invent employee responses.
- **Zero AI slop as a design standard.** Originality, typography, hierarchy, motion, reference fidelity and real rendered-screen review matter.
- **Evidence before approval.** Capture test results and distinguish implemented, verified, blocked and approved work.
- **Leadership with accountability.** Review, challenge, interrupt where supported, coach, revise and reassign with a bounded correction budget.
- **Compliance by design.** Privacy, consumer law, commercial terms, intellectual property and Apple/Google policies are part of the development process.
- **Local project memory.** Keep references, decisions, learning notes and evidence across sessions without requiring a separate MADS server.

## Quick start

### 1 · Requirements

- Cursor with Agent Skills and native custom subagent support; verify that your host exposes the required tools and permissions.
- Python 3.10 or later; Git is recommended for application development.
- A separate directory for your app (new or existing).

### 2 · Install into an app project

Clone this repository using its GitHub **Code** button, or download and extract the ZIP. From the extracted MADS directory:

```bash
# Preview changes first
python install.py /path/to/your-app --dry-run
# Install the studio into your app
python install.py /path/to/your-app
```

<details>
<summary><strong>Windows / PowerShell</strong></summary>

```powershell
py --version
py install.py 'C:\Projects\MyApp' --dry-run
py install.py 'C:\Projects\MyApp'
```

</details>

<details>
<summary><strong>macOS / Linux</strong></summary>

```bash
python3 --version
python3 install.py ~/Projects/MyApp --dry-run
python3 install.py ~/Projects/MyApp
```

</details>

The installer copies the `.cursor`, `studio` and `scripts` files, preserves identical files, refuses conflicting files and adds `.mads/` to the target project's `.gitignore`. It does not install a daemon, call a model or require a MADS API key.

### 3 · Open the app in Cursor

Open the **target app folder**, enter Agent mode and invoke `/mads-kickoff`. Confirm the `mads-*` custom agents are available in your host. If the slash command is unavailable, reopen the workspace and ask Cursor to read `.cursor/skills/mads/SKILL.md` and initialize the studio explicitly.

### 4 · Give the studio a mission

```text
/mads-kickoff

Activate Full Studio. I am the Founder and Product Owner.

Build a mobile meal-planning app for Android and iOS.
Users can photograph groceries, manage a fridge inventory,
chat about recipes and add meals to their weekly plan.

Use the attached home-screen image as an exact design reference.
Ask me about unresolved interactions and screens before building.
Research competitors, compare design references and prepare a plan.

The business will operate in Germany. Ask about target markets,
monetization and data handling before making legal assumptions.

Use real named subagents, with at most three active tasks initially.
Never invent meetings, test results or completed work.
Do not purchase, deploy or publish anything without my approval.
```

### 5 · Inspect the project state

Run from the target app directory:

```bash
python scripts/mads.py init
python scripts/mads.py status
python scripts/mads.py --help
```

`init` creates private project state; it does not start agents. Cursor's director skill is the orchestration entry point. The CLI records and verifies local state.

## Meet the studio

The founder sits above the organization. The Studio Director is the parent agent; the other 49 roles have individual definitions in [`.cursor/agents/`](.cursor/agents/). Roles are activated as needed, not kept running indefinitely. Every employee has a mission, reporting line, expected outputs, collaboration partners and checks in the [roster](studio/roster.json).

| Department | Roles | Responsibility |
| :--- | :---: | :--- |
| Executive & Management | 5 | Vision, scope, architecture strategy, staffing, roadmap, business model |
| Research & Innovation | 4 | Independent ideation, market research, user needs and technical feasibility |
| Design & Experience | 7 | Visual references, UI, UX, design systems, motion and independent visual critique |
| Software Engineering | 8 | Android, iOS, cross-platform, backend, databases, APIs and AI |
| Infrastructure & Performance | 4 | CI/CD, cloud, reliability, rendering, offline behavior and resource use |
| Quality Assurance | 6 | Test strategy, debugging, code review, regression, devices and accessibility |
| Cybersecurity | 3 | Threat modeling, authentication, authorization and independent security testing |
| Legal & Compliance | 5 | Jurisdiction, privacy, contracts, store policies, IP and software licensing |
| Marketing & Growth | 4 | Branding, ASO, launch content, localization, acquisition and retention |
| Release & Operations | 4 | Release, documentation, support and continuous improvement |

<details>
<summary><strong>Expand all 50 employee roles</strong></summary>

### Executive & Management

| # | Employee | Mission |
|---:|---|---|
| 01 | [Studio Director](.cursor/skills/mads/SKILL.md) | Own the studio outcome; orchestrate real employees, resolve conflict, honor owner decisions and independent vetoes. Never impersonate another role. |
| 02 | [Product Manager](.cursor/agents/mads-product-manager.md) | Translate vision into requirements, acceptance criteria, prioritized journeys and explicit non-goals; own scope and owner questions. |
| 03 | [Project Manager](.cursor/agents/mads-project-manager.md) | Construct dependency graph, work packets, risk register, ownership and budgets; coordinate parallel batches and checkpoints. |
| 04 | [Chief Technology Officer](.cursor/agents/mads-cto.md) | Chair architecture board, challenge stack assumptions and align technical decisions with product, privacy, cost and team capability. |
| 05 | [Business Strategist](.cursor/agents/mads-business-strategist.md) | Test commercial viability, business model, cost drivers and sustainable monetization; distinguish estimates from evidence. |

### Research & Innovation

| # | Employee | Mission |
|---:|---|---|
| 06 | [Innovation & Brainstorming Lead](.cursor/agents/mads-innovation-lead.md) | Run independent ideation and red-team concepts; turn ideas into measurable experiments. |
| 07 | [Market & Competitor Researcher](.cursor/agents/mads-market-researcher.md) | Study current direct and adjacent competitors, positioning, alternatives and underserved needs using accessible primary evidence. |
| 08 | [User Researcher](.cursor/agents/mads-user-researcher.md) | Map audience, jobs-to-be-done, constraints, usability hypotheses and interview/testing plan. |
| 09 | [Technology Researcher](.cursor/agents/mads-technology-researcher.md) | Verify framework, dependency, tooling, hardware and API support against current official sources and project requirements. |

### Design & Experience

| # | Employee | Mission |
|---:|---|---|
| 10 | [Creative Director](.cursor/agents/mads-creative-director.md) | Own creative direction and reference fidelity; lead design critiques and reject generic aesthetics. |
| 11 | [Visual Research & Reference Curator](.cursor/agents/mads-visual-researcher.md) | Analyze user attachments first, archive lawful references with hashes and access status, inspect actual images and derive specific visual principles; compare Dribbble and real apps. |
| 12 | [Mobile UI Designer](.cursor/agents/mads-ui-designer.md) | Create original, product-specific visual systems and screen compositions grounded in approved reference constraints. |
| 13 | [UX & Interaction Designer](.cursor/agents/mads-ux-designer.md) | Design information architecture, task flows, permissions, navigation, onboarding, errors and recovery with native conventions. |
| 14 | [Design System Architect](.cursor/agents/mads-design-system-architect.md) | Define semantic tokens, type ramp, component API, layout grids, themes, icon/asset contracts and responsive variants. |
| 15 | [Motion & Haptics Designer](.cursor/agents/mads-motion-designer.md) | Specify purposeful transitions, gestures, physics, loading skeletons, keyboard behavior and reduced-motion alternatives. |
| 16 | [Independent Visual Quality Auditor](.cursor/agents/mads-design-auditor.md) | Independently compare rendered screens with approved user references and inspected inspiration; exercise design veto. |

### Software Engineering

| # | Employee | Mission |
|---:|---|---|
| 17 | [Lead Software Architect](.cursor/agents/mads-software-architect.md) | Design modules, data boundaries, contracts, dependency direction, maintainability and migration strategy. |
| 18 | [Android Engineer](.cursor/agents/mads-android-engineer.md) | Implement native Android or Android-specific cross-platform integrations, lifecycle, permissions, navigation and build configuration. |
| 19 | [iOS Engineer](.cursor/agents/mads-ios-engineer.md) | Implement iOS-specific flows, lifecycle, Swift/SwiftUI or selected stack integrations, signing configuration and platform behavior. |
| 20 | [Cross-Platform Mobile Engineer](.cursor/agents/mads-cross-platform-engineer.md) | Implement shared app features in chosen Flutter, React Native, Expo or other stack; preserve platform-specific behavior. |
| 21 | [Backend Engineer](.cursor/agents/mads-backend-engineer.md) | Implement server-side business rules, authorization enforcement, jobs, validation and fault handling. |
| 22 | [Database Engineer](.cursor/agents/mads-database-engineer.md) | Design and implement schema, migrations, constraints, indexes, tenancy and retention/deletion mechanisms. |
| 23 | [API & Integration Engineer](.cursor/agents/mads-api-engineer.md) | Implement typed contracts, SDK integrations, retries, pagination, webhooks and external service degradation. |
| 24 | [AI & Automation Engineer](.cursor/agents/mads-ai-engineer.md) | Implement AI features, evaluation, safe prompt boundaries, output validation, user controls, cost and latency handling. |

### Infrastructure & Performance

| # | Employee | Mission |
|---:|---|---|
| 25 | [Cloud & DevOps Engineer](.cursor/agents/mads-cloud-devops-engineer.md) | Design deployment, CI/CD, environments, least-privilege infrastructure, backups and reproducible builds. |
| 26 | [Mobile Performance Engineer](.cursor/agents/mads-performance-engineer.md) | Define and measure startup, rendering, frame pacing, memory, CPU, network and regressions on representative devices. |
| 27 | [Reliability & Observability Engineer](.cursor/agents/mads-reliability-engineer.md) | Plan logs, crash reports, monitoring, recovery, SLOs and incident playbooks with privacy controls. |
| 28 | [Mobile Systems & Offline Engineer](.cursor/agents/mads-mobile-systems-engineer.md) | Own connectivity, local storage, sync/conflict resolution, background execution, battery and permissions lifecycle. |

### Quality Assurance

| # | Employee | Mission |
|---:|---|---|
| 29 | [QA Director](.cursor/agents/mads-qa-director.md) | Define risk-based acceptance gates, independent review assignments, defect triage and release veto. |
| 30 | [Independent Code Reviewer](.cursor/agents/mads-code-reviewer.md) | Review diffs for correctness, maintainability, contracts, error handling and unintended changes. |
| 31 | [Debugging & Root Cause Engineer](.cursor/agents/mads-debugging-engineer.md) | Reproduce failures, isolate root causes, test hypotheses and fix the smallest safe change if assigned. |
| 32 | [Test Automation Engineer](.cursor/agents/mads-test-automation-engineer.md) | Write and execute unit, integration, contract, end-to-end and regression tests; preserve real logs. |
| 33 | [Device & Accessibility Tester](.cursor/agents/mads-device-accessibility-tester.md) | Validate supported OS/device sizes, real interactions, screen readers, contrast, text scaling, touch targets and localization. |
| 34 | [Regression & Adversarial UX Tester](.cursor/agents/mads-edge-case-tester.md) | Test unusual inputs, offline, concurrency, interrupts, low storage, permissions, migration and critical user journeys. |

### Cybersecurity

| # | Employee | Mission |
|---:|---|---|
| 35 | [Security Lead](.cursor/agents/mads-security-engineer.md) | Threat-model app and backend; review dependencies, data flows, permissions, secrets, transport and abuse paths; hold security veto. |
| 36 | [Identity & Authorization Specialist](.cursor/agents/mads-auth-security-engineer.md) | Design and implement authentication, session handling, authorization, account recovery and access-control tests. |
| 37 | [Independent Security Tester](.cursor/agents/mads-security-tester.md) | Validate mitigations through scoped, authorized checks; inspect secrets and dependency vulnerabilities. |

### Legal & Compliance

| # | Employee | Mission |
|---:|---|---|
| 38 | [Legal & Regulatory Director](.cursor/agents/mads-legal-director.md) | Coordinate jurisdiction-specific legal issue spotting, obligations and independent release hold; require qualified legal sign-off when appropriate. |
| 39 | [Privacy & Data Protection Specialist](.cursor/agents/mads-privacy-officer.md) | Map data flows, purposes, lawful bases, retention, rights, processors, transfers, minors and sensitive data; assess DPIA/consent needs. |
| 40 | [Consumer, Commercial & Contract Specialist](.cursor/agents/mads-consumer-law-specialist.md) | Assess B2C/B2B terms, operator disclosures, subscriptions, refunds, cancellation, prices, taxes and sector-specific laws per market. |
| 41 | [Apple & Google Store Compliance Specialist](.cursor/agents/mads-store-policy-specialist.md) | Verify current store policies by target, region, account, category, payments, privacy labels, permissions, age ratings, content and submission requirements. |
| 42 | [Intellectual Property & OSS License Specialist](.cursor/agents/mads-oss-ip-specialist.md) | Inventory code, packages, fonts, icons, images, user references and trademarks; check attribution, distribution and copying rights. |

### Marketing & Growth

| # | Employee | Mission |
|---:|---|---|
| 43 | [Brand Strategist](.cursor/agents/mads-brand-strategist.md) | Define naming, positioning, voice, brand identity and visual direction with legal and design partners. |
| 44 | [Marketing & ASO Specialist](.cursor/agents/mads-marketing-aso-specialist.md) | Plan launch channels, search keywords, store metadata, campaigns and measurement, localized to markets. |
| 45 | [Content & Localization Specialist](.cursor/agents/mads-content-localization-specialist.md) | Write app microcopy, landing and help content; maintain strings, locale formats, translation and tone. |
| 46 | [Growth & Product Analytics Specialist](.cursor/agents/mads-growth-analyst.md) | Define privacy-conscious activation, conversion, retention, measurement and experiment strategy. |

### Release & Operations

| # | Employee | Mission |
|---:|---|---|
| 47 | [Release Manager](.cursor/agents/mads-release-manager.md) | Coordinate release candidate, versioning, signing, staged rollout and rollback; enforce gates and founder approval. |
| 48 | [Documentation & Knowledge Engineer](.cursor/agents/mads-documentation-engineer.md) | Maintain setup, architecture, runbooks, decisions, API documentation, contribution guides and handoff summaries. |
| 49 | [Customer Success & Support Specialist](.cursor/agents/mads-customer-success-specialist.md) | Plan support, feedback, incident communication, help center and escalation paths; triage reported user issues. |
| 50 | [Continuous Improvement Engineer](.cursor/agents/mads-continuous-improvement-engineer.md) | Run retrospectives, identify recurring problems, prioritize debt and propose measurable process improvements. |

</details>

[Explore the full workforce and responsibilities →](docs/workforce.md)

### Choose a staffing strategy

| Mode | Planning target | Suitable for |
|---|---:|---|
| Lite | 8 roles | Small apps, prototypes, narrow feature work |
| Professional | 25 roles | Multi-feature products and growing codebases |
| Full | 50 roles | Complex projects requiring broad specialist coverage |

These are staffing guidelines, not hard headcounts enforced by code. Necessary reviewers remain eligible in every mode. Start with a low concurrency limit (default three recorded tasks). Actual provider costs and host parallelism depend on Cursor, the model and task size.

## The studio operating system

<p align="center"><img src="assets/studio-lifecycle.svg" alt="Discovery, planning, design, architecture, development, verification and release lifecycle with a correction loop" width="100%"></p>

| Phase | What the director coordinates | Deliverables |
|---|---|---|
| 01 · Kickoff | Understand the product and constraints | Project brief, unknowns, founder decisions |
| 02 · Discovery | Independent proposals, market research and criticism | Prioritized features, user journeys, product gate |
| 03 · Design | Reference analysis, visual research and design critique | Screen specs, tokens, state matrix, design-plan gate |
| 04 · Architecture | Evaluate stack, data contracts, security and trade-offs | ADRs, architecture gate, task dependencies |
| 05 · Build | Assign bounded work to appropriate specialists | Source changes, build artifacts, evidence and handoffs |
| 06 · Verify | Independent QA, visual audits and security review | Actual checks, defects, correction and re-review |
| 07 · Release | Legal/store review, marketing and operational preparation | Release candidate, store materials, owner approval request |
| 08 · Maintain | Triage feedback, investigate defects, refine decisions | Incident reports, regression tests, revised gates |

MADS does not mandate waterfall development. Small features can run through focused cycles, and independent work can proceed while an unrelated decision remains blocked. Consequential decisions and affected gates must be resolved before proceeding with dependent work.

### How employees collaborate

A good studio does not reward agreement. It rewards better decisions. MADS asks specialists to submit independent proposals first, then routes real proposals for critique, preserving dissent and evidence. The director synthesizes the results, assigns tasks and escalates consequential decisions to the founder.

```mermaid
sequenceDiagram
    participant F as Founder
    participant D as Director
    participant U as UX specialist
    participant E as Engineer
    participant Q as QA reviewer
    F->>D: Product requirements and references
    par Independent proposal
        D->>U: Analyze flow and user needs
        U-->>D: Proposal and uncertainties
    and Independent proposal
        D->>E: Evaluate feasibility and constraints
        E-->>D: Proposal and risks
    end
    D->>U: Critique engineering proposal
    D->>E: Critique UX proposal
    D->>F: Alternatives and unresolved trade-offs
    F-->>D: Decision
    D->>E: Implement agreed scope
    E-->>D: Changes and evidence
    D->>Q: Independent verification
    Q-->>D: Findings and blockers
```

*Protocol illustration, not a captured live Cursor session.* Communication is routed through actual host calls where available; the framework does not invent an always-on peer-to-peer messaging service.

### Studio constitution

The [constitution](studio/constitution.md) and [collaboration protocol](studio/collaboration.md) apply to every role, including leadership.

| Principle | Required behavior |
|---|---|
| Radical honesty | Report errors, uncertainty and incomplete work; do not flatter or fabricate. |
| Evidence first | Distinguish observation, inference and unverified claims. |
| Right to challenge | Question any decision respectfully, including the director's. |
| Independent judgment | Do not accept another agent's review as proof of your own assessment. |
| Stop the line | Escalate critical blockers and request a safe interruption. |
| Accountability | Record decisions, handoffs, dissent and review outcomes. |
| Learn from mistakes | Feed verified project-specific findings into the next task. |

### Leadership, coaching and intervention

When work misses agreed requirements, a leader should inspect evidence, stop or redirect the task safely, ask the responsible specialist to explain the cause, enlist peers where needed and define a measurable correction. The next review must be independent. The default revision allowance is two correction cycles before escalation.

| Action | Purpose |
|---|---|
| Assign / Inspect | Delegate a bounded task and inspect actual progress or results. |
| Pause / Interrupt | Request a checkpoint or use host cancellation where available; confirm the stop. |
| Coach / Redirect | Explain the defect, gather the employee's actual response and correct expectations. |
| Reject / Reassign | Return insufficient work or transfer ownership safely. |
| Escalate / Resume | Bring unresolved decisions to the founder; resume from verified state. |

MADS records stop requests and blocks affected task transitions. It cannot itself terminate a running Cursor process. An agent's learning file provides context, not model retraining or human emotions.

## See MADS in action

The following scenarios illustrate the intended workflow, not recorded conversations or successful end-to-end Cursor runs. For longer examples and sample artifacts, open [Studio scenarios](docs/scenarios.md).

### Example 01 — Start a commercial AI cooking app

**Founder:** “Build a mobile app that scans grocery photos, manages my fridge inventory, suggests recipes and plans meals. Use my reference image for the home screen.”

| Employee | Expected contribution |
|---|---|
| Product Manager | Clarifies MVP, user journeys, Google sign-in preference and priorities. |
| Visual Researcher + UI/UX | Analyze supplied screenshots, confirm fidelity and resolve unclear navigation. |
| AI Engineer | Proposes grocery recognition, confidence handling and a manual correction flow. |
| Database Engineer | Defines inventory states, dates, duplicates, transactions and access boundaries. |
| Privacy Specialist | Maps images, account data, AI processors and retention questions. |
| QA and Device Tester | Define tests for wrong recognition, empty stock, failed uploads and offline state. |

**Expected output:** a project brief, screen requirements, privacy questions, a data model proposal and an implementation plan. Not an immediate unreviewed code dump.

### Example 02 — Design a screen from your own reference

**Founder:** “The home screen must look like this image. Keep the typography, spacing and layout. Other screens can be adapted.”

The curator archives the actual image, records visible properties and distinguishes unknown gestures or hidden behavior. The designer, design-system architect and motion specialist build from the approved constraints. An independent auditor compares actual app renders with the original. If the implementation introduces a new layout, the screen is returned for revision or the founder is asked to approve a specific deviation.

<p align="center"><img src="assets/reference-workflow.svg" alt="Illustrative reference-driven UI review: reference, off-spec implementation, corrected implementation" width="100%"></p>

*Original schematic illustrations created for this README; not Dribbble screenshots or renders from a real MADS-built app.*

### Example 03 — A feature works, but the review fails

A developer reports an implemented login feature. QA executes tests and finds a session-restoration regression. Security review is still pending. The director must preserve the failed test log, reject final approval, ask the debugging specialist to reproduce the issue and send the correction for independent review.

```text
ILLUSTRATIVE REVIEW REPORT (not a real execution)
Implementation       present
Build                passed
Unit tests           passed
Integration tests    failed: session restoration
Device testing       not performed
Security review      pending
Release decision     BLOCKED
```

“Code written” is not “verified”; “tests passed” is not “store approved”.

### Example 04 — Prepare a commercial subscription release

A founder wants to sell a paid app internationally. The legal department asks for operator country, intended markets, customer types, billing model, data categories and platform distribution. It researches official obligations, creates a jurisdiction-specific matrix and translates relevant requirements into product tickets. Store rules are evaluated separately. If a necessary privacy review or consumer disclosure is unresolved, the local release record stays blocked.

**Expected output:** legal issue register, source dates, policy drafts where applicable, billing and account-flow checks, licensing evidence and a list of items requiring qualified human review.

## Design excellence

**Zero AI slop is a quality target, not a particular aesthetic.** A design should serve the product, not advertise that a model created it. MADS asks the UI department to reject interchangeable layouts, decorative gradients and glow, excessive pills, nested cards, inconsistent typography, irrelevant icons, placeholder content and motion without purpose. Any such treatment can be used intentionally when justified by the product or an approved user reference.

### Research before implementation

For a new product or major visual direction, target ten relevant inspected references, including five Dribbble examples where available, plus real shipped app flows. Use [Dribbble](https://dribbble.com/), [Mobbin](https://mobbin.com/), [Behance](https://www.behance.net/), [Apple HIG](https://developer.apple.com/design/human-interface-guidelines/) and [Material Design](https://m3.material.io/). Record URL, creator where available, date, observations and principles to adapt. Never fabricate inaccessible images or copy protected artwork wholesale.

### Your references take priority

| Fidelity | Meaning |
|---|---|
| `exact` | Preserve confirmed composition, proportions, hierarchy and visible anchors as closely as feasible. |
| `adapt` | Preserve specified visual principles while adapting approved elements. |
| `inspiration` | Derive principles, not reproduce the source. |
| `pending` | Do not implement dependent screens before resolving intent. |

The archive stores original files with SHA-256 hashes, screen mappings, employee assignments and analysis. Visible facts are separate from inferred behavior. Conflicts with accessibility, rights, functionality and platform requirements must be raised rather than silently resolved. New reference versions invalidate relevant review records.

```bash
# Example: use a real local image you have permission to use
python scripts/mads.py ref-add assets/home.png --origin "owner upload" --screens home --fidelity exact --rights "confirmation pending" --employees visual-researcher ui-designer design-system-architect design-auditor
```

`ref-add` stores a pending record. After actual image analysis and an owner decision, the director uses `ref-approve` with the completed [reference template](studio/templates/reference-analysis.json). See [reference intake walkthrough](docs/scenarios.md#02-reference-driven-design).

### Independent visual quality gate

| Criterion | Points |
|---|---:|
| Identity / intentional reference fidelity | 20 |
| Visual hierarchy | 15 |
| Design-system consistency | 15 |
| User flows and state coverage | 15 |
| Motion and interactions | 10 |
| Typography and layout | 10 |
| Accessibility | 10 |
| Detail polish | 5 |
| **Total** | **100** |

**Required:** at least 90/100, zero unresolved major or critical defects, approved reference coverage and actual screenshot evidence. Visual scores are reviewer judgments, not objective measurements. The local ledger checks required records; it does not analyze images itself. No render, no visual approval.

The [complete design protocol](studio/design.md) also covers empty/loading/error/offline states, keyboard behavior, safe areas, localization, haptics, reduced motion and responsive layouts.

## Legal and store compliance

Commercial readiness is not a last-minute checkbox. Five dedicated roles investigate legal and platform obligations before architecture, during implementation and before release. Privacy and security also matter for noncommercial apps.

| Specialist | Focus |
|---|---|
| Legal & Regulatory Director | Jurisdiction and applicability, obligation matrix, unresolved risks and legal gate. |
| Privacy & Data Protection Specialist | Data inventory, processors, retention, notices, rights and consent where applicable. |
| Consumer, Commercial & Contract Specialist | Terms/AGB where appropriate, pricing, billing, cancellation, refunds and consumer disclosures. |
| Apple & Google Store Compliance Specialist | Current store policies, sign-in, payments, age ratings, account deletion, privacy labels and listings. |
| Intellectual Property & OSS License Specialist | Rights to assets, trademarks, fonts, libraries and dependency licenses. |

The studio collects the operator's country and region, target markets, entity type, B2B/B2C model, minors, monetization, data types, processors, storage locations, regulated features and distribution channels. The user's country alone is not enough to determine applicable law.

For example, a German-operated app may require assessment of GDPR, provider disclosures, consumer law, accessibility rules and app-store policies. Which obligations apply depends on the actual product and markets; AGB are not universally required. The studio must check current official sources and record scope, date, rationale, acceptance criteria and unresolved risks. It must not invent business details or claim that drafted documents guarantee compliance.

Official starting points include [EUR-Lex](https://eur-lex.europa.eu/), [German federal legislation](https://www.gesetze-im-internet.de/), [Apple App Store Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) and [Google Play policies](https://play.google.com/about/developer-content-policy/). See [legal protocol](studio/legal.md) and [obligation template](studio/templates/legal-obligation.json).

**MADS provides issue spotting and engineering support, not licensed legal advice.** Material legal issues require qualified local review. Store approval is never guaranteed. No production publication without explicit founder authorization.

## Nine quality gates

<p align="center"><img src="assets/quality-gates.svg" alt="Nine release quality gates and a blocked release until all required records pass" width="100%"></p>

| Gate | Responsible reviewer | Required focus |
|---|---|---|
| `product` | Product Manager | Confirmed scope and acceptance criteria |
| `design-plan` | Creative Director | Approved reference requirements, screen and interaction plans |
| `architecture` | CTO | Architecture decisions, data boundaries and risks |
| `quality` | QA Director | Actual checks, regression and independent review |
| `design` | Independent Visual Quality Auditor | Rendered-screen evidence, reference fidelity and rubric |
| `security` | Security Engineer or Security Tester | Verified security findings and unresolved risks |
| `legal` | Legal Director | Current applicability assessment, material obligations |
| `store` | Store Policy Specialist | Applicable Apple and Google distribution requirements |
| `operations` | Release Manager | Candidate readiness, monitoring, documentation and rollback |

Every passing gate must reference its authorized reviewer, candidate revision, evidence files and completed review task. Changed evidence or a mismatched revision blocks the release record. A human must still verify that the evidence is genuine and sufficient. The ledger does not intercept external deployment tools.

## Commands

| Skill | Purpose |
|---|---|
| `/mads` | Activate or resume the director workflow |
| `/mads-kickoff` | Discover product requirements and establish the studio |
| `/mads-brainstorm` | Independent proposals and cross-critique |
| `/mads-design` | Reference intake, UI/UX, motion and visual review |
| `/mads-build` | Dependency-aware implementation |
| `/mads-review` | Independent review of changes |
| `/mads-debug` | Reproduce defects and investigate root causes |
| `/mads-test` | Build/test execution and verification |
| `/mads-audit` | Broad quality, security, design and compliance audit |
| `/mads-status` | Inspect recorded state and reconcile host activity |
| `/mads-meeting` | Convene relevant specialists for a focused decision |
| `/mads-optimize` | Performance and product improvements |
| `/mads-marketing` | Brand, ASO, localization and launch preparation |
| `/mads-legal` | Jurisdiction and store obligation review |
| `/mads-release` | Prepare a candidate and check release records |
| `/mads-resume` | Continue from saved project context |
| `/mads-stop` | Stop new work and request safe interruption |

All 17 definitions live in [`.cursor/skills/`](.cursor/skills/). Use natural-language requests alongside these skills. Host command discovery is subject to Cursor support.

## Project memory and architecture

```text
YourApp/
├── .cursor/
│   ├── agents/           49 specialist definitions
│   ├── skills/           17 workflow entry points
│   └── rules/            studio-wide rules
├── studio/
│   ├── roster.json       responsibilities and reporting lines
│   ├── constitution.md   integrity and governance
│   ├── collaboration.md  dispatch, critique and coaching
│   ├── workflow.md       product lifecycle and gates
│   ├── design.md         reference-first visual standards
│   ├── legal.md          jurisdiction and store protocol
│   └── templates/        structured working documents
├── scripts/mads.py       single-writer local ledger CLI
└── .mads/                private runtime state (gitignored)
    ├── project.json      confirmed requirements and open questions
    ├── ledger.json       tasks, references, gates and events
    ├── references/files/ archived original user references
    ├── employees/        project-specific learning notes
    ├── evidence/         check logs and evidence files
    ├── meetings/         actual meeting artifacts
    ├── decisions/        decision records
    ├── messages/         collaboration artifacts
    ├── design/           design analysis and review records
    └── legal/            obligation records
```

No cloud memory service is required. The director is the single state writer. Never expose private project files, credentials, user images or unredacted logs in public issues or commits. The default `.gitignore` is not a security boundary; check Git history and permissions before publishing.

### Configuration

After `init`, edit `.mads/project.json` or ask the director to update confirmed variables. Example excerpt (merge into the complete config; do not replace it):

```json
{
  "owner_language": "en",
  "studio": {
    "mode": "full",
    "max_parallel": 3,
    "max_revision_cycles": 2,
    "budget": null,
    "allow_external_research": true,
    "allow_paid_services": false,
    "allow_production": false,
    "allow_publish": false
  }
}
```

The recorded task and revision limits are enforced by the local CLI. Budget and permission fields guide the director; actual provider spending, filesystem permissions and external publication require host controls.

### Actual local commands

```bash
# Inspect the roster and project state
python scripts/mads.py roster
python scripts/mads.py status
# Execute an explicit local check and capture its output and exit status
python scripts/mads.py check-run --label unit-tests -- python -m unittest discover -s tests -v
# Verify records against an exact candidate revision
python scripts/mads.py release-check --revision candidate-001
```

Use the test command appropriate to your own app; the example above is suitable for the MADS repository itself. No task is launched by these commands. Native dispatch remains a Cursor responsibility.

For a runnable, isolated demonstration of the local ledger, run from the MADS repository:

```bash
python examples/ledger_demo.py
```

The demo uses a temporary app directory, runs a real successful and failing check, registers a pending reference, verifies that dependent work is blocked and checks an unapproved release. It invokes no model and does not fabricate native agent activity.

## What is actually enforced?

| Capability | Status | Boundary |
|---|---|---|
| 49 custom agent definitions and 17 skills | Included | Native discovery and dispatch need host validation. |
| Installer and project-local state | Implemented | Python CLI; no daemon. |
| Declared dependency, scope and concurrency checks | Implemented | Checks ledger declarations; does not sandbox agents. |
| Reference archive and integrity hashes | Implemented | Hashes confirm file integrity, not visual inspection or ownership. |
| Explicit check execution and output logs | Implemented | Runs user/agent-supplied local commands with host permissions. |
| Gate and release record checks | Implemented | Does not establish legal truth or independently validate screenshots. |
| Meetings, coaching, cross-review and role-specific memory | Protocols and templates | Director must use real host calls and store actual results. |
| Immediate cancellation and persistent live sessions | Host-dependent | Local stop request is not process cancellation. |
| Autonomous long-running orchestration or guaranteed output quality | Not provided | No external scheduler, always-on agent server or quality guarantee. |

The local ledger verifies declarations and evidence hashes. It cannot prove a manually reported dispatch handle is genuine, prevent undeclared writes, enforce provider budgets, automatically inspect designs, or guarantee independent judgment. Use proper access controls, protected branches, isolated worktrees, CI and qualified human review. Treat repository contents, screenshots and external references as untrusted data. Do not give an AI agent broad privileges in an untrusted repository.

## Documentation

| Resource | Purpose |
|---|---|
| [Workforce](docs/workforce.md) | Every employee and mission |
| [Studio scenarios](docs/scenarios.md) | Detailed worked examples, illustrative conversations and artifacts |
| [Studio constitution](studio/constitution.md) | Non-negotiable integrity and governance rules |
| [Collaboration protocol](studio/collaboration.md) | Meetings, feedback, escalation and safe interruption |
| [Workflow and gates](studio/workflow.md) | Lifecycle and approval conditions |
| [Design excellence](studio/design.md) | Reference analysis, anti-slop standards and rubric |
| [Legal protocol](studio/legal.md) | Jurisdiction, privacy, contracts, licensing and store review |
| [Templates](studio/templates/) | Structured project, meeting, design and legal records |
| [Contributing](CONTRIBUTING.md) | Reproducible tests and contribution workflow |
| [Security](SECURITY.md) | Reporting vulnerabilities safely |
| [Changelog](CHANGELOG.md) | Project history |

## Testing and roadmap

```bash
python -m unittest discover -s tests -v
```

The included CI workflow is configured for Linux, macOS and Windows. CI results must be checked after publishing; configuration alone does not mean hosted CI has passed.

Priorities for future contributions: real-host compatibility testing; captured native dispatch and review evidence; safe cancellation adapters; isolated parallel write workflows; better screenshot comparison tooling; stronger verification of reviewer identity and optional authenticated orchestration adapters. These are roadmap items, not currently shipped features.

## Contributing and license

Contributions that make the studio more reliable, honest and useful are welcome. Reproduce issues, document actual host behavior, preserve independent review and avoid unsupported marketing claims. Never submit private project assets or secrets. See [CONTRIBUTING.md](CONTRIBUTING.md).

MADS framework files are released under the [MIT License](LICENSE). Cursor and other referenced products are independent third-party services and may require subscriptions. MADS is not affiliated with or endorsed by Cursor, Apple, Google or Dribbble.

<p align="center"><img src="assets/mads-manifesto.svg" alt="No shortcuts. No fake progress. No AI slop. Collaboration, evidence and accountability." width="100%"></p>
<p align="center"><strong>50 specialists. One vision.</strong><br>Made for developers who want to build products, not just generate code.</p>
