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
