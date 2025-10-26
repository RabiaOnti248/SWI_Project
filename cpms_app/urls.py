from django.urls import path
from . import views

urlpatterns = [
    # Dashboard
    path('', views.home_view, name='home'),
    
    # Project details (Where submit to from)
    path('projects/<int:pk>/', views.project_detail, name='project_detail'),
    
    # *** Submission for URL ***
    #  URL Submission handling
    path('projects/<int:project_id>/milestones/<int:milestone_id>/submit/', 
         views.submission_create, name='submission_create'),
         
    # *** for feedback URL ***
    #  URL feedback from handle
    path('submission/<int:submission_id>/feedback/', 
         views.feedback_create, name='feedback_create'),
]
