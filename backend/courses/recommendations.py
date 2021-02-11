"""Skill-path prerequisite validation and next-course recommender."""

from typing import Dict, List, Set

SKILL_PATHS: Dict[str, List[str]] = {
    "python-backend": ["python-basics", "django-internals", "postgresql-tuning", "async-apis"],
    "frontend-react": ["typescript-core", "react-patterns", "state-architecture", "web-performance"],
    "fullstack-web": ["python-basics", "django-internals", "typescript-core", "react-patterns"],
}
