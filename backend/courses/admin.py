from django.contrib import admin

from .models import Course, Enrollment, Lesson, Module


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("slug", "title", "level", "instructor", "is_published", "created_at")
    list_filter = ("level", "is_published")
    search_fields = ("slug", "title")


@admin.register(Module)
class ModuleAdmin(admin.ModelAdmin):
    list_display = ("course", "title", "position")


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ("module", "slug", "title", "kind", "duration_minutes", "position")
    list_filter = ("kind",)


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ("student", "course", "status", "enrolled_at", "completed_at")
    list_filter = ("status",)
