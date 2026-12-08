# Phase 7 acceptance report

Date: 2026-10-29. Baseline: commit `4b9df5c` on `main`, clean working tree before Phase 7. Synthetic fixtures use temporary directories; no real learning program was created. This is a validation report, not a scientific evaluation of teaching efficacy.

## Results

| Check | Status | Evidence and scope |
|---|---|---|
| Existing suite, baseline | PASS | `make test`: 258 tests, 0 failures. |
| Full suite with Phase 7 integration test | PASS | `make test`: 259 tests, 0 failures. |
| Repository strict validation | PASS | `python3 scripts/los.py validate --strict`: 0 errors, 0 warnings. |
| Synthetic end-to-end integration | PASS | `tests/test_phase7_journey.py` uses the temporary onboarding/design fixture, approves and activates a curriculum, starts a lesson, records instruction, commits a rubric-backed independent assessment, completes two lessons, runs a delayed review and checks progress and strict validation. The fixture covers source registration and prerequisites. It does not constitute interactive tutoring. |
| Incomplete onboarding, plan resumption, revisions, invalid approvals, bad sources | PASS | Existing isolated onboarding and design tests exercise these cases; they are not a live multi-conversation walkthrough. |
| Duplicate submission/commit, interrupted closure and rebuild, concurrent log appends, cross-program isolation | PASS | Existing deterministic reliability and lifecycle tests. Coverage does not prove every concurrent operation is safe. |
| Fresh persisted context and size constraints | PASS | Existing lifecycle/context tests copy persisted files to a fresh temporary root, check handoff, exclusions and size behavior; the new journey checks a subsequent lesson and private answer exclusion. These are process/fixture checks, not a genuinely separate live tutoring conversation. |
| Genuine Session A -> Session B tutoring isolation | NOT TESTED | No two live tutoring conversations were run against the same isolated synthetic program. A fresh thread has filesystem access; test it separately from conversational history. |
| Codex Desktop interface | PASS | This Phase 7 task itself ran in Codex Desktop with interactive tool use. This establishes app access only; automatic project-instruction loading, natural-language lesson lifecycle and fresh tutoring remain NOT TESTED. The instructions for this task were supplied explicitly in the user message. |
| Claude Desktop Code interface | PASS | Opened a new project session, submitted a read-only request and observed a response describing `CLAUDE.md`, `AGENTS.md`, three custom agents and available commands. Project selection, instruction recognition and multi-turn interaction were observed. No lesson lifecycle was run in the GUI. |
| Codex role delegation | PASS | Actual `curriculum_designer`, `researcher`, and `examiner` subagents returned relevant synthetic structured output and were instructed not to write or browse. This verifies this host's role delegation; it does not establish automatic discovery of the repository `.codex/agents` files or end-to-end workflow integration. |
| Claude examiner delegation | PASS | In the fresh Claude Code session, the UI showed an agent run and a subsequent message reporting a returned draft and withheld rubric. The draft was not submitted to the assessment CLI. Its question expanded the requested synthetic ordering into an extra embedding-model topic. |
| Claude curriculum designer and researcher delegation | NOT TESTED | Agent availability was reported in the GUI, but those roles were not actually invoked there. |
| Cross-provider shared state | PASS | Synthetic CLI journey switches provider labels across the same files and verifies the resulting lifecycle and progress. This is not a live Codex-to-Claude handoff. Both configurations reference shared project protocols; their provider configuration files remain separate. |
| Cross-provider live handoff | NOT TESTED | No live lesson was created by one desktop and resumed by the other. |
| Pedagogy and assessment secrecy | NOT TESTED | Synthetic deterministic checks cover answer-key exclusion and evidence rules. Active recall, adaptive explanations, scaffolding, learner error handling, and feedback quality were not observed in a real interactive lesson. The examiner draft is a limited role-output check only. |
| Corrupted or missing state | PASS | Existing tests detect drift or corruption and rebuild derived evidence; this does not cover every possible corruption or missing authoritative file. |
| Complete GUI acceptance and natural-language usability | NOT TESTED | The two short GUI checks above do not cover onboarding, lesson pause/resume, closure, errors, or review in either desktop. |

## Findings and changes

- Earlier quick-start and provider guides described a direct scaffold and legacy lesson `context`/`close` commands as the primary workflow. Updated the README and provider guides to point to the lifecycle, and added `docs/quickstart.md` for the approval-first learner flow.
- Added a synthetic integration test linking the approved design fixture to structured assessment and delayed review. It uses explicit objective `a:o1`: the assessment default `a:overall` is not valid for this generated curriculum, so callers should include the curriculum objective as prescribed by protocol 09.
- **Concurrency limitation:** assessment and review operations use a per-program lock, and concurrent log appends have a test. Onboarding, curriculum design, and lesson lifecycle operations do not use that lock. Concurrent writers for the same program are therefore not established as safe; use one active writer per program. Conversation conflict checks are not a substitute for locking simultaneous operations.
- Codex subagent read-only behavior is instruction-based, not an enforced sandbox boundary. The CLI's private assessment key is a procedural boundary for the tutor, not protection from a process that can read files.
- No product code was changed; no defects were asserted solely from untested GUI behavior.

## Manual desktop acceptance checklist

Use a disposable synthetic program in a separate copy of the repository. Ensure only one tutor writes to that program. Keep actual learner records untouched.

1. In each desktop, open the copy in a genuinely new conversation. Verify project instructions and custom agents are loaded; ask to start onboarding in natural language without giving CLI syntax. Pause partway, start another conversation, resume and explicitly approve.
2. Approve a synthetic research plan, register explicitly fictional sources, review and activate a two-competency curriculum. Verify approval and source errors are understandable.
3. In Codex, start a lesson, request a recall item, answer independently, make an error, observe feedback and scaffolding, then close with a handoff. Do not inspect the private rubric before submission.
4. Start a genuinely new Claude conversation on the same copy. Without pasting or accessing the original conversation, verify status, handoff, misconception, curriculum revision and next objective. Confirm the brief excludes transcripts and unrelated program content and remains within its reported size limit. Pause and resume, then reverse providers in another run.
5. Execute a due review and inspect the progress report. Verify that only valid independent evidence changes the relevant mastery and that the learner did not need internal IDs.
6. Invoke each provider's curriculum designer, researcher, and examiner in appropriate stages. Check actual tool calls, inputs, results, errors and lack of unauthorized writes; availability alone is insufficient.

## Recommendation

**NO-GO for Phase 8 as full acceptance.** Software baseline and synthetic integration are green, but actual fresh-conversation tutoring, live cross-provider handoff, most GUI workflows and pedagogical quality remain unverified. Complete the checklist before treating both desktop integrations as accepted. Until synchronization is expanded and tested, keep a single writer per program.
