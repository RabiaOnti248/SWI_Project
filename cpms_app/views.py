from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Project, UserProfile, Milestone, Submission, Feedback
from .forms import SubmissionForm, FeedbackForm 
from django.db.models import Q 

# Dashboard or home view
@login_required
def home_view(request):
    try:
        user_profile = request.user.userprofile
    except UserProfile.DoesNotExist:
        messages.error(request, "not found profile")
        return redirect('logout') 
    
    # Users Student or Supervisor, this way
    if user_profile.role == 'supervisor':
        projects = Project.objects.filter(supervisor=user_profile).order_by('-start_date')
    elif user_profile.role == 'student':
        projects = Project.objects.filter(students=user_profile).order_by('-start_date')
    else:
        projects = Project.objects.all().order_by('-start_date')

    context = {
        'user_profile': user_profile,
        'projects': projects,
        'role': user_profile.role,
        'recent_projects': projects[:5] # show first 5 project
    }
    return render(request, 'cpms_app/home.html', context) # home.html send data

# Project details information show view (If nesessrey from show)।
@login_required
def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk)
    user_profile = request.user.userprofile

    # permission granted?
    if user_profile.role == 'student' and not project.students.filter(pk=user_profile.pk).exists():
        messages.error(request, "not permission granted")
        return redirect('home')
    if user_profile.role == 'supervisor' and project.supervisor != user_profile:
        messages.error(request, "not permission granted")
        return redirect('home')

    milestones = project.milestones.all().order_by('due_date')
    
    context = {
        'project': project,
        'milestones': milestones,
        'user_profile': user_profile,
        'is_supervisor': user_profile.role == 'supervisor',
        'submission_form': SubmissionForm(), # <--- templete submission from passed
        'feedback_form': FeedbackForm(),     # <--- templete submission from passed
    }
    return render(request, 'cpms_app/project_detail.html', context) # project_detail.html send data

# submission saved view 
@login_required
def submission_create(request, project_id, milestone_id):
    if request.method == 'POST': 
        form = SubmissionForm(request.POST)
        milestone = get_object_or_404(Milestone, pk=milestone_id)
        project = get_object_or_404(Project, pk=project_id)
        
     
        if request.user.userprofile.role == 'student' and project.students.filter(user=request.user).exists():
            if form.is_valid():
                submission = form.save(commit=False) 
                submission.milestone = milestone
                submission.submitted_by_project = project
                submission.save() 
                messages.success(request, "Submitted Successfully submitted")
            else:
                messages.error(request, "form submission problem")
        else:
            messages.error(request, "Submission is not granted")
    
    
    return redirect('project_detail', pk=project_id)


@login_required
def feedback_create(request, submission_id):
    submission = get_object_or_404(Submission, pk=submission_id)
    user_profile = request.user.userprofile
    
    if user_profile.role != 'supervisor' or submission.submitted_by_project.supervisor != user_profile:
        messages.error(request, "feedback is not granted")
        return redirect('home')


    try:
        feedback = submission.feedback
        form = FeedbackForm(request.POST, instance=feedback)
    except Feedback.DoesNotExist:
        form = FeedbackForm(request.POST)

    if request.method == 'POST':
        if form.is_valid():
            new_feedback = form.save(commit=False)
            new_feedback.submission = submission
            new_feedback.supervisor = user_profile
            new_feedback.save()
            messages.success(request, "feedback successfully submited")
        else:
             messages.error(request, "from submit time faces problem")
             
    return redirect('project_detail', pk=submission.submitted_by_project.pk)
