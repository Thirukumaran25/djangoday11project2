from django.shortcuts import render

# Create your views here.


from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .models import Course, User
from .forms import UserCreationForm

def home(request):
    """
    Renders the homepage. Displays a welcome message and a list of all available courses.
    """
    courses = Course.objects.all().order_by('-created_at')
    return render(request, 'home.html', {'courses': courses})

def signup(request):
    """
    Handles user registration.
    On a POST request, it validates the form, creates a new user, and logs them in.
    On a GET request, it displays the signup form.
    """
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    
    return render(request, 'signup.html', {'form': form})

@login_required
def course_detail(request, course_id):
    """
    Displays details for a specific course.
    """
    course = get_object_or_404(Course, id=course_id)
    return render(request, 'course_detail.html', {'course': course})