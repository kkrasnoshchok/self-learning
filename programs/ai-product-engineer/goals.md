# AI Product Engineer: learning goals

Status: **approved** (revision 8)

## Goal
Become an AI-native full-stack product engineer who can independently design, build, ship and operate scalable web/mobile products and multi-agent AI systems.

## Motivation
Sees an industry-wide skill shift and wants to be ahead of it; deliberate career move, accepting possibly lower initial pay.

## Intended applications
- Side projects, freelancing and consulting.
- Employment on AI-native teams.
- Own products in the future.

## Target competencies (outcomes, not yet a curriculum)
- Full-stack engineering: frontend web and mobile, Python and JavaScript backends, databases, Kubernetes, system design for scalable apps.
- Choose stack and language per project (incl. Go, Rust) and articulate the trade-offs.
- AI-native engineering: LLMs, RAG, agents, LangChain/LangGraph, evals, Hugging Face, spec-driven development (e.g. BMAD).
- Cloud-native delivery across the whole stack.

## Practical outcomes
- Design and build complex multi-agent systems for personal workflow and for enterprise use.
- Build a portfolio of AI-built projects within ~12 months.
- Turn own product ideas into good working products.

## Success criteria
- By roughly month 7 (~300-350 h): at least 2 deployed projects with AI functionality, each with automated tests, CI/CD and an eval set that measures answer quality; learner can defend the architecture and stack choices in a review.
- Passes independent (unassisted) assessments on core competencies: backend concurrency and data integrity, RAG, evals, production tool-calling, and baseline system design.
- By months 9-12: a multi-agent system with observability and measurable quality, and at least one backend project in Python.
- Can pass a mock system-design interview at mid/senior AI-engineer level, run inside the program.
- Real users are NOT required; technical depth and understanding of how the systems work take priority over promotion or adoption.

## Learner profile
Prior experience:
- CV-supported (not independently assessed): ~4.5 yrs React Native + React/TypeScript, currently Team Lead at Voxtronic (8 engineers, CI/CD test automation with Playwright, Azure DevOps, 5 apps delivered); previously Cowchain (Solana/EVM wallets, store releases), smartmove (RN app from scratch, Stripe, Firebase, Jest/RNTL), WERZ (GraphQL, Prisma/Nexus, Detox, AWS S3, 4x package-size reduction, mentoring).
- CV-supported: AWS certification (2020) and Azure certification (2024); BSc-equivalent via Open Source Society University (self-directed, not accredited). CV lists Node/Express as basic, Next.js, GraphQL, Postgres, Mongo, Firebase.
- Artifact-supported (Flowly, personal finance product, code skimmed not assessed): NestJS + Prisma (34 models) + Postgres backend, Dockerfile and docker-compose prod/staging with deploy scripts and nginx, Expo mobile app, Next.js admin and waitlist, second web backend. AI module has SSE run streaming with abort/cancel, tool-calling definitions (~900 lines), financial-context builders with token utils, quota reservation/settlement, memory manager, onboarding AI orchestrator. Only about 15 test files across the repo; backend self-notes 'fragile deployment setup'. Repo has AGENTS.md/CLAUDE.md, so AI-assisted authoring is likely; how much was designed and understood by the learner is unverified.
- Self-reported, unverified: AI work is 'basic' (OpenAI API chat with retries/edits, tried memory modules); no multi-agent, RAG, or evals experience stated; frontend-only for most of career.

Initial knowledge gaps:
- Backend concurrency and data integrity (transactions, locking, idempotency); demonstrated gap (Q1).
- Scalable system design and infrastructure (stateless services, shared stream state, load balancing, connection pooling, Kubernetes); demonstrated gap (Q3), self-described as new.
- RAG: no working knowledge, only awareness of the term (Q4).
- Evals and quality measurement of LLM systems: only generic 'logs and analytics' idea (Q4).
- Deeper LLM-agent engineering (loop limits, error feedback, tool security, cost control, multi-agent orchestration): shallow in Q2; multi-agent not assessed.
- Mobile performance diagnosis below first-hypothesis level (profiling tooling named vaguely, Android memory behavior unknown) (Q5b).
- Not assessed: Python, Go, Rust, Kubernetes/cloud depth beyond certifications, testing strategy, CI/CD for backends, security.

