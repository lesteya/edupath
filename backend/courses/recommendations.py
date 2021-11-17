"""Skill-path prerequisite validation and next-course recommender."""

from typing import Dict, List, Set

SKILL_PATHS: Dict[str, List[str]] = {
    "python-backend": ["python-basics", "django-internals", "postgresql-tuning", "async-apis"],
    "frontend-react": ["typescript-core", "react-patterns", "state-architecture", "web-performance"],
    "fullstack-web": ["python-basics", "django-internals", "typescript-core", "react-patterns"],
}


def get_next_recommended_courses(*, track: str, completed_slugs: Set[str]) -> List[str]:
    ordered = SKILL_PATHS.get((track or "").strip().lower(), [])
    return [slug for slug in ordered if slug not in completed_slugs]


def compute_track_completion(*, track: str, completed_slugs: Set[str]) -> float:
    ordered = SKILL_PATHS.get((track or "").strip().lower(), [])
    if not ordered:
        return 0.0
    done = sum(1 for slug in ordered if slug in completed_slugs)
    return round((done / len(ordered)) * 100.0, 1)


def missing_prerequisites(*, course_slug: str, prerequisites_map: Dict[str, List[str]], completed_slugs: Set[str]) -> List[str]:
    required = prerequisites_map.get(course_slug, [])
    return [req for req in required if req not in completed_slugs]
