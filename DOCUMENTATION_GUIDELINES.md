# DevOps Lab Documentation Guidelines

## Purpose

This is a practical learning guide for B.Tech III-I DevOps Lab students.

The existing manual/documentation is the baseline.

## Core Principle

PRESERVE → REFINE → EXTEND ONLY WHEN REQUIRED.

Do not rewrite an existing experiment unnecessarily.

Preserve:
- experiment numbering
- existing flow
- terminology
- learning progression
- valid concepts
- valid commands
- valid examples
- dependencies between experiments

Only change documentation when required for:
- correctness
- student understanding
- practical execution
- verification
- an intentional evolution of the implementation

## Learning Style

Keep documentation practical and beginner-friendly.

For a newly introduced concept, explain briefly:
- what it is
- why it is needed here
- how it is used in this experiment

Then move to the practical work.

Do NOT turn the manual into textbook-style theory.

Students should understand:
- What am I doing?
- Why am I doing it?
- What should I type/do?
- What should I see?
- How do I verify it?

## Practical Steps

Where relevant, include:
- prerequisites
- setup
- commands
- implementation
- expected output
- verification
- basic troubleshooting

Do not add unnecessary sections simply for completeness.

## Screenshots

Use screenshots only when they provide genuine instructional value.

Good examples:
- important installation results
- GUI configuration
- application output
- meaningful terminal verification
- Jenkins build results
- Docker results
- Kubernetes results
- Selenium results

Do not add screenshots just for decoration.

Never invent screenshots.

If a screenshot is required but has not yet been captured, identify the
required screenshot clearly so it can be captured during practical execution.

Place screenshots near the relevant step and give them a short caption.

## Code

Include code when it is necessary for learning or implementation.

Avoid repeatedly pasting complete source files when they have already been
introduced.

For small changes, show only the relevant code.

Never document code or features that do not exist.

## Verification

Every experiment should have a practical verification point.

Prefer:

Action → Expected Result → Verification

Expected output must reflect actual tested behavior or be clearly identified
as expected output.

## Application Evolution

The event registration application is reused across the experiments.

Do not unnecessarily replace or redesign it.

When it evolves, document the evolution clearly.

Example:

Experiment 01:
HTML/CSS/JavaScript
→ Flask
→ SQLite

Later experiments should build on the resulting application where appropriate.

Do not duplicate large explanations unnecessarily.

## Accuracy

Before modifying documentation:
1. Inspect the existing documentation.
2. Inspect the current implementation.
3. Compare the two.
4. Identify discrepancies.
5. Make only the required documentation changes.

Never fabricate:
- commands
- outputs
- features
- configurations
- screenshots
- test results

If documentation and implementation disagree, investigate the discrepancy
before changing anything.

## Scope

Do not introduce technologies merely to make an experiment look advanced.

Keep technologies within their appropriate experiments.

Do not unnecessarily move content between experiments.

## Consistency

Across Experiments 01–12:
- use consistent terminology
- keep explanations concise
- use practical commands
- provide useful expected outputs
- provide meaningful verification
- avoid unnecessary repetition

The final result should feel like one coherent lab guide.

## Final Review

Before considering an experiment documentation complete:

1. Verify it against the actual implementation.
2. Verify commands and paths.
3. Verify expected outputs.
4. Determine whether screenshots genuinely help.
5. Remove unnecessary repetition.
6. Confirm the original experiment flow was preserved.
7. Confirm later experiment dependencies were not unnecessarily disturbed.

IMPORTANT:
The goal is not to rewrite the manual.

The goal is:

Existing experiment
→ preserve
→ clarify
→ update where required
→ add practical verification
→ add useful screenshots only when needed
→ final student-ready documentation.
