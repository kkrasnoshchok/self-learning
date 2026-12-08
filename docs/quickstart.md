# Learning OS quickstart

## Setup

Install Python 3.10 or newer and Git. Sign in to Codex Desktop with your ChatGPT/Codex subscription, or to Claude Desktop with your Claude subscription and open its Code tab. Open this repository folder as a project. No API key, server, or third-party Python package is required. Allow the tutor to run the repository CLI and write to the active program when prompted.

The desktop integrations are subject to the acceptance limitations in [Phase 7](phase-7-acceptance.md). The tutor operates the CLI; the examples below are requests to the tutor, not commands you must memorize.

## From a goal to a program

1. In a new conversation, say: **“Onboard me to a new learning program about [goal].”** Give the tutor a program name or ID when asked. Answer its questions, review the proposed specification, and explicitly approve it. To stop partway, ask it to save progress; later say **“Resume onboarding for [program]”**.
2. In a new conversation, say **“Plan research for [program].”** Review and explicitly approve the research plan. Ask for research only when you want the Researcher to use the available web tools; unavailable sources and tools must remain marked as such.
3. In separate new conversations as the tutor directs, request competency discovery and curriculum design. Review the draft, ask for changes if needed, and explicitly approve the final revision and activation. Do not start a lesson before activation.

## Learn, assess, and review

- Start a **new conversation for each lesson**: “Start a lesson on [program].” The tutor selects or resumes an objective from persisted state. Ask to pause if you need to stop; in a later conversation say “Resume my lesson on [program].”
- During the lesson, say “Test my understanding.” Answer independently before seeing the rubric. Help or hints make the attempt assisted.
- Say “Close the lesson” when finished. The tutor records a handoff and refreshes derived progress. Start the next lesson in a new conversation; do not paste old chat transcripts.
- In a separate new conversation ask “What should I review today for [program]?” or “Start my review session for [program].” Ask “Show my learning progress for [program]” for the evidence-based report.
- Use one active writer per program. Do not run concurrent tutoring or design sessions on the same program.

## Troubleshooting

- **No program or objective:** confirm the program name and that onboarding and the curriculum revision were approved and activated.
- **Session already open or owned by another conversation:** ask the tutor to check status and resume or pause it; do not start a competing writer.
- **Stale approval:** review the changed revision and approve it again; do not reuse an earlier approval.
- **Research unavailable:** record the limitation and keep claims unverified; retry only when the appropriate tools are available.
- **Validation failure or interrupted operation:** ask the tutor to inspect the specific error and follow the relevant recovery protocol. Do not edit derived state or assessment log lines by hand.
- **Checks for a technical operator:** `python3 scripts/los.py validate --strict` and `make test`. These are software checks, not proof of desktop or tutoring behavior.

See [Codex](codex.md), [Claude](claude.md), [lessons](lessons.md), and [assessment](assessment.md) for details.
