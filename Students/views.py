from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required

from .forms import StudentRegisterForm, StudentCourseFormSet
from .models import StudentCourse, Student


def register(request):
    if request.method == 'POST':
        form = StudentRegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            student = Student.objects.create(
                user=user,
                age=form.cleaned_data['age'],
                phone=form.cleaned_data['phone']
            )
            login(request, user)
            return redirect('courses-select')

    else:
        form = StudentRegisterForm()

    return render(request, 'register.html', {'form': form})


@login_required
def select_courses(request):
    student = Student.objects.get(user=request.user)

    formset = StudentCourseFormSet(
        queryset=StudentCourse.objects.none(),
        data=request.POST or None
    )

    if request.method == "POST" and formset.is_valid():
        instances = formset.save(commit=False)
        for obj in instances:
            obj.student = student
            obj.save()
        return redirect('dashboard')

    return render(request, 'course_formset.html', {'formset': formset})


def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(username=username, password=password)

        if user:
            login(request, user)
            return redirect('dashboard')

    return render(request, 'login.html')


@login_required
def dashboard(request):
    student = Student.objects.get(user=request.user)
    courses = StudentCourse.objects.filter(student=student)
    return render(request, 'dashboard.html', {'courses': courses})


@login_required
def profile(request):
    student = Student.objects.get(user=request.user)
    return render(request, 'profile.html', {'student': student})


def user_logout(request):
    logout(request)
    return redirect('login')

@login_required
def select_courses(request):
    student = Student.objects.get(user=request.user)

    formset = StudentCourseFormSet(
        queryset=StudentCourse.objects.none(),
        data=request.POST or None
    )

    if request.method == 'POST' and formset.is_valid():
        instances = formset.save(commit=False)

        for obj in instances:
            obj.student = student
            obj.save()

        return redirect('dashboard')

    return render(request, 'course_formset.html', {
        'formset': formset
    })
