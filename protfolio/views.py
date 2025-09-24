from django.shortcuts import render
from .models import Skill, Project, Experience, Education, Profile, MyWork
from .forms import ContactForm
from django.core.mail import send_mail
from django.conf import settings

def home(request):
    skills = Skill.objects.all()
    projects = Project.objects.all()
    experiences = Experience.objects.all()
    educations = Education.objects.all()
    contact_sent = False
    profiles = Profile.objects.first()
    myworks = MyWork.objects.all()

    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            # Send email (configure EMAIL settings in settings.py)
            send_mail(
                f"Portfolio Contact: {form.cleaned_data['name']}",
                form.cleaned_data['message'],
                form.cleaned_data['email'],
                [settings.DEFAULT_FROM_EMAIL],
            )
            contact_sent = True
    else:
        form = ContactForm()

    return render(request, 'bg.html', {
        'skills': skills,
        'projects': projects,
        'experiences': experiences,
        'educations': educations,
        'form': form,
        'contact_sent': contact_sent,
        "profiles": profiles,
        "myworks": myworks,
    })