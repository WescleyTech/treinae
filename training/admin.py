from django.contrib import admin

from training.models import Course, Topic, Lesson, Attachment, Instructor

# Register your models here.

class InstructorAdmin(admin.ModelAdmin):

    list_display = ("name",)

class CourseAdmin(admin.ModelAdmin):

    list_display = ('title', 'created_at',)
    search_fields = ('title',)

class TopicAdmin(admin.ModelAdmin):

    list_display = ('title', 'created_at',)
    search_fields = ('title',)

class LessonAdmin(admin.ModelAdmin):

    list_display = ('title', 'created_at',)
    search_fields = ('title',)

class AttachmentAdmin(admin.ModelAdmin):

    list_display = ('name', 'created_at',)
    search_fields = ('name',)


admin.site.register(Course, CourseAdmin)
admin.site.register(Topic, TopicAdmin)
admin.site.register(Lesson, LessonAdmin)
admin.site.register(Attachment, AttachmentAdmin)
admin.site.register(Instructor, InstructorAdmin)