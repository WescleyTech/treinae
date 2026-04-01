from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User
from training.models import Course, Topic, Lesson, Attachment, Instructor, Enrollment, LessonProgress

# Re-registra o User para ter search_fields (necessário para autocomplete)
admin.site.unregister(User)
@admin.register(User)
class CustomUserAdmin(UserAdmin):
    search_fields = ['username', 'email', 'first_name', 'last_name']


@admin.register(Instructor)
class InstructorAdmin(admin.ModelAdmin):
    list_display  = ['name']
    search_fields = ['name']


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display  = ['title', 'instructor', 'created_at']
    search_fields = ['title']
    list_filter   = ['instructor']


@admin.register(Topic)
class TopicAdmin(admin.ModelAdmin):
    list_display  = ['title', 'course', 'order', 'created_at']
    search_fields = ['title']
    list_filter   = ['course']


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display  = ['title', 'topic', 'order', 'created_at']
    search_fields = ['title']
    list_filter   = ['topic__course']


@admin.register(Attachment)
class AttachmentAdmin(admin.ModelAdmin):
    list_display  = ['name', 'lesson', 'created_at']
    search_fields = ['name']


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display        = ['user', 'course', 'enrolled_at']
    list_filter         = ['course']
    search_fields       = ['user__username', 'course__title']
    autocomplete_fields = ['user', 'course']


@admin.register(LessonProgress)
class LessonProgressAdmin(admin.ModelAdmin):
    list_display  = ['user', 'lesson', 'completed_at']
    list_filter   = ['lesson__topic__course']
    search_fields = ['user__username', 'lesson__title']