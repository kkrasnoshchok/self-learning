# Fullstack AI Engineer: learning goals

Status: **approved** (revision 4)

## Goal
Grow from a strong React / React Native / Next.js frontend engineer (5 years) into a universal senior full-stack engineer who understands and can build web and mobile products end to end (architecture, backend, databases, reliability, scaling, observability, analytics), then add an applied-AI layer, so that I can pass mid/senior full-stack interviews, later applied AI / AI product / FDE AI engineer interviews, and ultimately build my own (possibly AI-first) product solo.

## Motivation
Job switch and career growth: move from frontend into senior full-stack and later applied AI / AI product / FDE roles, and gain the ability to build my own product.

## Intended applications
- Applying first for senior full-stack, tech lead, team lead and CTO roles that need end-to-end engineering expertise
- Applying later for applied AI engineer, AI product engineer and FDE AI engineer roles
- Building my own product (possibly AI-first) end to end

## Target competencies (outcomes, not yet a curriculum)
- Design and build backend services and APIs for web and mobile clients
- Model data and work with databases in depth (schema design, queries, indexing, transactions, consistency)
- Design system architecture for web and mobile products and reason about trade-offs
- Scale products and keep them reliable (caching, queues, load, failure handling)
- Instrument products with logging, monitoring, tracing and product analytics
- Deploy and operate products in production (infrastructure, CI/CD, environments)
- Integrate an AI layer into products (LLM features, retrieval, agents, evaluation)
- Pass senior-level full-stack and system design interviews

## Practical outcomes
- Portfolio projects built during the program, drawing on the learner's own product ideas
- At least one end-to-end product the learner can build alone, optionally AI-first

## Success criteria
- Pass all stages of a senior engineer interview loop (coding, system design, behavioral) for a full-stack role, later for an applied AI role
- Deploy 5 portfolio projects, each with a backend, database, logging/metrics, CI/CD and a load test with a stated numeric target (e.g. p95 latency under X ms at Y rps)
- Ship at least one AI project where quality is measured end to end: LLM evals plus measured frontend and backend metrics, not judged by eye

## Learner profile
Prior experience:
- 5 years of web and mobile frontend: React, React Native, Next.js (strong)
- Backend: Next.js API routes, Node, Express, NestJS
- Databases: Postgres via Prisma ORM, also Nexus; Firebase and Supabase lightly; hand-written SQL rarely
- Docker and CI/CD: basic understanding, has set up CI/CD before
- Cloud (AWS/GCP): none
- AI: has called LLM APIs and built chat features; no RAG, no agents

Initial knowledge gaps:
- Holistic, end-to-end system understanding
- Backend depth
- Senior-level depth in mobile and frontend
- Hand-written SQL and database internals
- Cloud infrastructure (AWS/GCP)
- Applied AI: RAG, agents, evaluation

Diagnostics:
- SQL: top-5 users by order total in the last 30 days (join + aggregate + date filter) -> Could not write it; no JOIN, GROUP BY or SUM. Self-reported: rarely writes SQL by hand
- Indexes: why an index speeds up WHERE email = ? on 10M rows and what it costs -> Did not know what an index is
- Transactions: two concurrent debits on one balance -> Partial: named the lost-update problem and isolation levels; did not mention row locks (SELECT FOR UPDATE), atomic UPDATE or optimistic locking
- Caching: stale user profile in Redis after a name change -> Did not know cache invalidation strategies
- Async work: email + 5s avatar generation after sign-up -> Answered from the client side (loading state, polling); no background job queue or worker concept on the backend
- Scaling: 3 instances behind a load balancer; in-memory sessions -> Knew horizontal scaling in principle; did not identify statelessness or the shared-session problem
- Observability: logs vs metrics vs traces for intermittent slowness -> Partial: good instinct to clarify the symptom; reasonable on metrics; confused traces with error logs
- React Native list of 2000 items lags on scroll -> Solid: virtualization, memoization, heavy item render, heavy scroll handlers causing re-renders; did not name profiling tools
- RAG: what it is and why not put everything in the prompt -> Partial: correct expansion and retrieval + LLM idea; did not cite context-window limits, cost or latency
- Evals: how to tell a new prompt version is better -> Correct core idea: a golden dataset to measure against; no detail on metrics or graders

## Constraints and preferences
- Hours per week: 2.5
- Depth: deep
- Pace: intensive
- Deadline: none
- Preferred methods: Learn by building portfolio projects, using the learner's own product ideas, with theory alongside
- Other: hours_per_week counts lessons only (3 x 45 min); portfolio project work comes on top
- Other: Depth goal: strong professional level, including database internals and distributed systems

Global learner preferences (`learner/preferences.yaml`) apply on top of these and are not copied here.

## Assumptions
- This program replaces the existing ai-product-engineer draft program; the learner wants nothing done with that program for now
- Full-stack competencies come first; the AI layer builds on them later in the program
- Voice-transcribed answers were read as: Docker and CI/CD basic, AWS/GCP none

## Open questions
- [ ] Target dates for applying to senior full-stack / lead roles and later to AI roles. Learner wants to compute them once the curriculum exists.
- [ ] Weekly hours for portfolio project work on top of lessons (needed to estimate timelines under the intensive pace).

## Approval
Approved revision 4 on 2026-11-29: "Да, утверждаю"

The curriculum (competency graph) has not been generated yet.
