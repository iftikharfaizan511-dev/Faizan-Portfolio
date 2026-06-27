from django.contrib import admin
from .models import Profile, Skill, Project, Service, ContactMessage

admin.site.register(Profile)
admin.site.register(Skill)
admin.site.register(Project)
admin.site.register(Service)
admin.site.register(ContactMessage)
