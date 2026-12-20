---
schema_version: 1
program: ai-product-engineer
lesson: 2
date: 2026-11-10
title: "Lesson 2: Use SELECT FOR UPDATE (and weaker modes) or atomic conditional updates to prevent lost updates, and explain th"
outcome: completed
competencies_covered:
  - locking-and-constraints
next_focus:
  - locking-and-constraints
session: lesson-002
objectives:
  - "locking-and-constraints:row-locks"
assessment_status: logged
curriculum_revision: 2
---

# Lesson 2

## Summary

Lesson 2 on row locks for lost updates in Postgres (Read Committed): SELECT FOR UPDATE with re-check on the fresh value, atomic conditional UPDATE, what blocks, deadlocks from opposite lock order, and the trade-off against higher isolation. Independent evidence: practice 0.55 (stock decrement) during teaching, then rubric-backed asm-004 (workshop seats) 0.61.

Objective: `locking-and-constraints:row-locks` (pinned curriculum r2), selection: auto.

Concepts explained: Atomic conditional UPDATE (WHERE balance >= n): second statement waits on row lock, re-checks WHERE on Read Committed, returns UPDATE 0; app must check affected rows (explained); SELECT FOR UPDATE: row lock held to end of tx, plain SELECT does not wait; lock does not enforce the invariant, app must re-check on the fresh value (explained); Trade-off: locks make conflicting txs wait (usually no retry) vs RR/Serializable abort with 40001 and retry (explained); Consistent lock ordering (lower id first) prevents wait cycles; Postgres detects deadlock after deadlock_timeout and aborts one tx with 40P01; app retries whole tx (explained); Sort items in application before BEGIN; lock, re-check on fresh value, write; ROLLBACK on business failure (worked-example)

Learner attempts (assistance recorded; assisted is not independent):

- Recall: anomaly and minimal level for double debit; app reaction. Anomaly misnamed (non-repeatable read, is lost update); RR and 40001 correct; said show retry to user instead of automatic bounded whole-tx retry -> partial, assistance none
- Diagnostic: literal-write read-check-write on RC, two clients. Predicted -60 (is 20, lost update; repeats lesson-1 literal vs relative slip); proposed a check before update, which already existed -> incorrect, assistance none
- Predict atomic conditional update under concurrency. Wait + re-check correct; final balance said 0 (is 20, second gets UPDATE 0) -> partial, assistance explained
- Predict SELECT FOR UPDATE flow. Wait and fresh read correct; ignored app-side check (-60); my placeholder was ambiguous -> partial, assistance explained
- Cross transfers 1->2 and 2->1 with FOR UPDATE. Identified mutual waiting (deadlock); missed Postgres detection/abort (40P01) and lock ordering fix -> partial, assistance none
- Independent: multi-product stock decrement on RC; anomaly, fix, what blocks, deadlock risk. Lost update named; FOR UPDATE idea ok; no re-check on fresh value; 'what blocks' unanswered; ordering started, not finished. Logged 0.55. -> partial, assistance none
- Rewrite fixed pseudocode for the same item. Dropped FOR UPDATE, SORT misplaced in SQL, no loop. -> partial, assistance explained
- Explain-back: FOR UPDATE vs lost update, ordering vs deadlock. Correct in own words; omitted retry on 40P01 and that every code path must use the same order. -> correct, assistance worked-example
- Independent assessment asm-004 (workshop seats): lost update, FOR UPDATE rewrite, atomic conditional UPDATE, what blocks, two-row deadlock, locks vs isolation trade-off. Score 0.61 (asm-003 voided for a rubric regex bug, reissued verbatim). -> partial, assistance none
- Reflection after feedback: restate the atomic conditional UPDATE fix and how TS detects sold out -> correct, assistance explained

## Handoff

Learner now writes a correct FOR UPDATE rewrite (lock on read, check on locked value, throw to roll back) and names lost update and deadlock, and sorts ids for a consistent lock order. Gaps from asm-004: atomic UPDATE needs a WHERE guard (seats_left > 0), and failure shows up as 0 affected rows, not an error (corrected in reflection, not re-tested); Postgres aborts one deadlocked tx with 40P01 and the app must automatically retry the whole tx with bounded attempts; locks make the loser wait (latency, deadlocks) while RR/Serializable abort it with 40001 plus whole-tx retry. Learner answers in Russian by voice; regex rubrics must accept Russian transliterations and must be wrapped for fullmatch ((?is).*(?:...).*). CHECK constraints and advisory locks are not yet taught.

- Next action: Start the next lesson in a new session. Open with retrieval on the three asm-004 gaps (0-row atomic UPDATE, 40P01 + automatic retry, locks vs isolation trade-off), then continue locking-and-constraints with CHECK/unique constraints and a retry wrapper (the planned Prisma duplicate-transfer exercise).
- Open misconception (locking-and-constraints): Confuses literal write (SET balance = 20) with relative decrement; expected -60 from literal write
- Open misconception (locking-and-constraints): Thinks the app should show the user a retry button instead of automatically retrying the whole transaction
- Open misconception (locking-and-constraints): Treats SQL and application code as one language; unclear that sorting and business checks live in the app
- Open misconception (locking-and-constraints): Believes an UPDATE whose WHERE guard fails raises an error rather than affecting 0 rows (corrected in feedback; reflection correct, not independently re-tested)
- Open misconception (locking-and-constraints): Unaware Postgres detects deadlocks and aborts one tx with 40P01; retry stated hesitantly, not as automatic whole-tx retry
- Open misconception (locking-and-constraints): Sees row locks as cost-free vs higher isolation; misses waiting/latency/deadlock cost and that RR/Serializable losers abort with 40001
- Open question: Deadlock handling: Postgres detects and aborts one tx with 40P01; consistent lock ordering fix not yet produced by learner
- Open question: Independent rubric-backed assessment owed; constraints (CHECK) and advisory locks not yet covered; literal vs relative write and automatic retry still to be re-tested independently
- Open question: Re-test independently: atomic UPDATE with WHERE guard + 0-row check; 40P01 handling with automatic bounded whole-tx retry; locks-vs-isolation trade-off. CHECK constraints and advisory locks not yet covered.
- Assessment events for this lesson: logs/assessments.jsonl:4, logs/assessments.jsonl:5
