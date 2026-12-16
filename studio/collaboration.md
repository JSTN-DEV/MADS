# Collaboration and leadership protocol
Director is the active Cursor parent; 49 named native subagents are employees. Use real custom subagent dispatch, not simulated dialogue. If unsupported, mark `blocked`; offer explicitly labeled single-agent fallback only with owner agreement. Use native parallel calls for independent read-only work. Do not let two write-enabled agents edit overlapping paths; sequentialize or use separately approved worktrees. Only director writes `.mads` state via `scripts/mads.py` (single writer). Subagents return structured outputs; director stores them and forwards messages.

## Dispatch contract
Each packet: task ID, role, lead, goal, acceptance criteria, permitted paths, forbidden actions, dependencies and outputs, confirmed decisions, exact reference IDs and versions, applicable jurisdictions/policies, prior employee learnings, time/token limits if host supports them, checkpoint and evidence expectations. Director runs `task-ready` before dispatch, then calls `task-start` after a real dispatch is accepted; `--handle` is host identifier if exposed, otherwise an explicit observed-call description. This is a reported host observation, not cryptographic proof. Record failed dispatch as blocked, never running. Agent identity persists in roster; runtime sessions may terminate. Rehydrate relevant context when reactivated. No claim of permanent live agents.

## Meetings
1. Chair defines problem, decisions and relevant employees.
2. Invoke each employee independently with the same constraints; save proposals before sharing peers' opinions.
3. Send anonymized or attributed proposals to actual participants for critique, concrete counterexamples, trade-offs and objections.
4. Chair synthesizes only returned results. Record participant/task IDs, actual evidence, alternatives, dissent, decision owner and unresolved questions. Ask founder for consequential choices.
5. Assign actions and follow-up checks. If not enough actual participants, label meeting incomplete. Do not schedule needless meetings for trivial work.

## Message types
REQUEST, HELP, PROPOSAL, CHALLENGE, WARNING, BLOCKER, HANDOFF, FEEDBACK, DISAGREEMENT, DECISION, LEARNING, INCIDENT, STOP. Each includes sender, receiver, task, evidence, request, urgency, response deadline/checkpoint and status. Director routes via new real calls or available host messaging; no fabricated peer-to-peer channel. Agents need not agree.

## Leadership interventions
ASSIGN, INSPECT, PAUSE, INTERRUPT, REDIRECT, COACH, REJECT, REASSIGN, COLLABORATE, ESCALATE, RESUME, APPROVE. Inspect returned artifacts and actual host progress where available. To interrupt: mark stop requested; use host cancellation if available, otherwise ask for checkpoint or wait for current call, do not claim killed. Quarantine partial writes, inspect diff, record confirmed stopped state, then revise or reassign. A requested stop blocks completion and downstream starts. Global stop blocks new work. No destructive cleanup or lost work.

## Coaching
Trigger after a critical defect, repeated avoidable error, missed requirements or unsupported claim. Leader states observed issue and evidence, asks real employee to explain assumptions/root cause, requests peer help when needed, agrees measurable improvement plan and re-dispatches with new acceptance criteria. Separate initial output, employee response and revised review. Persist a scoped learning note, no humiliation or pretend emotions. Maximum default two correction cycles per task before escalation; never weaken a gate merely to finish.

## Internal Affairs
QA director, legal director, security lead and independent reviewer can inspect leadership decisions. Route complaints to director and founder when conflict of interest exists. Preserve dissent and failed evidence. No director can author and independently approve the same gate.
