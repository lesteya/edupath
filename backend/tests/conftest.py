import pytest
from django.contrib.auth import get_user_model

from courses.models import Course, Lesson, Module

User = get_user_model()


@pytest.fixture
def instructor(db):
    return User.objects.create_user(username="prof", email="prof@edupath.dev", password="Password123!")


@pytest.fixture
def student(db):
    return User.objects.create_user(username="learner", email="learner@edupath.dev", password="Password123!")


@pytest.fixture
def sample_course(db, instructor):
    course = Course.objects.create(
        slug="django-internals",
        title="Django Internals",
        level=Course.LEVEL_INTERMEDIATE,
        instructor=instructor,
        is_published=True,
    )
    mod = Module.objects.create(course=course, title="ORM & Transactions", position=1)
    Lesson.objects.create(module=mod, slug="querysets", title="Lazy QuerySets", position=1)
    Lesson.objects.create(module=mod, slug="locking", title="Row Locking", position=2)
    return course
