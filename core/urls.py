"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from training.views import CourseListView, CourseDetailView, LessonDetailView, mark_lesson_complete
from account.views import login_view, logout_view, register_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('register/', view=register_view, name='register_user'),
    path('login/', view=login_view, name='login'),
    path('logout/', view=logout_view, name='logout'),
    path('courses/', CourseListView.as_view(), name='courses_list'),
    path('course/<int:pk>/', CourseDetailView.as_view(), name='course_detail_view'),
    path('lesson/<int:pk>/', LessonDetailView.as_view(), name='lesson_detail'),
    path('lesson/<int:pk>/complete/', mark_lesson_complete, name='lesson_complete'),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
