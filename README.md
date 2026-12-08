# Learning OS

A domain-agnostic, local-first, multi-agent learning environment. The repository is the memory;
a desktop coding agent (Claude Desktop Code tab or Codex Desktop) is the tutor; every lesson is a fresh conversation.

- **No hardcoded subject.** The engine ships protocol, schemas, and tooling. Competencies exist only in each program's `program.yaml`.
- **Many independent programs** under `programs/<id>/`, each with its own mastery and progress.
- **Global preferences** (`learner/preferences.yaml`) are separate from program state.
- **Subscription desktop agents only.** No API calls, keys, servers, or web UI. Tooling is offline, stdlib-only Python 3.
- **File-first.** Markdown for instructions and educational documents, YAML for config and state, JSONL for the append-only assessment log.
- **Evidence over exposure.** Mastery comes from independent, rubric-backed assessments and delayed reviews, not from teaching; see `docs/assessment.md`.
- **Fresh context per lesson.** A lesson sees only a generated *context pack*, never old conversations.

## Quick start

Open this folder in Codex Desktop or Claude Desktop Code and tell the tutor: “Onboard me to a new learning program about [goal].” Follow the approval steps before starting a lesson. The tutor runs the commands; you do not need to memorize them.

See [docs/quickstart.md](docs/quickstart.md) for setup, research, lessons, assessments, reviews, and recovery. For technical checks, run `python3 scripts/los.py validate --strict` and `make test`.

## Layout

```
AGENTS.md  CLAUDE.md          agent entry points (Codex / Claude)
engine/                       subject-agnostic, read-only during lessons
  protocol/                   how lessons run (Markdown)
  schemas/                    data contracts (YAML)
  templates/                  program + lesson-record scaffolds
learner/preferences.yaml      GLOBAL preferences
programs/<id>/                one program: definition, materials, lessons, log, derived state
archive/                      gitignored; raw transcripts; never read by agents
scripts/                      los.py CLI + learning_os package (validate, context, log, rebuild)
tests/                        unittest suite + fixtures (abstract placeholder program)
docs/                         architecture, data formats, per-agent guides
adapters/ .claude/commands/   thin optional shortcuts
```

## From goal to curriculum

`onboarding` (protocol 06) -> `research` (plan, review, sources) -> `curriculum` (competency map, personalization, review, approval, activation), protocol 07. Claude: `/research <id>`, `/curriculum <id>`; Codex: the matching prompts in `adapters/codex/prompts/`.

## The lesson loop

```
new conversation -> lesson status/next/start -> lesson brief -> teach, lesson note, assess (los.py log) -> lesson pause | complete -> end conversation
```

Lifecycle, planning, context limits and verification status: [docs/lessons.md](docs/lessons.md). Details: [docs/architecture.md](docs/architecture.md) · [docs/data-formats.md](docs/data-formats.md).

## Requirements

Python 3.10+ and git. Nothing to install.
