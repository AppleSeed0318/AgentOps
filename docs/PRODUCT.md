# Product notes

## Product promise
A single workspace to understand agent behavior, test it against known expectations, constrain risky actions, and learn from outcomes.

## Primary user
An engineering lead or platform engineer responsible for AI agents used by a software team.

## Main workflow
1. Create an agent for a bounded task.
2. Provide relevant company context (future connector capability).
3. Define constraints and acceptance checks.
4. Run the agent against a test input.
5. Inspect the execution trace and evaluation score.
6. Record human feedback and use it to improve the test suite.

## UX principles
- Show execution status and reliability signals before decorative metrics.
- Keep traces inspectable and explain what the agent did.
- Make demo mode explicit; never imply an external action happened when it did not.
- Keep high-impact actions behind approval in future production integrations.
