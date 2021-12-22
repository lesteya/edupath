# Cohorts, Drip Scheduling, and Coding Labs

## Cohort Releases

Instructors group students into time-boxed `Cohort` workspaces with seat limits and weekly
`ModuleRelease` schedules. Submissions within 2 days past due date are classified under
the `grace_period` policy before being marked `late`.

## Coding Lab Evaluation

`labs/evaluator.py` normalizes CRLF/trailing whitespace and enforces per-lab runtime
ceilings (`time_limit_ms`) when aggregating visible and hidden test cases.
