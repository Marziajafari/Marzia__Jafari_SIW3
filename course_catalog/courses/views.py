from django.shortcuts import render, get_object_or_404, redirect 
from .models import Course, Category, Instructor
from .forms import CourseForm, SignUpForm

# AUTH IMPORTS
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout


# -----------------------
# HOME PAGE
# -----------------------
def home(request):
    return render(request, 'home.html')


# -----------------------
# COURSE LIST (SEARCH + FILTER)
# -----------------------
def course_list(request):
    courses = Course.objects.all()
    categories = Category.objects.all()  

    query = request.GET.get('q')
    category = request.GET.get('category')

    # SEARCH
    if query:
        courses = courses.filter(title__icontains=query)

    # FILTER
    if category and category != "All":
        courses = courses.filter(category__name__iexact=category)

    return render(request, 'course_list.html', {
        'courses': courses,
        'categories': categories
    })


# -----------------------
# COURSE DETAIL
# -----------------------
def course_detail(request, id):
    course = get_object_or_404(Course, id=id)
    return render(request, 'course_detail.html', {'course': course})


# -----------------------
# TEACHER LIST
# -----------------------
def teacher_list(request):
    instructors = Instructor.objects.all()
    instructor_data = []

    for instructor in instructors:
        categories = Category.objects.filter(course__instructor=instructor).distinct()
        instructor_data.append({
            'instructor': instructor,
            'categories': categories,
            'course_count': instructor.course_set.count(),
        })

    return render(request, 'teacher_list.html', {
        'instructor_data': instructor_data,
    })


# -----------------------
# CREATE COURSE
# -----------------------
@login_required
def create_course(request):
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('course_list')
    else:
        form = CourseForm()

    return render(request, 'course_form.html', {
        'form': form,
        'form_title': 'Add New Course',
        'submit_label': 'Save Course',
    })


# -----------------------
# EDIT COURSE
# -----------------------
@login_required
def edit_course(request, id):
    course = get_object_or_404(Course, id=id)

    if request.method == 'POST':
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            form.save()
            return redirect('course_detail', id=course.id)
    else:
        form = CourseForm(instance=course)

    return render(request, 'course_form.html', {
        'form': form,
        'form_title': 'Edit Course',
        'submit_label': 'Update Course',
    })


# -----------------------
# DELETE COURSE
# -----------------------
@login_required
def delete_course(request, id):
    course = get_object_or_404(Course, id=id)

    if request.method == 'POST':
        course.delete()
        return redirect('course_list')

    return render(request, 'confirm_delete.html', {'course': course})


# -----------------------
# REGISTER (SIGNUP)
# -----------------------
def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)   # auto login after register
            return redirect('home')
    else:
        form = SignUpForm()

    return render(request, 'signup.html', {'form': form})


# -----------------------
# LOGIN (ADDED - REQUIRED)
# -----------------------
def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'login.html', {
                'error': 'Invalid username or password'
            })

    return render(request, 'login.html')


# -----------------------
# LOGOUT (ADDED - REQUIRED)
# -----------------------
def user_logout(request):
    logout(request)
    return redirect('login')