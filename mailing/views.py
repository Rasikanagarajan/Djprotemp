from django.shortcuts import render
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings

def login_view(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        if email and password:
            messages.success(request, "Login success (dummy)")
        else:
            messages.error(request, "Invalid details")

    return render(request, "mailing/login.html")


def forgot_view(request):
    if request.method == "POST":
        email = request.POST.get("email")

        if email:
            send_mail(
                subject="Password Reset Link",
                message="Click this link to reset your password:\nhttp://127.0.0.1:8000/login/",
                from_email=settings.EMAIL_HOST_USER,
                recipient_list=[email],
                fail_silently=False,
            )
            messages.success(request, "Reset link sent to your email")
        else:
            messages.error(request, "Enter email")

    return render(request, "mailing/forgot.html")

from .models import formdata
def index(request):
    return render(request, "mailing/index.html")

def for_list(request):
    posts = formdata.objects.all()
    return render(request, 'mailing/for_list.html', {'post': posts})
