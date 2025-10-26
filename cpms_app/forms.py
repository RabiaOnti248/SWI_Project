from django import forms
from .models import Submission, Feedback


class SubmissionForm(forms.ModelForm):
    class Meta:
        model = Submission
       
        fields = ['repository_url', 'comments'] 
        widgets = {
            'repository_url': forms.URLInput(attrs={'class': 'form-input w-full p-2 border rounded-md'}),
            'comments': forms.Textarea(attrs={'class': 'form-textarea w-full p-2 border rounded-md', 'rows': 3}),
        }
        labels = {
            'repository_url': 'Repository/Project Link',
            'comments': 'Comments (Optional)',
        }


class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ['score', 'feedback_text']
        widgets = {
            'score': forms.NumberInput(attrs={'class': 'form-input p-2 border rounded-md w-full', 'min': 0, 'max': 100}),
            'feedback_text': forms.Textarea(attrs={'class': 'form-textarea w-full p-2 border rounded-md', 'rows': 4}),
        }
