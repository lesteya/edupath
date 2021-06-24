# Quiz Grading Engine

## Partial Credit Scoring

Multi-choice questions award partial credit proportional to `max(0, hits - wrong) / len(correct_ids)`,
discouraging random checkbox guessing while rewarding partial mastery.

