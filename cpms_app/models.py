from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _


class UserProfile(models.Model):
    
    ROLE_CHOICES = (
        ('student', _('Student')),
        ('supervisor', _('Supervisor')),
    )
    

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    
    
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='student')
    
    def __str__(self):
        return self.user.username


class Project(models.Model):
    title = models.CharField(max_length=200, verbose_name=_("Project Title"))
    description = models.TextField(verbose_name=_("Description"))
    

    students = models.ManyToManyField(User, related_name='assigned_projects', verbose_name=_("Students"))
    supervisor = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='supervised_projects', verbose_name=_("Supervisor"))
    
    start_date = models.DateField(auto_now_add=True)
    due_date = models.DateField(verbose_name=_("Due Date"))

    def __str__(self):
        return self.title


class Milestone(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='milestones')
    name = models.CharField(max_length=100, verbose_name=_("Milestone Name"))
    description = models.TextField(verbose_name=_("Details"))
    deadline = models.DateField(verbose_name=_("Deadline"))

    def __str__(self):
        return f"{self.project.title} - {self.name}"
    
    class Meta:
        ordering = ['deadline']


class Submission(models.Model):
    milestone = models.ForeignKey(Milestone, on_delete=models.CASCADE, related_name='submissions')
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='student_submissions')
    

    repository_url = models.URLField(max_length=300, verbose_name=_("Repository URL"))
    comments = models.TextField(blank=True, verbose_name=_("Student Comments"))
    
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Submission for {self.milestone.name} by {self.student.username}"
    
    class Meta:
        
        unique_together = ('milestone', 'student')


class Feedback(models.Model):
    submission = models.OneToOneField(Submission, on_delete=models.CASCADE, related_name='feedback')
    supervisor = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='given_feedbacks')
    
   
    score = models.IntegerField(default=0, verbose_name=_("Score (0-100)"))
    feedback_text = models.TextField(verbose_name=_("Supervisor Feedback"))
    
    given_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Feedback for {self.submission.milestone.name}"
