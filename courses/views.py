from django.shortcuts import render
from .models import Course, Teacher, Lesson

def home(request):
    return render(request, 'courses/home.html')

def course_list(request):
    courses = Course.objects.all()
    return render(request, 'courses/courses.html', {'courses': courses})

def teacher_list(request):
    teachers = Teacher.objects.all()
    return render(request, 'courses/teachers.html', {'teachers': teachers})

def lesson_list(request):
    lessons = Lesson.objects.all()
    return render(request, 'courses/lessons.html', {'lessons': lessons})