Diagnostics:
- Q1 backend/data: duplicate concurrent transfer requests (retry) on Nest/Prisma/Postgres; what goes wrong and how to make it correct. -> Identified the failure (double execution, balance goes negative) and the absence of idempotency/request-id protection. Could not name any mechanism (transactions, row locks, constraints, idempotency keys) or design a fix; stated explicitly that he does not know. Weak on concurrency/data-integrity; honest self-assessment.
- Q2/Q2b LLM fundamentals: tool-calling flow and production failure modes. -> Correct high-level loop: tool definitions with descriptions and parameter schema, model decides when to call, results fed back to the model in a loop, each tool call is another model call. Streaming/SSE, memory injection, system prompt and conversation context described correctly for Flowly. Did not state that the model emits a structured tool-call request and the server executes it (implied only). Failure modes shallow (tool returns invalid/empty data, loop breaks); no mention of loop limits, timeouts, error feedback to model, tool auth scoping, injection via tool output, cost/latency. Working practitioner-level understanding, not yet deep.
- Q3 infrastructure/system design: what breaks first at 50k users with thousands of concurrent SSE streams (in-memory per-process Subject), and how to scale. -> Self-described as completely new area. Named load balancing and a vague 'spawn multiple instances' idea; no recognition of in-process stream state, sticky sessions/pub-sub/shared stream store, connection limits, DB connection pooling, or horizontal scaling mechanics. Flagged security concerns (exposed secrets in code) unprompted, which is a good instinct but unverified. Gap in system design and scalable infrastructure.
- Q4 RAG/evals: design a support bot over 5,000 documents; measure error rate and prevent regressions. -> Has heard of RAG as fast search over existing documentation; no knowledge of how it works (no mention of chunking, embeddings, retrieval, grounding). For quality: proposed logs and analytics to locate failing stages; no notion of eval sets, metrics, regression testing. Not yet started in this area.
- Q5/Q5b React Native: laggy search over 2,000 transactions, Android OOM; hypotheses, measurement, architecture changes. -> Strong first hypotheses: list virtualization, memoization, search debounce, expensive filtering/sorting. Profiling answer vague (simulator FPS, DevTools, Expo DevTools, remembered a Meta profiling tool by feel, not by name); could not explain Android-specific OOM behavior; did not discuss JS vs UI thread cost, data structures or moving work off the render path. Solid practitioner baseline, depth below senior-expert on performance diagnosis. Evidence for the senior claim is moderate, not confirmed at depth by this single probe.

## Constraints and preferences
- Hours per week: 12
- Depth: working
- Pace: steady
- Deadline: none
- Preferred methods: project-based practice alongside fundamentals
- Other: Floor of 6 h/week in heavy work weeks.
- Other: Depth intent: job-applicable working level first (portfolio built in parallel), then breadth toward full-stack and multi-agent systems.
- Other: Lessons explained in Russian; technical terms, code and source materials in English.
- Other: Learner works full time as a team lead.
- Other: Planning estimate, not a commitment: ~470-670 total hours; first job-applicable threshold around 300-350 hours; to be refined after research.

Global learner preferences (`learner/preferences.yaml`) apply on top of these and are not copied here.

## Assumptions
- Success criteria and depth trade-offs are deliberately deferred until the baseline diagnostic shows what is feasible in 6-12 months (learner's proposal).
- Flowly is live but promoted to no one; no real users, so production-scale operational experience is not evidenced.
- Learner answers diagnostics by voice in Russian; the program language for lessons may be Russian or English (to confirm).

## Open questions
- [x] Measurable success criteria and depth priorities (agents vs backend/cloud vs frontend/mobile) after baseline is known. (blocking) -> Criteria drafted with the learner after the baseline diagnostic (see goal.success_criteria): job-applicable AI-engineering threshold by month ~7, full picture by months 9-12; real users explicitly not required; technical depth over adoption. Depth priority within areas is left to the curriculum design after research.
- [ ] How the 12 h/week split between guided lessons (45 min each) and independent practice/project time works (e.g. ~5 lessons plus ~8 h of project work).

## Approval
Approved revision 8 on 2026-10-30: "Отлично, да, утверждаю"

The curriculum (competency graph) has not been generated yet.
