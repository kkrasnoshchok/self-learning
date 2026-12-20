---
schema_version: 1
program: ai-product-engineer
lesson: 1
date: 2026-11-09
title: "Lesson 1: Explain lost update, write skew and non-repeatable read, and which isolation level prevents each in Postgres."
outcome: completed
competencies_covered:
  - relational-transactions-isolation
next_focus:
  - relational-transactions-isolation
session: lesson-001
objectives:
  - "relational-transactions-isolation:isolation-anomalies"
assessment_status: logged
curriculum_revision: 2
---

# Lesson 1

## Summary

Lesson 1 on isolation anomalies in Postgres. Learner ran two-session psql experiments for non-repeatable read, lost update and write skew across Read Committed, Repeatable Read and Serializable, then explained and applied the mapping. Independent evidence: booking-overlap quiz 0.6, explain-back 0.7, formal assessment asm-002 application item 0.94.

Objective: `relational-transactions-isolation:isolation-anomalies` (pinned curriculum r2), selection: auto.

Concepts explained: Isolation levels (Read Committed/Repeatable Read/Serializable), anomalies (non-repeatable read, lost update, write skew), serialization failure 40001 with schematic, and why not Serializable everywhere (explained, assistance level: explained); Write skew via on-call doctors; Postgres Repeatable Read raises 40001 only when the same row changed after snapshot; Serializable detects read/write dependencies (pivot) (explained); Retry of whole transaction on 40001 stated as the shared cost; learner to re-test independently (transaction-retry is a separate objective)

Learner attempts (assistance recorded; assisted is not independent):

- Diagnostic: two concurrent read-check-debit transactions, balance 100, debit 80; predict outcome and whether the transaction protects. Both succeed, initial-160, no protection; unsure why, no vocabulary for anomaly or levels. -> partial, assistance none
- psql two-session experiment: non-repeatable read on Read Committed (ran before predicting) -> correct, assistance explained
- Experiments: Repeatable Read snapshot (predicted 100/100/50 correctly, explained step 6 only partly); lost update on Read Committed (predicted final 20 correctly); lost update on Repeatable Read (guessed an error on concurrent update, correct; error 'could not serialize access due to concurrent update', final 20). Tutor explained levels and snapshot timing beforehand. -> correct, assistance explained
- Write skew experiment: predicted both doctors leave on Repeatable Read (correct, different rows, no conflict); ran Serializable and got 40001 'read/write dependencies' error, one doctor left. -> correct, assistance explained

## Handoff

Learner understands which level prevents which anomaly (RC none, RR non-repeatable read and lost update via 40001, Serializable write skew). Remaining gaps: the cost of Serializable is serialization failures (SQLSTATE 40001, sometimes with no real conflict) that need a whole-transaction retry with bounded attempts and backoff, not blocked UI slots; snapshot is taken at first query, not transaction start; conflict is per row, not per field. Earlier slips (Serializable needed for non-repeatable read; literal SET vs relative decrement) were corrected but only partly re-tested. Learner comes from Prisma and tends to conflate transaction with concurrency protection.

- Next action: Start the next lesson in a new session; cover retry on 40001 (transaction-retry objective) and SELECT FOR UPDATE as an alternative to higher isolation, and re-test the Serializable cost independently.
- Open misconception (relational-transactions-isolation): Believed transactions improve performance and reduce duplicates by themselves (from Prisma experience); conflates transaction with protection from concurrency.
- Open misconception (relational-transactions-isolation): Thought Serializable was needed to stop non-repeatable read (Repeatable Read suffices); thought -60 possible with a literal SET (confused literal write with relative decrement). Both corrected in dialogue, not yet independently re-tested.
- Open misconception (relational-transactions-isolation): Thinks the cost of Serializable is showing blocked time slots to users; actual cost is serialization failures (40001) needing whole-transaction retry plus overhead.
- Open question: Learner said Serializable is needed to prevent non-repeatable read; minimal level is Repeatable Read. To be tested next.
- Open question: Independent rubric-backed assessment of isolation-anomalies still owed; cost of Serializable (retry vs UI blocking) must be re-tested.
- Assessment events for this lesson: logs/assessments.jsonl:1, logs/assessments.jsonl:2, logs/assessments.jsonl:3
