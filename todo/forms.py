from django import forms

from todo.models import Task, Tag


class TaskForm(forms.ModelForm):
    tags = forms.ModelMultipleChoiceField(
        widget=forms.CheckboxSelectMultiple,
        queryset=Tag.objects.all(),
        required=False,
    )
    deadline = forms.DateTimeField(
        widget=forms.DateTimeInput(
            attrs={"class": "deadline-form", "type": "datetime-local"}
        ),
        required=False,
    )

    class Meta:
        model = Task
        fields = "__all__"
