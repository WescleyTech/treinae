from django.db import models
from django.contrib.auth.models import User


class Instructor(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name


class Course(models.Model):
    title       = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    cover       = models.ImageField(upload_to='courses/covers/', blank=True, null=True)
    instructor  = models.ForeignKey(Instructor, on_delete=models.CASCADE, related_name='courses')
    created_at  = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Topic(models.Model):
    course     = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='topics')
    title      = models.CharField(max_length=255)
    order      = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.course.title} - {self.title}"

    class Meta:
        ordering      = ['order']
        unique_together = ['course', 'order']


class Lesson(models.Model):
    topic     = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name='lessons')
    title     = models.CharField(max_length=255)
    video_url = models.URLField(blank=True, null=True)
    order     = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering        = ['order']
        unique_together = ['topic', 'order']


class Attachment(models.Model):
    lesson     = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name='attachments')
    name       = models.CharField(max_length=255)
    url        = models.URLField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class LessonProgress(models.Model):
    user         = models.ForeignKey(User, on_delete=models.CASCADE, related_name='progress')
    lesson       = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name='progress')
    completed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} — {self.lesson.title}"

    class Meta:
        unique_together = ['user', 'lesson']


class Enrollment(models.Model):
    user        = models.ForeignKey(User, on_delete=models.CASCADE, related_name='enrollments')
    course      = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments')
    enrolled_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} — {self.course.title}"

    class Meta:
        unique_together = ['user', 'course']