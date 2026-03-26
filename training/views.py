from django.shortcuts import render, redirect
from django.views.generic import ListView, DetailView
from training.models import Course, Topic, Lesson, Attachment

class CourseListView(ListView):
    model = Course
    template_name = 'course_list.html'
    context_object_name = 'courses'

    def get_queryset(self):
        queryset = super().get_queryset().order_by('title')
        search = self.request.GET.get('search')
        if search:
            queryset = queryset.filter(title__icontains=search)
        return queryset

class CourseDetailView(DetailView):
    model = Course
    template_name = 'course_detail.html'
    context_object_name = 'course'

from django.views.generic import DetailView
from training.models import Lesson

class LessonDetailView(DetailView):
    model = Lesson
    template_name = 'course_lesson.html'
    context_object_name = 'lesson'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        lesson = self.object

        # Pega todas as aulas do curso em ordem (percorre todos os tópicos)
        all_lessons = []
        for topic in lesson.topic.course.topics.all():
            all_lessons.extend(list(topic.lessons.all()))

        idx = all_lessons.index(lesson)
        ctx['prev_lesson'] = all_lessons[idx - 1] if idx > 0 else None
        ctx['next_lesson'] = all_lessons[idx + 1] if idx < len(all_lessons) - 1 else None
        return ctx