from django.shortcuts import render
from .models import Profile, Skill, Project, Service, ContactMessage

def home(request):
    profile = Profile.objects.first()
    skills = Skill.objects.all()
    projects = Project.objects.all()
    services = Service.objects.all()

    success_message = None

    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        subject = request.POST.get("subject")
        message = request.POST.get("message")
        
        if name and email and subject and message:
            ContactMessage.objects.create(
                name=name,
                email=email,
                subject=subject,
                message=message
            )
            success_message = "Your message has been sent successfully!"

    context = {
        'profile': profile,
        'skills': skills,
        'projects': projects,
        'services': services,
        'success_message': success_message
    }
    return render(request, 'index.html', context)
