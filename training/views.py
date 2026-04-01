from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from training.models import Course, Topic, Lesson, Attachment
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from training.models import LessonProgress


class CourseListView(LoginRequiredMixin, ListView):
    model = Course
    template_name = 'course_list.html'
    context_object_name = 'courses'
    login_url = '/login/'
    paginate_by = 6  # ← Django já pagina automaticamente

    def get_queryset(self):
        queryset = super().get_queryset().order_by('title')
        search = self.request.GET.get('search', '')
        if search:
            queryset = queryset.filter(title__icontains=search)
        return queryset


class CourseDetailView(LoginRequiredMixin, DetailView):
    model = Course
    template_name = 'course_detail.html'
    context_object_name = 'course'
    login_url = '/login/'


class LessonDetailView(LoginRequiredMixin, DetailView):
    model = Lesson
    template_name = 'course_lesson.html'
    context_object_name = 'lesson'
    login_url = '/login/'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        lesson = self.object

        all_lessons = []
        for topic in lesson.topic.course.topics.all():
            all_lessons.extend(list(topic.lessons.all()))

        idx = all_lessons.index(lesson)
        ctx['prev_lesson'] = all_lessons[idx - 1] if idx > 0 else None
        ctx['next_lesson'] = all_lessons[idx + 1] if idx < len(all_lessons) - 1 else None
        ctx['lesson_completed'] = LessonProgress.objects.filter(
            user=self.request.user, lesson=lesson
        ).exists()

        return ctx
    

@login_required
def mark_lesson_complete(request, pk):
    if request.method == 'POST':
        lesson = get_object_or_404(Lesson, pk=pk)
        LessonProgress.objects.get_or_create(user=request.user, lesson=lesson)
        return redirect('lesson_detail', pk=pk)
    return redirect('lesson_detail', pk=pk)