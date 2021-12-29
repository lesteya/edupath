# Quiz Grading Engine

## Partial Credit Scoring

Multi-choice questions award partial credit proportional to `max(0, hits - wrong) / len(correct_ids)`,
discouraging random checkbox guessing while rewarding partial mastery.

## Certificate Gating

`check_certificate_eligibility` verifies both 100% lesson completion and passing submissions
across every module quiz prior to generating a signed `EP-<SLUG>-<ID>` serial number.
