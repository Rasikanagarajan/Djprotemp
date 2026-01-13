from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.conf import settings
 
from .forms import RegistrationForm
 
def index(req):
    return render(req, 'myproj/index.html')
 
def register(req):
    form = RegistrationForm()
 
    if req.method == "POST":
        form = RegistrationForm(req.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
 
    return render(req, 'myproj/register.html', {'form': form})
 
def about(req):
    return render(req, 'myproj/about.html')
 
def services(req):
        return render(req, 'myproj/services.html')
 
 
def contact(req):
   if req.method=='POST':
        subject=req.POST.get('subject')
        message=req.POST.get('message')
        to_email=req.POST.get('to_email')
       
 
        send_mail(
            subject,
            message,
            settings.EMAIL_HOST_USER,
            [to_email],
            fail_silently=False
        )
        return render(req,'myproj/contact.html',{'to':to_email})
   return render(req,'myproj/contact.html')
def send(req):
        return render(req, 'myproj/send.html')



