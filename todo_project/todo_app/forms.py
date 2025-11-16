from django import forms
from django.forms import DateInput
from todo_app.models import Task

class TaskForm(forms.ModelForm):
    class Meta:
        model=Task
        fields=['title','description','due_date']



