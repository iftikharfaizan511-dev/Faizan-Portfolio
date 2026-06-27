from django.db import models

class Profile(models.Model):
    name = models.CharField(max_length=100, default="Muhammad Faizan Iftikhar")
    tagline = models.CharField(max_length=200, default="Computer Science Student | Aspiring Software Developer | Graphic Designer")
    about_text = models.TextField()
    location = models.CharField(max_length=100, default="Lahore, Pakistan")
    phone = models.CharField(max_length=20, default="03044636544")
    email = models.EmailField(default="iftikharfaizan511@gmail.com")
    github_link = models.URLField(default="https://github.com/iftikharfaizan511-dev", blank=True)
    linkedin_link = models.URLField(default="https://www.linkedin.com/in/faizan-iftikhar-44b80a419", blank=True)
    resume_link = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.name

class Skill(models.Model):
    CATEGORY_CHOICES = [
        ('Programming', 'Programming'),
        ('Database', 'Database'),
        ('Creative', 'Creative'),
        ('Other', 'Other'),
    ]
    name = models.CharField(max_length=50)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    progress = models.IntegerField(help_text="Enter percentage from 0 to 100", default=80)
    icon_class = models.CharField(max_length=100, help_text="FontAwesome class e.g. 'fa-brands fa-python'", blank=True)

    def __str__(self):
        return self.name

class Project(models.Model):
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to='projects/', blank=True, null=True)
    technologies = models.CharField(max_length=200)
    description = models.TextField()
    github_link = models.URLField(blank=True, null=True)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title

class Service(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    submission_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.subject}"
