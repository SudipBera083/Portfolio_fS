from django.shortcuts import render
from .models import Skill, Project, Experience, Education, Profile, MyWork
from .forms import ContactForm
from django.core.mail import send_mail
from django.conf import settings
# views.py
from itertools import groupby
from operator import attrgetter
import requests
# Make sure ordering is by company, then by start_date desc
from datetime import datetime



def home(request):
    skills = Skill.objects.all()
    projects = Project.objects.all()
    experiences = Experience.objects.all()
    educations = Education.objects.all()
    contact_sent = False
    profiles = Profile.objects.first()
    myworks = MyWork.objects.all()
    qs = Experience.objects.all().order_by('company', '-start_date')

    companies = []
    for company_name, items_iter in groupby(qs, key=attrgetter('company')):
        items = list(items_iter)
        companies.append({
            'company': company_name,
            'url': next((getattr(x, 'company_url', None) for x in items if getattr(x, 'company_url', None)), None),
            'experiences': items,
            'company_img': next((getattr(x, 'company_img', None) for x in items if getattr(x, 'company_img', None)), None),
        })



    
    github_username = "Sudipbera083"
    url = f"https://api.github.com/users/{github_username}/repos"
    response = requests.get(url)

    if response.status_code == 200:
        repos = response.json()
    else:
        repos = []
    # Get filter parameters from request
    selected_language = request.GET.get('language')
    selected_year = request.GET.get('year')

    # Apply filters
    if selected_language:
        repos = [repo for repo in repos if repo.get('language') == selected_language]

    if selected_year:
        repos = [
            repo for repo in repos
            if datetime.strptime(repo['updated_at'], "%Y-%m-%dT%H:%M:%SZ").year == int(selected_year)
        ]

    # Extract unique languages and years for filter dropdowns
    languages = sorted(set(repo.get('language') for repo in repos if repo.get('language')))
    years = sorted(set(datetime.strptime(repo['updated_at'], "%Y-%m-%dT%H:%M:%SZ").year for repo in repos))

   
    # print(languages)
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
        "companies": companies,
        'repos': repos,
        'languages': languages,
        'years': years,
        'selected_language': selected_language,
        'selected_year': selected_year,
    })