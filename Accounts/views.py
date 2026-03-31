from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from .forms import EmailForm

from .forms import CourseForm

# Register Page
def register(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        if password1 != password2:
            messages.error(request, "Passwords do not match")
            return redirect('register')

        User.objects.create_user(
            username=username,
            email=email,
            password=password1
        )

        messages.success(request, "Registration successful!")
        return redirect('login')

    return render(request, 'Accounts/register.html')


# Login Page
def user_login(request):

    if request.method == "POST":

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('dashboard')

    return render(request, 'Accounts/login.html')


# Dashboard Page
def dashboard(request):
    return render(request, 'Accounts/dashboard.html')


# Logout
def user_logout(request):
    logout(request)
    return redirect('login')


def course_form(request):
    if request.method == "POST":
        form = CourseForm(request.POST)

        if form.is_valid():
            student_name = form.cleaned_data['student_name']
            course_name = form.cleaned_data['course_name']
            email = form.cleaned_data['email']

            return render(request, 'accounts/course_result.html', {
                "student_name": student_name,
                "course_name": course_name,
                "email": email
            })
    else:
        form = CourseForm()

    return render(request, 'accounts/course_form.html', {"form": form})
  



def send_email_view(request):
    if request.method == "POST":
        form = EmailForm(request.POST)

        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            subject = form.cleaned_data['subject']
            message = form.cleaned_data['message']

            full_message = f"From: {name}\n\n{message}"

            send_mail(
                subject,
                full_message,
                settings.EMAIL_HOST_USER,
                [email],
                fail_silently=False,
            )

            return render(request, 'accounts/success.html')

    else:
        form = EmailForm()

    return render(request, 'accounts/email_form.html', {"form": form})